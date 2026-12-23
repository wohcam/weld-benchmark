"""Tests for evidence integrity: pairing, child accounting, interruption and output verification."""

import argparse
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import bench
import measurement
import protocol


class Statistics(unittest.TestCase):
    def test_ratios_are_paired_before_aggregation(self):
        summary = measurement.paired([1, 100, 101], [1, 2, 100])
        self.assertEqual(summary["median"], 1.01)
        self.assertEqual(summary["n"], 3)
        self.assertLess(summary["ci95"][0], summary["median"])
        self.assertGreater(summary["ci95"][1], summary["median"])

    def test_reproducible_confidence_interval_and_single_sample(self):
        self.assertEqual(measurement.paired([2, 2, 2], [1, 1, 1])["ci95"], [2, 2])
        self.assertIsNone(measurement.paired([1], [1])["ci95"])
        for a, b in (([], []), ([1], [1, 2]), ([0], [1])):
            with self.assertRaises(ValueError):
                measurement.paired(a, b)

    def test_rotation_balances_first_position(self):
        self.assertEqual([protocol.rotate(["weld", "hdiffz"], n)[0] for n in range(4)],
                         ["weld", "hdiffz", "weld", "hdiffz"])
        self.assertEqual(protocol.rotate([], 1), [])

    def test_whole_updates_sum_corresponding_rounds_before_pairing(self):
        rows = []
        for name, elapsed in (("a", [1, 9, 3]), ("b", [3, 1, 9])):
            rows.append({"name": name, "update": "u", "new": 2 << 20, "weld": 10, "hdiffz": 20,
                         "paired": {}, "summaries": {}, "samples": {
                             "weld_apply": [{"window": 0, "elapsed_s": value, "peak_bytes": 10} for value in elapsed],
                             "hdiffz_apply": [{"window": 0, "elapsed_s": 2, "peak_bytes": 20} for _ in elapsed]}})
        update = {"name": "u", "expected_pairs": ["a", "b"]}
        self.assertIn("| u | 2 | whole update | apply | 1 | 20 | 40 | 2.500 |", bench.table(rows, [update]))
        self.assertIn("| u | 1 | partial |", bench.table(rows[:1], [update]))


class ProcessAccounting(unittest.TestCase):
    @unittest.skipUnless(os.name != "nt" and os.environ.get("WELD_BENCH_RUNNER"), "requires the Linux native launcher")
    def test_native_peak_does_not_inherit_python_parent_memory(self):
        allocation = bytearray(96 << 20)
        allocation[-1] = 1
        sample = measurement.run(["/bin/true"])
        self.assertLess(sample["peak_bytes"], 24 << 20)

    def test_cpu_and_memory_are_for_child(self):
        sample = measurement.run([sys.executable, "-c", "a=bytearray(24<<20); print(sum(range(4000000)))"])
        self.assertGreater(sample["peak_bytes"], 24 << 20)
        self.assertGreater(sample["cpu_s"], 0)
        self.assertGreater(sample["elapsed_s"], 0)
        self.assertIn("7999998000000", sample["stdout"])

    def test_nonzero_exit_is_never_a_measurement(self):
        with self.assertRaisesRegex(RuntimeError, "failed with 7"):
            measurement.run([sys.executable, "-c", "raise SystemExit(7)"])

    def test_timeout_stops_child(self):
        with self.assertRaises(TimeoutError):
            measurement.run([sys.executable, "-c", "import time; time.sleep(30)"], timeout=0.1)

    def test_lock_appearing_during_process_stops_it(self):
        class Gate:
            calls = 0

            def check(self):
                self.calls += 1
                if self.calls > 1:
                    raise measurement.Interrupted("lock file appeared")

        with self.assertRaises(measurement.Interrupted):
            measurement.run([sys.executable, "-c", "import time; time.sleep(30)"], Gate())


class Evidence(unittest.TestCase):
    def test_atomic_json_replaces_previous_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "results.json"
            measurement.save(path, [1])
            measurement.save(path, [2, 3])
            self.assertEqual(json.loads(path.read_text()), [2, 3])
            self.assertFalse(path.with_suffix(".json.tmp").exists())

    def test_metadata_records_the_fetched_weld_commit_apart_from_this_repository(self):
        with tempfile.TemporaryDirectory() as directory:
            build = Path(directory)
            source = build / "_deps" / "weld-src"
            source.mkdir(parents=True)
            git = ["git", "-C", source, "-c", "user.name=bench", "-c", "user.email=bench@example.invalid",
                   "-c", "commit.gpgsign=false"]
            subprocess.run([*git, "init", "-q"], check=True)
            subprocess.run([*git, "commit", "-q", "--allow-empty", "-m", "weld"], check=True)
            weld = subprocess.run([*git, "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
            (build / "CMakeCache.txt").write_text(f"FETCHCONTENT_BASE_DIR:PATH={(build / '_deps').as_posix()}\n")
            recorded = measurement.metadata(build, {}, {}, bench.sha256)
            self.assertEqual(recorded["weld_revision"], weld)
            self.assertNotEqual(recorded["benchmark_revision"], weld)

    def test_each_diff_is_verified_and_all_samples_retained(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            old, new = folder / "tiny.old", folder / "tiny.new"
            old.write_bytes(b"old")
            new.write_bytes(b"new")
            calls = []

            def fake_run(command, gate, **kwargs):
                calls.append(command)
                if "diff" in command:
                    Path(command[-1]).write_bytes(b"deterministic patch")
                elif "apply" in command:
                    Path(command[-1]).write_bytes(b"new")
                else:
                    return {"stdout": "apply memory 42\n"}
                return {"elapsed_s": 1, "cpu_s": 0.5, "peak_bytes": 100, "stdout": ""}

            args = argparse.Namespace(output=folder, competitors=["weld"], windows=2, window_gap=0,
                                      diff_runs=3, apply_runs=3, yardstick_runs=1, threads=[1, 2], cache="warm")
            with patch.object(protocol, "run", fake_run):
                result = protocol.measure({"name": "tiny", "kind": "text"}, folder,
                                          {"weld": "weld"}, args, measurement.QuietMachine(), bench.sha256, bench.same)
            self.assertEqual(len(result["samples"]["weld_diff_t1"]), 6)
            self.assertEqual(len(result["samples"]["weld_apply"]), 6)
            self.assertEqual(sum("apply" in command for command in calls), 18)
            self.assertEqual(result["weld_diff_s"], 1)
            self.assertEqual(result["weld_memory"], 42)
            self.assertEqual(result["status"], "complete")

    def test_bad_intermediate_patch_stops_round_immediately(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / "tiny.old").write_bytes(b"old")
            (folder / "tiny.new").write_bytes(b"new")

            def corrupt_run(command, gate, **kwargs):
                Path(command[-1]).write_bytes(b"wrong")
                return {"elapsed_s": 1, "cpu_s": 0, "peak_bytes": 0, "stdout": ""}

            args = argparse.Namespace(output=folder, competitors=["weld"], windows=1, window_gap=0,
                                      diff_runs=3, apply_runs=3, yardstick_runs=1, threads=[1], cache="warm")
            with patch.object(protocol, "run", corrupt_run), self.assertRaisesRegex(RuntimeError, "incorrect output"):
                protocol.measure({"name": "tiny", "kind": "text"}, folder, {"weld": "weld"}, args,
                                 measurement.QuietMachine(), bench.sha256, bench.same)

    def test_general_weld_diffs_without_the_executable_mode_and_is_paired(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / "tiny.old").write_bytes(b"old")
            (folder / "tiny.new").write_bytes(b"new")
            diffs = []

            def fake_run(command, gate, **kwargs):
                if "diff" in command:
                    diffs.append(command)
                    Path(command[-1]).write_bytes(b"general" if "--no-exe" in command else b"aware")
                elif "apply" in command:
                    Path(command[-1]).write_bytes(b"new")
                else:
                    return {"stdout": "apply memory 42\n"}
                return {"elapsed_s": 1, "cpu_s": 0, "peak_bytes": 0, "stdout": ""}

            args = argparse.Namespace(output=folder, competitors=["weld", "weld-general"], windows=1, window_gap=0,
                                      diff_runs=2, apply_runs=2, yardstick_runs=1, threads=[4], cache="warm")
            with patch.object(protocol, "run", fake_run):
                result = protocol.measure({"name": "tiny", "kind": "pe"}, folder,
                                          {"weld": "weld", "weld-general": "weld"}, args,
                                          measurement.QuietMachine(), bench.sha256, bench.same)
            self.assertEqual(sum("--no-exe" in command for command in diffs), 2)
            self.assertEqual(len(diffs), 4)
            self.assertEqual((result["weld"], result["weld-general"]), (5, 7))
            self.assertEqual(result["paired"]["diff_general_t4"][0]["n"], 2)
            self.assertEqual(result["paired"]["apply_general"][0]["n"], 2)

    def test_refused_msdelta_is_reported_and_not_retried(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / "tiny.old").write_bytes(b"old")
            (folder / "tiny.new").write_bytes(b"new")
            creates = []

            def fake_run(command, gate, **kwargs):
                if "create" in command:
                    creates.append(command[3])
                    if command[3] == "exe":
                        return {"stdout": '{"refused": "ERROR_INVALID_DATA"}'}
                Path(command[-1]).write_bytes(b"delta" if "create" in command else b"new")
                return {"elapsed_s": 1, "cpu_s": 0, "peak_bytes": 0, "stdout": '{"seconds": 0.5}'}

            args = argparse.Namespace(output=folder, competitors=["msdelta", "msdelta-raw"], windows=2, window_gap=0,
                                      diff_runs=1, apply_runs=1, yardstick_runs=3, threads=[1], cache="warm")
            with patch.object(protocol, "run", fake_run):
                result = protocol.measure({"name": "tiny", "kind": "pe"}, folder, {}, args,
                                          measurement.QuietMachine(), bench.sha256, bench.same)
            self.assertEqual(creates.count("exe"), 1)
            self.assertEqual(creates.count("raw"), 6)
            self.assertEqual(result["msdelta"], "refused")
            self.assertEqual(result["refused"], {"msdelta": "ERROR_INVALID_DATA"})
            self.assertEqual(result["msdelta-raw"], 5)
            self.assertNotIn("msdelta_diff_t1", result["samples"])
            self.assertEqual([s["call_s"] for s in result["samples"]["msdelta-raw_apply"]], [0.5] * 6)
            self.assertIn("refused (ERROR_INVALID_DATA)", bench.table([result], []))


    def test_io_counters_and_user_time_are_recorded(self):
        sample = measurement.run([sys.executable, "-c", "pass"])
        self.assertIsInstance(sample["io"], dict)
        self.assertIsNotNone(sample["user_s"])

    def test_weld_level_memory_and_refusable_competitors(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / "tiny.old").write_bytes(b"old")
            (folder / "tiny.new").write_bytes(b"new")
            seen = []

            def fake_run(command, gate, **kwargs):
                seen.append(command)
                if "zucchini_wrap.py" in str(command[1]):
                    return {"elapsed_s": 1, "cpu_s": 0.1, "peak_bytes": 10, "stdout": '{"refused": "not an exe"}'}
                if "diff" in command:
                    Path(command[-1]).write_bytes(b"patch")
                elif "apply" in command:
                    Path(command[-1]).write_bytes(b"new")
                else:
                    return {"stdout": "apply memory 42\n"}
                return {"elapsed_s": 1, "cpu_s": 0.5, "peak_bytes": 100, "stdout": ""}

            args = argparse.Namespace(output=folder, competitors=["weld", "weld-gen-l3", "zucchini"],
                                      windows=1, window_gap=0, diff_runs=1, apply_runs=1, yardstick_runs=1,
                                      threads=[2], cache="warm", weld_memory=256)
            tools = {"weld": "weld", "weld-gen-l3": "weld", "zucchini": "zucchini", "zstd": "zstd"}
            with patch.object(protocol, "run", fake_run):
                result = protocol.measure({"name": "tiny", "kind": "text"}, folder, tools, args,
                                          measurement.QuietMachine(), bench.sha256, bench.same)
            gen_diffs = [c for c in seen if "diff" in c and "--no-exe" in c]
            self.assertEqual(len(gen_diffs), 1)
            self.assertIn("--level", gen_diffs[0])
            self.assertIn("3", gen_diffs[0])
            self.assertIn("--memory", gen_diffs[0])
            self.assertIn("256", gen_diffs[0])
            self.assertEqual(result["zucchini"], "refused")
            self.assertEqual(result["refused"]["zucchini"], "not an exe")


    def profile_run(self, competitors, fail=(), **options):
        """Measures a three-byte pair with fake tools; a tool whose name is in fail exits with an error."""
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        folder = Path(directory.name)
        (folder / "tiny.old").write_bytes(b"old")
        (folder / "tiny.new").write_bytes(b"new")
        seen = []

        def fake_run(command, gate, **kwargs):
            seen.append([str(part) for part in command])
            if command[1] == "info":
                return {"stdout": "apply memory 42\n"}
            if command[0] in fail:
                raise RuntimeError(f"{command} failed with 1: {command[0]}: out of memory\n")
            Path(command[-1]).write_bytes(b"patch" if str(command[-1]).endswith(".patch") else b"new")
            return {"elapsed_s": 1, "cpu_s": 0.5, "peak_bytes": 100, "stdout": ""}

        args = argparse.Namespace(output=folder, competitors=competitors, windows=1, window_gap=0, diff_runs=1,
                                  apply_runs=1, yardstick_runs=1, threads=[2], cache="warm", **options)
        tools = {name: name.split("-")[0] for name in competitors}
        tools.update({"hdiffz": "hdiffz", "hpatchz": "hpatchz", "hdiffz-lzma2": "hdiffz-lzma2",
                      "hpatchz-lzma2": "hpatchz-lzma2", "zstd": "zstd", "xdelta3": "xdelta3"})
        with patch.object(protocol, "run", fake_run):
            result = protocol.measure({"name": "tiny", "kind": "text"}, folder, tools, args,
                                      measurement.QuietMachine(), bench.sha256, bench.same)
        return result, seen

    def test_each_tool_runs_its_own_profile_of_each_tier(self):
        result, seen = self.profile_run(["weld", "weld-fast", "weld-max", "weld-mem", "hdiffz-fast", "hdiffz-max",
                                         "zstd-fast", "zstd-max", "xdelta3-fast", "xdelta3-max"])
        diffs = [c for c in seen if c[-1].endswith(".patch")]
        commands = {Path(c[-1]).stem: c for c in diffs}
        self.assertIn("--fast", commands["weld-fast"])
        self.assertIn("--max", commands["weld-max"])
        self.assertNotIn("weld-mem", commands)
        self.assertEqual(commands["hdiffz-fast"][1:4], ["-s-64", "-SD", "-c-zstd-3-23"])
        self.assertEqual(commands["hdiffz-max"][0], "hdiffz-lzma2")
        self.assertIn("-c-lzma2-9-16m", commands["hdiffz-max"])
        self.assertEqual(commands["zstd-fast"][2], "-3")
        self.assertEqual(commands["zstd-max"][2:4], ["--ultra", "-22"])
        self.assertIn("-1", commands["xdelta3-fast"])
        self.assertEqual(commands["xdelta3-max"][commands["xdelta3-max"].index("-B") + 1], "3")
        applies = [c for c in seen if not c[-1].endswith(".patch") and c[1] != "info"]
        limited = [c for c in applies if "--memory" in c]
        self.assertEqual(len(limited), 1)
        self.assertEqual(limited[0][limited[0].index("--memory") + 1], "1")
        self.assertTrue(limited[0][-2].endswith("weld.patch"))
        self.assertTrue(any(c[0] == "hpatchz-lzma2" for c in applies))
        self.assertIn("-B", next(c for c in applies if c[0] == "xdelta3" and "-B" in c))
        self.assertEqual(result["weld-mem"], result["weld"])
        self.assertEqual(result["refused"], {})

    def test_a_failure_is_recorded_only_when_tolerated(self):
        with self.assertRaisesRegex(RuntimeError, "hdiffz: out of memory"):
            self.profile_run(["weld", "hdiffz"], fail=("hdiffz",))
        result, seen = self.profile_run(["weld", "weld-mem", "hdiffz"], fail=("weld",), tolerate_failures=True)
        self.assertEqual((result["weld"], result["weld-mem"]), ("refused", "refused"))
        self.assertEqual(result["refused"]["weld-mem"], "failed with 1: weld: out of memory\n")
        self.assertEqual(result["hdiffz"], 5)
        self.assertFalse(any("--memory" in c for c in seen))

    def test_bsdiff_is_not_run_on_an_old_file_above_its_limit(self):
        with patch.object(protocol, "BSDIFF_LIMIT", 2):
            result, seen = self.profile_run(["weld", "bsdiff"])
        self.assertEqual(result["bsdiff"], "refused")
        self.assertIn("17 times", result["refused"]["bsdiff"])
        self.assertFalse(any("bsdiff4" in " ".join(c) for c in seen))

@unittest.skipUnless(sys.platform == "win32", "MSDelta is a Windows API")
class MsDelta(unittest.TestCase):
    def test_both_file_type_sets_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            old, new = folder / "old", folder / "new"
            data = bytes(range(256)) * 400
            old.write_bytes(data)
            new.write_bytes(data[:30000] + b"changed" + data[30000:])
            for mode in ("exe", "raw"):
                with self.subTest(mode=mode):
                    delta, out = folder / f"{mode}.delta", folder / f"{mode}.out"
                    for command in (["create", mode, old, new, delta], ["apply", old, delta, out]):
                        result = subprocess.run([sys.executable, protocol.MSDELTA, *command], capture_output=True,
                                                text=True)
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertGreater(json.loads(result.stdout)["seconds"], 0)
                    self.assertEqual(out.read_bytes(), new.read_bytes())
            result = subprocess.run([sys.executable, protocol.MSDELTA, "apply", old, old, folder / "bad"],
                                    capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            version = json.loads(subprocess.run([sys.executable, protocol.MSDELTA, "version"], capture_output=True,
                                                text=True, check=True).stdout)
            self.assertTrue(Path(version["path"]).is_file())
            self.assertRegex(version["file_version"], r"^\d+\.\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()


class Sources(unittest.TestCase):
    def test_downloads_are_decompressed_decoded_or_repacked(self):
        import base64, bz2, gzip, lzma, tarfile, zipfile
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            for suffix, compress in ((".xz", lzma.compress), (".bz2", bz2.compress), (".tgz", gzip.compress)):
                archive = folder / f"release{suffix}"
                archive.write_bytes(compress(b"contents"))
                bench.extract(archive, {"decompress": True}, folder / "out")
                self.assertEqual((folder / "out").read_bytes(), b"contents")
            encoded = folder / "setup.exe_format_TEXT"
            encoded.write_bytes(base64.b64encode(b"MZ binary"))
            bench.extract(encoded, {"base64": True}, folder / "out")
            self.assertEqual((folder / "out").read_bytes(), b"MZ binary")
            archive = folder / "release.zip"
            with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zip_file:
                zip_file.writestr("b/second.pdb", b"2" * 100)
                zip_file.writestr("a/", b"")
                zip_file.writestr("a/first.dll", b"1" * 50)
            bench.extract(archive, {"repack": "tar"}, folder / "out.tar")
            with tarfile.open(folder / "out.tar") as tar_file:
                self.assertEqual(tar_file.getnames(), ["a/first.dll", "b/second.pdb"])
                self.assertEqual(tar_file.extractfile("b/second.pdb").read(), b"2" * 100)
            first = (folder / "out.tar").read_bytes()
            bench.extract(archive, {"repack": "tar"}, folder / "out.tar")
            self.assertEqual((folder / "out.tar").read_bytes(), first)


class Tables(unittest.TestCase):
    def test_totals_cover_the_pairs_every_tool_finished(self):
        import tables

        def pair(name, weld, hdiffz):
            summaries = {f"{tool}_{op}": {"best_s": 1.0, "peak_bytes": 1 << 20}
                         for tool in ("weld", "hdiffz") for op in ("diff_t32", "apply")}
            return {"name": name, "kind": "pe", "new": 1000, "weld": weld, "hdiffz": hdiffz,
                    "refused": {} if isinstance(hdiffz, int) else {"hdiffz": "out of memory"}, "summaries": summaries}

        text = tables.tier_table([pair("a", 10, 20), pair("b", 30, 5), pair("c", 7, "refused")], "standard")
        self.assertIn("2 of 3 pairs, 2,000 bytes", text)
        self.assertIn("| weld | defaults | 40 | 1 |", text)
        self.assertIn("| HDiffPatch | `-m-6 -SD -c-zstd-19-23` | 25 | 1 |", text)
        self.assertIn("- c, HDiffPatch: out of memory", text)
        self.assertIn("| c | pe | 1,000 | **7** | - |", text)
