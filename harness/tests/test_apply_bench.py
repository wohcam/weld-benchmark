"""Functional checks of the in-process driver; these timings are not performance evidence."""

import json
import importlib.util
import os
import random
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import bench


@unittest.skipUnless(os.environ.get("WELD_BENCH_BUILD"), "requires the compiled benchmark target")
class ApplyDriver(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build = Path(os.environ["WELD_BENCH_BUILD"])
        cls.driver = build / "bin" / ("weld_apply_bench" + bench.EXE)
        cls.diff_driver = build / "bin" / ("weld_diff_bench" + bench.EXE)
        cls.weld = bench.find_tool(build, "weld")
        cls.hdiff = bench.find_tool(build, "hdiffz")

    def setUp(self):
        # WSL mounts /tmp as tmpfs; the end-to-end protocol deliberately requires ext4.
        self.temporary = tempfile.TemporaryDirectory(dir=Path.home() if sys.platform.startswith("linux") else None)
        self.addCleanup(self.temporary.cleanup)
        self.folder = Path(self.temporary.name)
        self.old, self.new, self.wp, self.hp = (self.folder / name for name in ("old", "new", "weld", "hdiff"))

    def generate(self, old, new):
        self.old.write_bytes(old)
        self.new.write_bytes(new)
        subprocess.run([self.weld, "diff", "--threads", "1", self.old, self.new, self.wp], check=True, capture_output=True)
        subprocess.run([self.hdiff, "-m-6", "-SD", "-c-zstd-19-23", "-p-1", self.old, self.new, self.hp],
                       check=True, capture_output=True)

    def run_driver(self, runs="3", threads="1"):
        return subprocess.run([self.driver, "--runs", runs, "--hpatch-threads", threads, self.old, self.new, self.wp, self.hp],
                              capture_output=True, text=True)

    def test_fresh_outputs_samples_and_concurrent_invocations(self):
        old = random.Random(42).randbytes(48000)
        self.generate(old, old[:12000] + b"replacement" * 100 + old[13100:])
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda _: self.run_driver(), range(2)))
        for result in results:
            self.assertEqual(result.returncode, 0, result.stderr)
            raw = json.loads(result.stdout)
            self.assertEqual(raw["runs"], 3)
            self.assertEqual(len(raw["samples_ms"]), 7)
            for key, values in raw["samples_ms"].items():
                self.assertEqual(len(values), 3, key)
                self.assertTrue(all(value > 0 for value in values), key)
        self.assertFalse(list(self.folder.glob("apply-bench-*")))

    def test_empty_and_identical_inputs(self):
        for data in (b"", b"identical" * 100):
            with self.subTest(size=len(data)):
                self.wp.unlink(missing_ok=True)
                self.hp.unlink(missing_ok=True)
                self.generate(data, data)
                result = self.run_driver("1")
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_all_hpatch_thread_configurations(self):
        data = random.Random(42).randbytes(48000)
        self.generate(data, data[:20000] + b"changed" + data[20007:])
        for threads in range(1, 6):
            with self.subTest(threads=threads):
                result = self.run_driver("1", str(threads))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)["hpatch_requested_threads"], threads)

    def test_hashes_of_several_leaves_match_what_the_patch_states(self):
        data = random.Random(7).randbytes((3 << 20) + 37)
        self.generate(data, data[:(1 << 20) + 5] + b"changed" + data[(1 << 20) + 12:])
        result = self.run_driver("1")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_incorrect_expected_output_and_bad_round_count_fail(self):
        self.generate(b"old data", b"new data")
        self.new.write_bytes(b"wrong!!!")
        self.assertNotEqual(self.run_driver().returncode, 0)
        for text in ("0", "-1", "bad", "3junk"):
            self.assertEqual(self.run_driver(text).returncode, 2)

    def test_in_process_diff_checks_every_patch_and_cleans_outputs(self):
        data = random.Random(9).randbytes(48000)
        for old, new in ((b"", b""), (data, data), (data, data[12000:] + b"changed" + data[:12000])):
            with self.subTest(old=len(old), new=len(new)):
                self.old.write_bytes(old)
                self.new.write_bytes(new)
                hashes = set()
                for threads in (1, 2):
                    result = subprocess.run([self.diff_driver, "--runs", "2", "--threads", str(threads),
                                             self.old, self.new, self.folder], capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    raw = json.loads(result.stdout)
                    self.assertTrue(raw["self_check_timed"])
                    self.assertEqual(len(raw["samples_ms"]), 4)
                    for values in raw["samples_ms"].values():
                        self.assertEqual(len(values), 2)
                        self.assertTrue(all(value > 0 for value in values))
                    for name in ("weld_file", "weld_memory"):
                        hashes.update(raw["patch_hash"][name])
                    self.assertEqual(raw["patch_bytes"]["hdiff_file"], raw["patch_bytes"]["hdiff_memory"])
                self.assertEqual(len(hashes), 1)
                self.assertFalse(list(self.folder.glob("diff-bench-*")))
        for text in ("0", "-1", "bad", "3junk"):
            result = subprocess.run([self.diff_driver, "--runs", text, self.old, self.new, self.folder], capture_output=True)
            self.assertEqual(result.returncode, 2)

    def test_protocol_retains_paired_evidence_and_legacy_fields(self):
        old = random.Random(1).randbytes(48000)
        self.old.write_bytes(old)
        self.new.write_bytes(old[:8000] + b"changed" + old[8007:])
        pairs = self.folder / "pairs.json"
        pairs.write_text(json.dumps({"pairs": [{"name": "tiny", "kind": "test",
                                                "old": {"path": str(self.old)}, "new": {"path": str(self.new)}}]}))
        build = Path(os.environ["WELD_BENCH_BUILD"])
        command = [sys.executable, Path(bench.__file__), "--build", build, "--pairs", pairs,
                   "--data", self.folder / "data", "--output", self.folder / "evidence", "--runs", "1",
                   "--yardstick-runs", "1", "--threads", "1", "--windows", "2", "--window-gap", "0",
                   "--baseline-weld", self.weld, "--baseline-revision", "test-reference",
                   "--hpatch-threads", "1", "2", "3", "4", "5", "--competitors", "weld", "hdiffz"]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        metadata = json.loads((self.folder / "evidence" / "metadata.json").read_text())
        self.assertEqual(metadata["status"], "complete")
        row, = json.loads((self.folder / "evidence" / "results.json").read_text())
        self.assertIn("weld_diff1_s", row)
        self.assertEqual(len(row["paired"]["apply"]), 2)
        self.assertEqual(len(row["paired"]["apply_previous_weld"]), 2)
        self.assertEqual(len(row["in_process_windows"]), 10)
        self.assertEqual(len(row["diff_in_process"]), 2)
        self.assertTrue(all(sample["verified"] for samples in row["samples"].values() for sample in samples))

    @unittest.skipUnless(os.environ.get("WELD_BENCH_DEPS") and importlib.util.find_spec("bsdiff4"),
                         "requires the pinned competitors and bsdiff4")
    def test_all_yardsticks_and_in_process_bidiff(self):
        old = random.Random(1).randbytes(48000)
        self.old.write_bytes(old)
        self.new.write_bytes(old[:8000] + b"changed" + old[8007:])
        pairs = self.folder / "pairs.json"
        pairs.write_text(json.dumps({"pairs": [{"name": "tiny", "kind": "test",
                                                "old": {"path": str(self.old)}, "new": {"path": str(self.new)}}]}))
        command = [sys.executable, Path(bench.__file__), "--build", Path(os.environ["WELD_BENCH_BUILD"]),
                   "--pairs", pairs, "--data", self.folder / "data", "--output", self.folder / "evidence",
                   "--tool-manifest", os.environ["WELD_BENCH_DEPS"], "--runs", "1", "--yardstick-runs", "1",
                   "--threads", "1", "--hpatch-threads", "1", "--competitors",
                   "weld", "hdiffz", "zstd", "bsdiff", "xdelta3", "bidiff", "bidiff-max"]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        row, = json.loads((self.folder / "evidence" / "results.json").read_text())
        self.assertEqual(len(row["bidiff_in_process"]), 2)
        self.assertEqual(len(row["bidiff_diff_in_process"]), 2)
        for name in ("weld", "hdiffz", "zstd", "bsdiff", "xdelta3", "bidiff", "bidiff-max"):
            self.assertGreater(row[name], 0)


if __name__ == "__main__":
    unittest.main()
