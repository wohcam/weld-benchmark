"""Benchmarks weld against hdiffz and hpatchz, zstd --patch-from and bsdiff on the pairs in pairs.json.

Run with Python 3.12 or newer, with the bsdiff4 package installed:

    py -3.12 harness/bench.py --build build/msvc-release

The build folder is a release build of this repository. It holds the weld tool, built from the weld commit the build
fetched, and hdiffz, hpatchz and zstd from vcpkg; --weld measures another weld executable instead. Downloads are
cached in <build>/bench/downloads, or --downloads, and checked against pairs.json; results go to <build>/bench/results.json. When the
build has weld_apply_bench, each pair is also applied in process, without the tools' process start.
On Windows, --competitors msdelta msdelta-raw add MSDelta, Windows' delta compression API, through msdelta.py.

--pairs runs another file laid out like pairs.json, in <build>/bench/<its name>. There a source may be a local file,
{"path": ...}, with an optional "sha256". A pair may name the "update" it belongs to; the file's "updates" list
describes each update ("name", "note", and the "unchanged", "added" and "removed" files it does not patch), and the
results then add each update's totals.
"""

import argparse
import base64
import bz2
import datetime
import gzip
import hashlib
import importlib.metadata
import json
import lzma
import os
import re
import shutil
import statistics
import sys
import tarfile
import urllib.request
import zipfile
from pathlib import Path

from measurement import Interrupted, QuietMachine, capture, metadata, paired, save
from protocol import measure

HERE = Path(__file__).resolve().parent
PAIRS = HERE.parent / "data" / "pairs.json"
WINDOWS = sys.platform == "win32"
EXE = ".exe" if WINDOWS else ""


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        while block := file.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


def fetch(source, cache):
    """Downloads source["url"] once into cache and checks its SHA-256."""
    name = re.sub(r"[^A-Za-z0-9._-]", "_", source["url"].split("?")[0].rsplit("/", 1)[-1])
    path = cache / f"{source['sha256'][:16]}-{name}"
    if not path.exists():
        cache.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(source["url"], headers={"User-Agent": "weld-bench"})
        part = path.with_suffix(".part")
        with urllib.request.urlopen(request) as response, open(part, "wb") as file:
            shutil.copyfileobj(response, file)
        part.replace(path)
    actual = sha256(path)
    if actual != source["sha256"]:
        raise SystemExit(f"{source['url']}: SHA-256 is {actual}, pairs.json says {source['sha256']}")
    return path


DECOMPRESSORS = {".gz": gzip.open, ".tgz": gzip.open, ".bz2": bz2.open, ".xz": lzma.open}


def repack(archive, target):
    """Writes a zip's files, in name order, as an uncompressed tar: the release as it lies on disk."""
    with zipfile.ZipFile(archive) as zip_file, tarfile.open(target, "w", format=tarfile.PAX_FORMAT) as tar_file:
        for info in sorted((info for info in zip_file.infolist() if not info.is_dir()), key=lambda info: info.filename):
            entry = tarfile.TarInfo(info.filename)
            entry.size = info.file_size
            entry.mtime = int(datetime.datetime(*info.date_time, tzinfo=datetime.timezone.utc).timestamp())
            with zip_file.open(info) as file:
                tar_file.addfile(entry, file)


def extract(archive, source, target):
    """Writes the file the source names: an archive member, the download decompressed, decoded from base64 or
    repacked from a zip into a tar, or the download itself."""
    member = source.get("member")
    if source.get("base64"):
        target.write_bytes(base64.b64decode(archive.read_bytes()))
    elif source.get("repack") == "tar":
        repack(archive, target)
    elif member is None and (source.get("gunzip") or source.get("decompress")):
        with DECOMPRESSORS[archive.suffix](archive, "rb") as file, open(target, "wb") as out:
            shutil.copyfileobj(file, out)
    elif member is None:
        shutil.copyfile(archive, target)
    elif archive.name.endswith(".zip"):
        with zipfile.ZipFile(archive) as zip_file, zip_file.open(member) as file, open(target, "wb") as out:
            shutil.copyfileobj(file, out)
    else:
        with tarfile.open(archive) as tar_file:
            file = tar_file.extractfile(member)
            if file is None:
                raise SystemExit(f"{archive.name}: {member} is not a file")
            with file, open(target, "wb") as out:
                shutil.copyfileobj(file, out)


def same(a, b):
    return Path(a).stat().st_size == Path(b).stat().st_size and sha256(a) == sha256(b)


def prepare(source, cache, target):
    """Writes the file a source names, from a download or from a local path."""
    if "path" not in source:
        extract(fetch(source, cache), source, target)
        return
    shutil.copyfile(source["path"], target)
    if "sha256" in source and sha256(target) != source["sha256"]:
        target.unlink()
        raise SystemExit(f"{source['path']}: SHA-256 differs from the pairs file")


def table(results, updates):
    if not results:
        return "No completed pairs."
    lines = ["Paired elapsed-time ratios (weld / competitor), by measurement window. "
             "CI: paired bootstrap 95%; dispersion: median absolute deviation. CLI timings include process start.",
             "", "| pair | comparison | window | rounds | median ratio | MAD | 95% CI |",
             "|---|---|---:|---:|---:|---:|---|"]
    for r in results:
        for name, windows in r["paired"].items():
            for window in windows:
                ci = window["ci95"]
                interval = f"{ci[0]:.3f}-{ci[1]:.3f}" if ci else "unavailable (one sample)"
                lines.append(f"| {r['name']} | {name} | {window['window'] + 1} | {window['n']} "
                             f"| {window['median']:.3f} | {window['mad']:.3f} | {interval} |")
    lines += ["", "Requested thread counts are stored per sample; they are not counts of workers a tool started."]
    lines += ["", "Per-operation command-line measurements (all windows pooled for descriptive medians only; "
              "use the separate-window paired comparisons for decisions):", "",
              "| pair | operation | samples | requested threads | median elapsed s | median CPU s | peak MiB | patch bytes min-max |",
              "|---|---|---:|---|---:|---:|---:|---|"]
    for r in results:
        for name, summary in r["summaries"].items():
            requested = ",".join(sorted({str(s.get("requested_threads") or "auto") for s in r["samples"][name]}))
            lines.append(f"| {r['name']} | {name} | {summary['n']} | {requested} | {summary['median_s']:.6f} "
                         f"| {summary['median_cpu_s']:.6f} | {summary['peak_bytes'] / (1 << 20):.1f} "
                         f"| {summary['patch_bytes'][0]}-{summary['patch_bytes'][1]} |")
    msdelta = [(r, name) for r in results for name in ("msdelta", "msdelta-raw") if name in r]
    if msdelta:
        lines += ["", "MSDelta (msdelta.dll with the CRC32 signature; msdelta is DELTA_FILE_TYPE_SET_EXECUTABLES_LATEST, "
                  "msdelta-raw DELTA_FILE_TYPE_SET_RAW_ONLY). Elapsed times include the Python helper's start; call "
                  "times are inside CreateDeltaW and ApplyDeltaW; peaks include the interpreter:", "",
                  "| pair | tool | delta bytes | weld bytes | delta/weld | create median s | create call s "
                  "| apply median s | apply call s | create peak MiB | apply peak MiB |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for r, name in msdelta:
            weld = r.get("weld")
            if r[name] == "refused":
                lines.append(f"| {r['name']} | {name} | refused ({r['refused'][name]}) | {weld or ''} "
                             "| | | | | | | |")
                continue
            create, apply = r["samples"][f"{name}_diff_t1"], r["samples"][f"{name}_apply"]
            median = lambda values, key: statistics.median(sample[key] for sample in values)
            lines.append(f"| {r['name']} | {name} | {r[name]} | {weld or ''} "
                         f"| {f'{r[name] / weld:.3f}' if weld else ''} | {median(create, 'elapsed_s'):.3f} "
                         f"| {median(create, 'call_s'):.3f} | {median(apply, 'elapsed_s'):.3f} "
                         f"| {median(apply, 'call_s'):.3f} | {max(s['peak_bytes'] for s in create) / (1 << 20):.1f} "
                         f"| {max(s['peak_bytes'] for s in apply) / (1 << 20):.1f} |")
    lines += ["", "Whole-update paired totals (sum each round across files before forming its ratio; "
              "peak memory is the largest per-file peak):", "",
              "| update | measured files | selection | operation | window | weld patch bytes | hdiff patch bytes "
              "| median time ratio | MAD | 95% CI | weld peak MiB | hdiff peak MiB |",
              "|---|---:|---|---|---:|---:|---:|---:|---:|---|---:|---:|"]
    for update in updates:
        rows = [r for r in results if r.get("update") == update["name"]]
        if not rows or not all("weld" in r and "hdiffz" in r for r in rows):
            continue
        complete = set(update.get("expected_pairs", [])) == {r["name"] for r in rows}
        keys = set.intersection(*(set(r["samples"]) for r in rows))
        comparisons = [("apply", "weld_apply", "hdiffz_apply")]
        comparisons += [(key.replace("weld_", ""), key, key.replace("weld_", "hdiffz_"))
                        for key in sorted(keys) if key.startswith("weld_diff_")]
        for label, a_key, b_key in comparisons:
            if not {a_key, b_key} <= keys:
                continue
            for window in sorted({s["window"] for s in rows[0]["samples"][a_key]}):
                grouped = [[s for s in r["samples"][key] if s["window"] == window]
                           for key in (a_key, b_key) for r in rows]
                if len({len(group) for group in grouped}) != 1:
                    raise ValueError("cannot aggregate updates with unequal round counts")
                totals = [[sum(group[i]["elapsed_s"] for group in groups) for i in range(len(groups[0]))]
                          for groups in (grouped[:len(rows)], grouped[len(rows):])]
                p = paired(*totals)
                ci = p["ci95"]
                interval = f"{ci[0]:.3f}-{ci[1]:.3f}" if ci else "unavailable"
                peak = [max(s["peak_bytes"] for r in rows for s in r["samples"][key] if s["window"] == window) / (1 << 20)
                        for key in (a_key, b_key)]
                lines.append(f"| {update['name']} | {len(rows)} | {'whole update' if complete else 'partial'} "
                             f"| {label} | {window + 1} | {sum(r['weld'] for r in rows)} | {sum(r['hdiffz'] for r in rows)} "
                             f"| {p['median']:.3f} | {p['mad']:.3f} | {interval} | {peak[0]:.1f} | {peak[1]:.1f} |")
    small = [r for r in results if r["new"] <= 1 << 20 and "apply" in r["paired"]]
    if small:
        lines += ["", "Small files (new file at most 1 MiB), individual paired apply ratios:", ""]
        for r in small:
            lines.append(f"- {r['name']} ({r['new']} bytes): " + ", ".join(
                f"window {w['window'] + 1}: {w['median']:.3f}, MAD {w['mad']:.3f}" for w in r["paired"]["apply"]))
    required = {"weld", "hdiffz", "zstd", "bsdiff", "weld_diff1_s", "hdiffz1_s", "bsdiff_s", "zstd_s"}
    if not all(required <= r.keys() and isinstance(r.get("bsdiff"), int) and isinstance(r.get("zstd"), int) for r in results):
        return "\n".join(lines)
    return "\n".join(lines) + "\n\nLegacy best-of-runs fields (ratios of separate best times; estimates, "\
        "not the paired statistics above):\n\n" + legacy_table(results, updates)


def legacy_table(results, updates):
    mib = 1 << 20
    lines = ["| pair | kind | old | new | weld | hdiffz | weld/hdiffz | zstd | bsdiff | weld diff s | hdiffz s "
             "| weld diff 1T s | hdiffz 1T s | weld apply s | hpatchz s | weld apply peak MiB | header MiB "
             "| hpatchz peak MiB |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in results:
        lines.append(
            f"| {r['name']} | {r['kind']} | {r['old']} | {r['new']} | {r['weld']} | {r['hdiffz']} "
            f"| {r['weld'] / r['hdiffz']:.3f} | {r['zstd']} | {r['bsdiff']} | {r['weld_diff_s']:.3f} "
            f"| {r['hdiffz_s']:.3f} | {r['weld_diff1_s']:.3f} | {r['hdiffz1_s']:.3f} | {r['weld_apply_s']:.3f} "
            f"| {r['hpatchz_s']:.3f} | {r['weld_apply_peak'] / mib:.1f} | {r['weld_memory'] / mib:.1f} "
            f"| {r['hpatchz_peak'] / mib:.1f} |")
    ratio = statistics.median(r["weld"] / r["hdiffz"] for r in results)
    diff_time = statistics.median(r["weld_diff_s"] / r["hdiffz_s"] for r in results)
    diff_time1 = statistics.median(r["weld_diff1_s"] / r["hdiffz1_s"] for r in results)
    apply_time = statistics.median(r["weld_apply_s"] / r["hpatchz_s"] for r in results)
    lines.append("")
    requested = results[0]["samples"][next(key for key in results[0]["samples"] if key.startswith("weld_diff_t"))][0]["requested_threads"]
    lines.append(f"median weld/hdiffz size {ratio:.3f}, diff time {diff_time:.3f} ({requested} requested threads each) "
                 f"and {diff_time1:.3f} (one thread each), apply time {apply_time:.3f}; "
                 f"largest header memory {max(r['weld_memory'] for r in results) / mib:.1f} MiB")
    lines += ["", "zstd -19 --long=31 --patch-from and bsdiff4 (one thread each; bsdiff4 runs inside Python):", "",
              "| pair | zstd | zstd diff s | zstd apply s | zstd diff peak MiB | zstd apply peak MiB | bsdiff "
              "| bsdiff s | bspatch s | bsdiff peak MiB | bspatch peak MiB |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in results:
        lines.append(
            f"| {r['name']} | {r['zstd']} | {r['zstd_s']:.3f} | {r['unzstd_s']:.3f} | {r['zstd_peak'] / mib:.1f} "
            f"| {r['unzstd_peak'] / mib:.1f} | {r['bsdiff']} | {r['bsdiff_s']:.3f} | {r['bspatch_s']:.3f} "
            f"| {r['bsdiff_peak'] / mib:.1f} | {r['bspatch_peak'] / mib:.1f} |")
    timed = [r for r in results if "in_process" in r]
    if timed:
        lines += ["", f"In process, median of {timed[0]['in_process']['runs']} ms (weld_apply_bench; hpatch with "
                  "hpatchz's 8 MiB cache, file to file through hpatchz's file streams and from memory into a new "
                  "buffer; hashes are the two BLAKE3 hashes weld checks):", "",
                  "| pair | weld apply_file | hpatch file | weld apply on spans | hpatch in memory | hashes "
                  "| apply_file/hpatch file | spans/hpatch | spans/(hpatch + hashes), estimate |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        ratios = []
        for r in timed:
            m = {key: value[1] for key, value in r["in_process"].items() if key.endswith("_ms") and isinstance(value, list)}
            ratios.append((m["weld_file_ms"] / m["hpatch_file_ms"],
                           m["weld_memory_ms"] / (m["hpatch_memory_ms"] + m["hashes_ms"])))
            lines.append(
                f"| {r['name']} | {m['weld_file_ms']:.2f} | {m['hpatch_file_ms']:.2f} | {m['weld_memory_ms']:.2f} "
                f"| {m['hpatch_memory_ms']:.2f} | {m['hashes_ms']:.2f} | {ratios[-1][0]:.3f} "
                f"| {m['weld_memory_ms'] / m['hpatch_memory_ms']:.3f} | {ratios[-1][1]:.3f} |")
        lines += ["", f"median apply_file/hpatch file {statistics.median(f for f, _ in ratios):.3f}, "
                  f"spans/(hpatch + hashes) estimate {statistics.median(s for _, s in ratios):.3f}"]
        lines += ["", "Directly timed checksum-inclusive hpatch comparisons (both BLAKE3 checks; "
                  "file mode includes reading the old file and produced file; memory mode hashes its actual result). "
                  "These are warm in-process samples, independent of the CLI cache policy:", "",
                  "| pair | window | hpatch requested threads | file/raw | file/checked | memory/raw | memory/checked |",
                  "|---|---:|---:|---:|---:|---:|---:|"]
        for r in timed:
            for window in r["in_process_windows"]:
                p = window["paired"]
                lines.append(f"| {r['name']} | {window['window'] + 1} | {window['hpatch_requested_threads']} | {p['file_raw']['median']:.3f} "
                             f"| {p['file_checked']['median']:.3f} | {p['memory_raw']['median']:.3f} "
                             f"| {p['memory_checked']['median']:.3f} |")
    if updates:
        lines += ["", "Each update in total (times are sums, peaks the largest of its files):", "",
                  "| update | files | unchanged | added | removed | weld | hdiffz | weld/hdiffz | weld diff s "
                  "| hdiffz s | weld diff 1T s | hdiffz 1T s | weld apply s | hpatchz s | weld diff peak MiB "
                  "| hdiffz peak MiB | weld apply peak MiB | hpatchz peak MiB |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for update in updates:
            rows = [r for r in results if r["update"] == update["name"]]
            if not rows:
                continue
            total = {key: sum(r[key] for r in rows) for key in (
                "weld", "hdiffz", "weld_diff_s", "hdiffz_s", "weld_diff1_s", "hdiffz1_s", "weld_apply_s", "hpatchz_s")}
            peak = {key: max(r[key] for r in rows) for key in (
                "weld_diff_peak", "hdiffz_peak", "weld_apply_peak", "hpatchz_peak")}
            lines.append(
                f"| {update['name']} | {len(rows)} | {len(update.get('unchanged', []))} "
                f"| {len(update.get('added', []))} | {len(update.get('removed', []))} | {total['weld']} "
                f"| {total['hdiffz']} | {total['weld'] / total['hdiffz']:.3f} | {total['weld_diff_s']:.3f} "
                f"| {total['hdiffz_s']:.3f} | {total['weld_diff1_s']:.3f} | {total['hdiffz1_s']:.3f} "
                f"| {total['weld_apply_s']:.3f} | {total['hpatchz_s']:.3f} | {peak['weld_diff_peak'] / mib:.1f} "
                f"| {peak['hdiffz_peak'] / mib:.1f} | {peak['weld_apply_peak'] / mib:.1f} "
                f"| {peak['hpatchz_peak'] / mib:.1f} |")
        for update in updates:
            for what in ("added", "removed"):
                if update.get(what):
                    lines.append(f"\n{update['name']} {what}, not patched: {', '.join(update[what])}")
    generation = [r for r in results if r.get("diff_in_process")]
    if generation:
        lines += ["", "Direct in-process generation (warm, normal patch self-check included for weld and HDiffPatch; "
                  "HDiffPatch uses -m-6 -SD -c-zstd-19-23 settings). CPU/peak fields in JSON measure the entire driver, "
                  "including input loading and untimed validation:", "",
                  "| pair | window | requested threads | file weld/hdiff | memory weld/hdiff | file 95% CI | memory 95% CI |",
                  "|---|---:|---:|---:|---:|---|---|"]
        for row in generation:
            for window in row["diff_in_process"]:
                file, memory = (window["paired"][key] for key in ("file", "memory"))
                lines.append(f"| {row['name']} | {window['window'] + 1} | {window['requested_threads']} "
                             f"| {file['median']:.3f} | {memory['median']:.3f} | {file['ci95']} | {memory['ci95']} |")
    bidiff = [(row, sample) for row in results for sample in row.get("bidiff_diff_in_process", [])]
    if bidiff:
        lines += ["", "In-process bidiff generation (warm, persistent Rayon pool; its normal generation API has no "
                  "timed patch self-check). Every generated patch is applied and checked outside timing:", "",
                  "| pair | competitor | window | requested threads | file median ms | memory median ms | file patch bytes min-max |",
                  "|---|---|---:|---:|---:|---:|---|"]
        for row, sample in bidiff:
            sizes = sample["file_patch_bytes"]
            lines.append(f"| {row['name']} | {sample['competitor']} | {sample['window'] + 1} | {sample['requested_threads']} "
                         f"| {statistics.median(sample['file_ms']):.3f} | {statistics.median(sample['memory_ms']):.3f} "
                         f"| {min(sizes)}-{max(sizes)} |")
    return "\n".join(lines)


def find_tool(build, name):
    candidates = [build / "bin" / f"weld{EXE}"] if name == "weld" else sorted(
        (build / "vcpkg_installed").glob(f"*/tools/*/{name}{EXE}"))
    if name != "weld":
        candidates += sorted((build / "vcpkg_installed").glob(f"*/bin/{name}{EXE}"))
    for path in candidates:
        if path.exists():
            return path
    raise SystemExit(f"no {name} in {build}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--build", type=Path, required=True, help="a release build folder")
    parser.add_argument("--pairs", type=Path, help="a file laid out like pairs.json to run instead")
    parser.add_argument("--data", type=Path, help="input cache directory (use ext4 in WSL2)")
    parser.add_argument("--protocol", choices=("screen", "confirm"), default="screen")
    parser.add_argument("--runs", type=int, help="override both diff and apply rounds (legacy option)")
    parser.add_argument("--diff-runs", type=int, help="default: 3 screen, 7 confirm")
    parser.add_argument("--apply-runs", type=int, help="default: 3 screen, 21 confirm")
    parser.add_argument("--yardstick-runs", type=int, help="rounds of zstd, bsdiff, xdelta3 and MSDelta; default: 3/7")
    parser.add_argument("--threads", type=int, nargs="+", default=[32, 1], help="weld/hdiffz diff thread counts")
    parser.add_argument("--hpatch-threads", type=int, nargs="+", default=[1, 2, 3, 4, 5],
                        help="supported hpatchz apply configurations (default: all 1..5)")
    parser.add_argument("--hdiff-format", choices=("SD", "WD"), default="SD")
    parser.add_argument("--hdiff-window", choices=("2m", "4m-128k", "16m-256k"), help="also test windowed matching")
    parser.add_argument("--windows", type=int, help="measurement windows; default: 1 screen, 2 confirm")
    parser.add_argument("--window-gap", type=float, default=60, help="idle seconds between confirmation windows")
    parser.add_argument("--cache", choices=("warm", "old-file-evicted"), default="warm")
    parser.add_argument("--lock-file", type=Path, default=os.environ.get("WELD_BENCH_LOCK"),
                        help="a file other work creates while it uses the machine; wait while it exists, stop if it appears")
    parser.add_argument("--quiet-seconds", type=float, default=90, help="seconds the lock file must stay absent before work")
    parser.add_argument("--output", type=Path, help="new evidence directory (default: timestamped under bench/runs)")
    parser.add_argument("--weld", type=Path, help="the weld executable to measure (default: <build>/bin/weld)")
    parser.add_argument("--tool", action="append", default=[], metavar="NAME=PATH", help="override a benchmark tool")
    parser.add_argument("--tool-manifest", type=Path, help="builds.json from prepare_competitors.py")
    parser.add_argument("--baseline-weld", type=Path, help="previous best weld executable, paired against this build")
    parser.add_argument("--baseline-revision", help="source revision recorded when the reference executable was built")
    parser.add_argument("--competitors", nargs="+", choices=(
        "weld", "weld-general", "weld-nomap", "weld-fast", "weld-max", "weld-mem",
        "weld-l1", "weld-l3", "weld-l6", "weld-l10", "weld-l15",
        "weld-gen-l1", "weld-gen-l3", "weld-gen-l6", "weld-gen-l10", "weld-gen-l15",
        "hdiffz", "hdiffz-wd", "hdiffz-s", "hdiffz-lzma2", "hdiffz-l3", "hdiffz-l9", "hdiffz-fast", "hdiffz-max",
        "zstd", "zstd-3", "zstd-9", "zstd-fast", "zstd-max",
        "bsdiff", "qbdiff",
        "xdelta3", "xdelta3-1", "xdelta3-6", "xdelta3-fast", "xdelta3-max",
        "bidiff", "bidiff-max",
        "msdelta", "msdelta-raw",
        "zucchini", "zucchini-xz", "courgette"),
        default=["weld", "hdiffz", "zstd", "bsdiff"])
    parser.add_argument("--weld-memory", type=int, default=0, help="memory budget in MiB for weld diff (0 = none)")
    parser.add_argument("--only", nargs="*", help="pair names to run")
    parser.add_argument("--downloads", type=Path, help="download cache (default: <build>/bench/downloads)")
    parser.add_argument("--tolerate-failures", action="store_true",
                        help="record a tool that fails or runs out of memory on a pair, and go on without it")
    parser.add_argument("--timeout", type=float, help="seconds after which a tool's run is stopped and counts as failed")
    parser.add_argument("--process-only", action="store_true",
                        help="measure the command-line tools only, without the in-process drivers")
    args = parser.parse_args()
    confirmation = args.protocol == "confirm"
    def selected(*values):
        return next(value for value in values if value is not None)
    args.diff_runs = selected(args.diff_runs, args.runs, 7 if confirmation else 3)
    args.apply_runs = selected(args.apply_runs, args.runs, 21 if confirmation else 3)
    args.yardstick_runs = selected(args.yardstick_runs, 7 if confirmation else 3)
    args.windows = selected(args.windows, 2 if confirmation else 1)
    if min(args.diff_runs, args.apply_runs, args.yardstick_runs, args.windows, *args.threads) < 1:
        parser.error("rounds, windows and thread counts must be positive")
    if args.quiet_seconds < 0 or args.window_gap < 0:
        parser.error("quiet time and window gap must be nonnegative")
    if not set(args.hpatch_threads) <= {1, 2, 3, 4, 5} or 1 not in args.hpatch_threads:
        parser.error("hpatch thread counts must be in 1..5 and include the one-thread baseline")
    if WINDOWS and args.cache != "warm":
        parser.error("Windows cache eviction has not been demonstrated; cold results are unavailable")
    msdelta = [name for name in args.competitors if name.startswith("msdelta")]
    if msdelta and not WINDOWS:
        parser.error("MSDelta runs only on Windows")
    args.threads = list(dict.fromkeys(args.threads))
    args.hpatch_threads = list(dict.fromkeys(args.hpatch_threads))
    args.competitors = list(dict.fromkeys(args.competitors))
    if "weld-mem" in args.competitors and "weld" not in args.competitors:
        parser.error("weld-mem applies weld's patch: select weld too")
    gate = QuietMachine(args.lock_file, args.quiet_seconds)
    gate.wait()

    build = args.build.resolve()
    overrides = {}
    for entry in args.tool:
        name, separator, path = entry.partition("=")
        if not separator or not Path(path).is_file():
            parser.error("--tool expects NAME=PATH naming an existing file")
        overrides[name] = Path(path).resolve()
    if args.weld:
        if not args.weld.is_file():
            parser.error("--weld expects an existing executable")
        overrides["weld"] = args.weld.resolve()
    if args.baseline_weld:
        if "weld" not in args.competitors or not args.baseline_weld.is_file():
            parser.error("--baseline-weld requires weld selected and an existing reference executable")
        overrides["weld-baseline"] = args.baseline_weld.resolve()
        args.competitors.insert(1, "weld-baseline")
    tool_manifest = args.tool_manifest or build.parent / "bench-deps" / "builds.json"
    tool_builds = json.loads(tool_manifest.read_text()) if tool_manifest.exists() else {}
    for name, entry in tool_builds.get("tools", {}).items():
        path = Path(entry["path"])
        if name not in overrides and path.exists():
            if sha256(path) != entry["sha256"]:
                parser.error(f"{name}: executable differs from the recorded build")
            overrides[name] = path
    required = set()
    for name in args.competitors:
        if name in ("bsdiff", "msdelta", "msdelta-raw"):
            continue
        if name == "weld-baseline":
            required.add("weld-baseline")
        elif name.startswith("weld"):
            required.add("weld")
        elif name in ("hdiffz-lzma2", "hdiffz-max"):
            required.update(("hdiffz-lzma2", "hpatchz-lzma2"))
        elif name.startswith("hdiffz"):
            required.update(("hdiffz", "hpatchz"))
        elif name.startswith("bidiff"):
            required.add("bidiff")
        elif name.startswith("xdelta3"):
            required.add("xdelta3")
        elif name.startswith("zstd"):
            required.add("zstd")
        elif name == "qbdiff":
            required.update(("qbdiff", "qbpatch"))
        elif name == "zucchini":
            required.update(("zucchini", "zstd"))
        elif name == "zucchini-xz":
            required.update(("zucchini", "xz"))
        else:
            required.add(name)
    path_lookup = ("xdelta3", "bidiff", "qbdiff", "qbpatch", "zucchini", "courgette", "xz", "hdiffz-lzma2", "hpatchz-lzma2")
    tools = {name: overrides.get(name) or (Path(shutil.which(name)) if name in path_lookup and shutil.which(name)
                                         else find_tool(build, name))
             for name in sorted(required)}
    bsdiff_version = importlib.metadata.version("bsdiff4") if "bsdiff" in args.competitors else None
    for name in args.competitors:
        if name == "weld-baseline":
            continue
        if name.startswith("weld"):
            tools[name] = tools["weld"]
        elif name == "bidiff-max":
            tools[name] = tools["bidiff"]
        elif name == "hdiffz-max":
            tools[name] = tools["hdiffz-lzma2"]
        elif name.startswith("hdiffz") and name != "hdiffz-lzma2":
            tools[name] = tools["hdiffz"]
        elif name.startswith("xdelta3"):
            tools[name] = tools["xdelta3"]
        elif name.startswith("zstd"):
            tools[name] = tools["zstd"]
    apply_bench = build / "bin" / f"weld_apply_bench{EXE}"
    tools["apply_bench"] = overrides.get("apply_bench") or (apply_bench if apply_bench.exists() else None)
    diff_bench = build / "bin" / f"weld_diff_bench{EXE}"
    tools["diff_bench"] = overrides.get("diff_bench") or (diff_bench if diff_bench.exists() else None)
    tools["bidiff_bench"] = overrides.get("bidiff_bench")
    if args.process_only:
        tools.update(apply_bench=None, diff_bench=None, bidiff_bench=None)
    if sys.platform.startswith("linux"):
        runner = overrides.get("process_bench") or build / "bin" / "weld_process_bench"
        if not runner.is_file():
            parser.error("build weld_process_bench first: Linux child memory must be measured by the native launcher")
        tools["process_bench"] = runner
        os.environ["WELD_BENCH_RUNNER"] = str(runner)
    listing = json.loads((args.pairs or PAIRS).read_text())
    pairs = listing["pairs"]
    if args.only:
        pairs = [pair for pair in pairs if pair["name"] in args.only]
    if not pairs:
        parser.error("no matching pairs")
    folder = (args.data or (build / "bench" / args.pairs.stem if args.pairs else build / "bench")).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    args.output = (args.output or folder / "runs" / stamp).resolve()
    args.output.mkdir(parents=True, exist_ok=False)
    filesystems = {}
    if sys.platform.startswith("linux"):
        filesystems = {key: capture(["findmnt", "-n", "-T", path, "-o", "FSTYPE,SOURCE,TARGET"])
                       for key, path in (("inputs", folder), ("outputs", args.output))}
        if "microsoft" in Path("/proc/version").read_text().lower():
            if any(not entry["output"].startswith("ext4 ") for entry in filesystems.values()):
                parser.error("WSL2 measurements require ext4 inputs AND outputs; select --data and --output accordingly")
    provenance = metadata(build, tools, {key: str(value) if isinstance(value, Path) else value
                                        for key, value in vars(args).items()}, sha256)
    provenance["pairs_file"] = {"path": str(args.pairs or PAIRS),
                                "sha256": sha256(args.pairs or PAIRS)}
    provenance["filesystems"] = filesystems
    provenance["bsdiff4_version"] = bsdiff_version
    if msdelta:
        library = json.loads(capture([sys.executable, HERE / "msdelta.py", "version"])["output"])
        provenance["msdelta"] = {**library, "sha256": sha256(library["path"]),
                                 "helper_sha256": sha256(HERE / "msdelta.py")}
    provenance["competitor_builds"] = tool_builds
    provenance["status"] = "running"
    save(args.output / "metadata.json", provenance)
    results = []
    try:
        for pair in pairs:
            if not pair["name"] or any(c in pair["name"] for c in ("/", "\\")) or pair["name"] in (".", ".."):
                raise ValueError("pair names must be plain file names")
            gate.check()
            for side in ("old", "new"):
                target = folder / f"{pair['name']}.{side}"
                if not target.exists():
                    prepare(pair[side], args.downloads or build / "bench" / "downloads", target)
                elif "path" in pair[side]:
                    expected = pair[side].get("sha256") or sha256(Path(pair[side]["path"]))
                    if sha256(target) != expected:
                        raise ValueError(f"stale cached input: {target}")
            print(f"{pair['name']} ...", file=sys.stderr, flush=True)
            results.append(measure(pair, folder, tools, args, gate, sha256, same))
            save(args.output / "results.json", results)
        gate.check()
        updates = [{**update, "expected_pairs": [pair["name"] for pair in listing["pairs"] if pair.get("update") == update["name"]]}
                   for update in listing.get("updates", [])]
        report = table(results, updates)
        (args.output / "report.md").write_text(report + "\n", encoding="utf-8")
        # Preserve the historical result location only after every pair and the report succeed.
        save(folder / "results.json", results)
        provenance["status"] = "complete"
    except BaseException as error:
        provenance["status"] = "interrupted-discard" if isinstance(error, Interrupted) else "failed"
        provenance["error"] = str(error)
        raise
    finally:
        provenance["finished_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        save(args.output / "metadata.json", provenance)
    print(report)


if __name__ == "__main__":
    main()
