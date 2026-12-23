"""Alternating benchmark rounds with every generated patch and output verified outside timing."""

import json
import re
import statistics
import sys
import time
from pathlib import Path

from measurement import Interrupted, paired, prepare_cache, run, save

MSDELTA = Path(__file__).resolve().parent / "msdelta.py"
ZUCCHINI_WRAP = Path(__file__).resolve().parent / "zucchini_wrap.py"

WELD_LEVEL_RE = re.compile(r"^weld(?:-(gen))?-l(\d+)$")
HDIFF_LEVEL_RE = re.compile(r"^hdiffz-l(\d+)$")
ZSTD_LEVEL_RE = re.compile(r"^zstd-(\d+)$")
XDELTA_LEVEL_RE = re.compile(r"^xdelta3-(\d+)$")
REFUSABLE = ("msdelta", "msdelta-raw", "zucchini", "zucchini-xz", "courgette", "qbdiff", "bsdiff")
# Tools that apply another tool's patch in another way, and do not diff.
APPLY_ONLY = {"weld-mem": "weld"}
# bsdiff holds about 17 times the old file; above this it does not fit beside the other inputs in 32 GiB.
BSDIFF_LIMIT = 1 << 30


def failure(error):
    """What a failed tool reported, without the command line that precedes it."""
    _, separator, reported = str(error).partition(" failed with ")
    return ("failed with " + reported if separator else str(error))[:240]


def rotate(items, round_number):
    if not items:
        return []
    offset = round_number % len(items)
    return items[offset:] + items[:offset]


def is_multithreaded_core(name):
    return (name.startswith("weld") or name.startswith("hdiffz") or name.startswith("bidiff")
            or name == "qbdiff")


def measure(pair, folder, tools, args, gate, sha256, same):
    old, new = (folder / f"{pair['name']}.{side}" for side in ("old", "new"))
    work = args.output / "patches" / pair["name"]
    work.mkdir(parents=True, exist_ok=True)
    result = {"name": pair["name"], "kind": pair["kind"], "update": pair.get("update"),
              "old": old.stat().st_size, "new": new.stat().st_size,
              "inputs": {side: {"path": str(path), "sha256": sha256(path)} for side, path in (("old", old), ("new", new))},
              "samples": {}, "paired": {}, "summaries": {}, "in_process_windows": [], "status": "running"}
    out = work / "output"
    patches = {name: work / f"{name}.patch" for name in args.competitors}
    for name, source in APPLY_ONLY.items():
        if name in patches:
            patches[name] = patches[source]
    patch_digests = {}
    refused = {}
    stated_memory = {}
    if "bsdiff" in patches and old.stat().st_size > BSDIFF_LIMIT:
        refused["bsdiff"] = "not run: bsdiff needs about 17 times the old file in memory"
    tolerate = getattr(args, "tolerate_failures", False)
    timeout = getattr(args, "timeout", None)
    samples = result["samples"]
    weld_memory = getattr(args, "weld_memory", 0) or 0

    def check_output():
        if not same(out, new):
            raise RuntimeError(f"{pair['name']}: incorrect output")
        out.unlink()

    def apply_command(name, hpatch_threads=1):
        patch = patches[name]
        if name == "weld-nomap":
            return [tools[name], "apply", "--no-map-old", old, patch, out]
        if name == "weld-mem":
            # The memory the patch states it needs to apply front to back; weld refuses a lower limit.
            if patch not in stated_memory:
                info = run([tools["weld"], "info", patch], gate)["stdout"]
                needed = int(next(line.split()[-1] for line in info.splitlines() if line.startswith("apply memory")))
                stated_memory[patch] = -(-needed // (1 << 20))
            return [tools[name], "apply", "--memory", str(stated_memory[patch]), old, patch, out]
        if name.startswith("weld"):
            return [tools[name], "apply", old, patch, out]
        if name in ("hdiffz-lzma2", "hdiffz-max"):
            return [tools["hpatchz-lzma2"], f"-p-{hpatch_threads}", old, patch, out]
        if name.startswith("hdiffz"):
            return [tools["hpatchz"], f"-p-{hpatch_threads}", old, patch, out]
        if name.startswith("zstd"):
            return [tools["zstd"], "-q", "-d", "--long=31", f"--patch-from={old}", patch, "-o", out]
        if name == "xdelta3-max":
            return [tools["xdelta3"], "-f", "-d", "-B", str(old.stat().st_size), "-s", old, patch, out]
        if name.startswith("xdelta3"):
            return [tools["xdelta3"], "-f", "-d", "-s", old, patch, out]
        if name.startswith("bidiff"):
            return [tools[name], "patch", old, patch, out]
        if name == "qbdiff":
            return [tools["qbpatch"], old, out, patch]
        if name == "zucchini":
            return [sys.executable, ZUCCHINI_WRAP, "apply", "zstd", tools["zucchini"], tools["zstd"], old, patch, out]
        if name == "zucchini-xz":
            return [sys.executable, ZUCCHINI_WRAP, "apply", "xz", tools["zucchini"], tools["xz"], old, patch, out]
        if name == "courgette":
            return [tools["courgette"], "-apply", old, patch, out]
        if name.startswith("msdelta"):
            return [sys.executable, MSDELTA, "apply", old, patch, out]
        return [sys.executable, "-c", "import bsdiff4,sys; bsdiff4.file_patch(*sys.argv[1:])", old, out, patch]

    def diff_command(name, threads):
        patch = patches[name]
        if name.startswith("weld"):
            extra = []
            m = WELD_LEVEL_RE.match(name)
            if name == "weld-general" or (m and m.group(1) == "gen"):
                extra.append("--no-exe")
            if m:
                extra += ["--level", m.group(2)]
            extra += {"weld-fast": ["--fast"], "weld-max": ["--max"]}.get(name, [])
            if weld_memory > 0:
                extra += ["--memory", str(weld_memory)]
            return [tools[name], "diff", *extra, "--threads", str(threads), old, new, patch]
        if name == "hdiffz-lzma2":
            return [tools["hdiffz-lzma2"], "-m-6", "-SD", "-c-lzma2-9-23", f"-p-{threads}", old, new, patch]
        if name == "hdiffz-max":
            return [tools["hdiffz-lzma2"], "-m-6", "-SD", "-c-lzma2-9-16m", f"-p-{threads}", old, new, patch]
        if name == "hdiffz-fast":
            return [tools["hdiffz"], "-s-64", "-SD", "-c-zstd-3-23", f"-p-{threads}", old, new, patch]
        if name == "hdiffz-s":
            return [tools["hdiffz"], "-s-64m", "-SD", "-c-zstd-19-23", f"-p-{threads}", old, new, patch]
        if name == "hdiffz-wd":
            return [tools["hdiffz"], "-m-6", "-WD", "-c-zstd-19-23", f"-p-{threads}", old, new, patch]
        if m := HDIFF_LEVEL_RE.match(name):
            return [tools["hdiffz"], "-m-6", "-SD", f"-c-zstd-{m.group(1)}-23", f"-p-{threads}", old, new, patch]
        if name == "hdiffz":
            mode = ["-m-6", "-" + getattr(args, "hdiff_format", "SD")]
            if getattr(args, "hdiff_window", None):
                mode.append("-w-" + args.hdiff_window)
            return [tools[name], *mode, "-c-zstd-19-23", f"-p-{threads}", old, new, patch]
        if name.startswith("zstd"):
            m = ZSTD_LEVEL_RE.match(name)
            level = int(m.group(1)) if m else {"zstd-fast": 3, "zstd-max": 22}.get(name, 19)
            return [tools["zstd"], "-q", *(["--ultra"] if level > 19 else []), f"-{level}", "--long=31", "-T1",
                    f"--patch-from={old}", new, "-o", patch]
        if name == "xdelta3-max":
            return [tools["xdelta3"], "-f", "-9", "-S", "lzma", "-B", str(old.stat().st_size), "-e", "-s", old, new, patch]
        if name.startswith("xdelta3"):
            m = XDELTA_LEVEL_RE.match(name)
            level = m.group(1) if m else "1" if name == "xdelta3-fast" else "9"
            return [tools["xdelta3"], "-f", f"-{level}", "-e", "-s", old, new, patch]
        if name.startswith("bidiff"):
            return [tools[name], "diff", "--threads", str(threads), *(["--max"] if name == "bidiff-max" else []), old, new, patch]
        if name == "qbdiff":
            return [tools["qbdiff"], old, new, patch]
        if name == "zucchini":
            return [sys.executable, ZUCCHINI_WRAP, "gen", "zstd", tools["zucchini"], tools["zstd"], old, new, patch]
        if name == "zucchini-xz":
            return [sys.executable, ZUCCHINI_WRAP, "gen", "xz", tools["zucchini"], tools["xz"], old, new, patch]
        if name == "courgette":
            return [tools["courgette"], "-gen", old, new, patch]
        if name.startswith("msdelta"):
            return [sys.executable, MSDELTA, "create", "raw" if name == "msdelta-raw" else "exe", old, new, patch]
        return [sys.executable, "-c", "import bsdiff4,sys; bsdiff4.file_diff(*sys.argv[1:])", old, new, patch]

    def record(key, name, command, window, round_number, order, threads, diff=False):
        out.unlink(missing_ok=True)
        if diff:
            patches[name].unlink(missing_ok=True)
        cache = prepare_cache(args.cache, old, [new] if diff else [patches[name]])
        overrides = None
        if name.startswith("bidiff"):
            overrides = {"RAYON_NUM_THREADS": str(threads or args.threads[0])}
        elif name == "qbdiff":
            overrides = {"OMP_NUM_THREADS": str(threads or args.threads[0])}
        try:
            sample = run(command, gate, timeout=timeout, env=overrides)
        except (RuntimeError, TimeoutError) as error:
            if diff and (name in REFUSABLE or tolerate) and not isinstance(error, Interrupted):
                refused[name] = failure(error)
                return
            raise
        if name.startswith("msdelta"):
            reported = json.loads(sample["stdout"])
            if "refused" in reported:
                refused[name] = reported["refused"]
                return
            sample["call_s"] = reported["seconds"]
        elif name.startswith("zucchini"):
            reported = json.loads(sample["stdout"])
            if "refused" in reported:
                refused[name] = reported["refused"]
                return
            sample["zucchini_s"] = reported["zucchini_s"]
            sample["codec_s"] = reported["codec_s"]
            if "raw_patch_bytes" in reported:
                sample["raw_patch_bytes"] = reported["raw_patch_bytes"]
        sample.update(window=window, round=round_number, order=order, cache=cache, requested_threads=threads,
                      patch_bytes=patches[name].stat().st_size)
        if diff:
            digest = sha256(patches[name])
            if name.startswith("weld") and name in patch_digests and patch_digests[name] != digest:
                raise RuntimeError(f"{pair['name']}: weld patch bytes changed across rounds/thread counts")
            patch_digests[name] = digest
            sample["patch_sha256"] = digest
            # Verification applies the actual patch just generated, never a different thread count's last patch.
            try:
                run(apply_command(name), gate, timeout=timeout, env=overrides)
                check_output()
            except (RuntimeError, TimeoutError) as error:
                if (name in REFUSABLE or tolerate) and not isinstance(error, Interrupted):
                    refused[name] = f"verify failed: {failure(error)[:220]}"
                    return
                raise
        else:
            check_output()
        sample["verified"] = True
        samples.setdefault(key, []).append(sample)
        # Retain samples immediately, including partial pairs, but never mark interrupted windows valid.
        save(work / "samples.json", result)

    def compare(label, a_key, b_key, window):
        if a_key not in samples or b_key not in samples:
            return
        a = [s["elapsed_s"] for s in samples[a_key] if s["window"] == window]
        b = [s["elapsed_s"] for s in samples[b_key] if s["window"] == window]
        if a and len(a) == len(b):
            result["paired"].setdefault(label, []).append({"window": window, **paired(a, b)})

    for window in range(args.windows):
        if window:
            print(f"{pair['name']}: waiting {args.window_gap}s before window {window + 1}", file=sys.stderr, flush=True)
            until = time.monotonic() + args.window_gap
            while time.monotonic() < until:
                gate.check()
                time.sleep(min(1, max(0, until - time.monotonic())))
        core = [name for name in args.competitors if is_multithreaded_core(name)]
        others = [name for name in args.competitors if not is_multithreaded_core(name)]
        for thread_index, threads in enumerate(args.threads):
            for round_number in range(args.diff_runs):
                active_core = [n for n in core if n not in refused and n not in APPLY_ONLY]
                for order, name in enumerate(rotate(active_core, round_number + window)):
                    key = f"{name}_diff_t{threads}"
                    record(key, name, diff_command(name, threads), window, round_number, order, threads, diff=True)
            if all(name in core for name in ("weld", "hdiffz")):
                compare(f"diff_t{threads}", f"weld_diff_t{threads}", f"hdiffz_diff_t{threads}", window)
            if "weld" in core:
                if "weld-baseline" in core:
                    compare(f"diff_previous_weld_t{threads}", f"weld_diff_t{threads}", f"weld-baseline_diff_t{threads}", window)
                if "weld-general" in core:
                    compare(f"diff_general_t{threads}", f"weld_diff_t{threads}", f"weld-general_diff_t{threads}", window)
                for name in core:
                    if name not in ("weld", "weld-baseline", "weld-general", "hdiffz") and name not in refused:
                        compare(f"diff_{name}_t{threads}", f"weld_diff_t{threads}", f"{name}_diff_t{threads}", window)
            # Other yardsticks are explicitly CLI operations, with their own thread settings.
            if thread_index == 0:
                for round_number in range(args.yardstick_runs):
                    for order, name in enumerate(rotate([n for n in others if n not in refused], round_number + window)):
                        record(f"{name}_diff_t1", name, diff_command(name, 1), window, round_number, order, 1, diff=True)

        for name, source in APPLY_ONLY.items():
            if name in patches and source in refused:
                refused[name] = refused[source]
        active_core = [n for n in core if n not in refused]
        configurations = [(name, 1) for name in active_core]
        configurations += [(name, count) for name in active_core if name.startswith("hdiffz")
                           for count in getattr(args, "hpatch_threads", [1]) if count != 1]
        configurations += [(name, count) for name in active_core if name.startswith("bidiff") for count in args.threads if count != 1]
        for round_number in range(args.apply_runs):
            for order, (name, count) in enumerate(rotate(configurations, round_number + window)):
                key = f"{name}_apply" + (f"_t{count}" if count != 1 else "")
                record(key, name, apply_command(name, count), window, round_number, order,
                       count if name.startswith(("hdiffz", "bidiff")) else None)
        if all(name in active_core for name in ("weld", "hdiffz")):
            compare("apply", "weld_apply", "hdiffz_apply", window)
            for count in getattr(args, "hpatch_threads", [1]):
                if count != 1:
                    compare(f"apply_hpatch_t{count}", "weld_apply", f"hdiffz_apply_t{count}", window)
        if "weld" in active_core:
            if "weld-baseline" in active_core:
                compare("apply_previous_weld", "weld_apply", "weld-baseline_apply", window)
            if "weld-general" in active_core:
                compare("apply_general", "weld_apply", "weld-general_apply", window)
            for name, count in configurations:
                if name.startswith("bidiff"):
                    key = f"{name}_apply" + (f"_t{count}" if count != 1 else "")
                    compare(f"apply_{name}_t{count}", "weld_apply", key, window)
                elif name not in ("weld", "weld-baseline", "weld-general", "hdiffz") and count == 1:
                    compare(f"apply_{name}", "weld_apply", f"{name}_apply", window)
        for round_number in range(args.yardstick_runs):
            for order, name in enumerate(rotate([n for n in others if n not in refused], round_number + window)):
                record(f"{name}_apply", name, apply_command(name), window, round_number, order, 1)

        if tools.get("apply_bench") and all(name in patches for name in ("weld", "hdiffz")) and getattr(args, "hdiff_format", "SD") == "SD":
            # The in-process benchmark warms inputs by loading them. Never label these samples cold.
            for count in rotate(getattr(args, "hpatch_threads", [1]), window):
                sample = run([tools["apply_bench"], "--runs", args.apply_runs, "--hpatch-threads", count, old, new,
                              patches["weld"], patches["hdiffz"]], gate)
                in_process = json.loads(sample["stdout"])
                in_process["process_measurement"] = {key: value for key, value in sample.items() if key != "stdout"}
                in_process["window"] = window
                raw = in_process["samples_ms"]
                in_process["paired"] = {key: paired(raw[a], raw[b]) for key, a, b in (
                    ("file_raw", "weld_file", "hpatch_file"), ("file_checked", "weld_file", "hpatch_file_checked"),
                    ("memory_raw", "weld_memory", "hpatch_memory"), ("memory_checked", "weld_memory", "hpatch_memory_checked"))}
                result["in_process_windows"].append(in_process)
                if count == 1:
                    result["in_process"] = in_process  # Preserve the existing consumer fields.
        if tools.get("bidiff_bench"):
            for name in (name for name in active_core if name.startswith("bidiff")):
                for count in args.threads:
                    sample = run([tools["bidiff_bench"], "--runs", args.apply_runs, "--threads", count,
                                  old, new, patches[name]], gate)
                    measured = json.loads(sample["stdout"])
                    measured.update(window=window, competitor=name,
                                    process_measurement={key: value for key, value in sample.items() if key != "stdout"})
                    result.setdefault("bidiff_in_process", []).append(measured)

        # These drivers load resident inputs before the timer, so their samples are always warm. They preserve
        # each library's normal self-check policy; generation checks outside timing validate every patch too.
        if (tools.get("diff_bench") and all(name in patches for name in ("weld", "hdiffz"))
                and getattr(args, "hdiff_format", "SD") == "SD" and not getattr(args, "hdiff_window", None)):
            for count in rotate(args.threads, window):
                sample = run([tools["diff_bench"], "--runs", args.diff_runs, "--threads", count, old, new, work], gate)
                measured = json.loads(sample["stdout"])
                measured.update(window=window, process_measurement={key: value for key, value in sample.items() if key != "stdout"})
                raw = measured["samples_ms"]
                measured["paired"] = {name: paired(raw[f"weld_{name}"], raw[f"hdiff_{name}"]) for name in ("file", "memory")}
                digests = [digest for name in ("weld_file", "weld_memory") for digest in measured["patch_hash"][name]]
                previous = result.get("diff_in_process", [])
                if len(set(digests)) != 1 or (previous and previous[0]["patch_hash"]["weld_file"][0] != digests[0]):
                    raise RuntimeError(f"{pair['name']}: in-process weld diff changed patch bytes across configurations")
                result.setdefault("diff_in_process", []).append(measured)
        if tools.get("bidiff_bench"):
            for name in (name for name in active_core if name.startswith("bidiff")):
                for count in rotate(args.threads, window):
                    command = [tools["bidiff_bench"], "--diff", "--runs", args.diff_runs, "--threads", count,
                               *(["--max"] if name == "bidiff-max" else []), old, new, work]
                    sample = run(command, gate)
                    measured = json.loads(sample["stdout"])
                    measured.update(window=window, requested_threads=count, competitor=name,
                                    process_measurement={key: value for key, value in sample.items() if key != "stdout"})
                    result.setdefault("bidiff_diff_in_process", []).append(measured)

    for key, values in samples.items():
        elapsed = [sample["elapsed_s"] for sample in values]
        result["summaries"][key] = {"best_s": min(elapsed), "median_s": statistics.median(elapsed),
                                    "stdev_s": statistics.stdev(elapsed) if len(elapsed) > 1 else 0,
                                    "median_cpu_s": statistics.median(sample["cpu_s"] for sample in values),
                                    "patch_bytes": [min(sample["patch_bytes"] for sample in values),
                                                    max(sample["patch_bytes"] for sample in values)],
                                    "peak_bytes": max(sample["peak_bytes"] for sample in values), "n": len(values)}
    # Legacy fields retain their best-of-runs meaning. Paired statistics live alongside them.
    aliases = {"weld_diff": f"weld_diff_t{args.threads[0]}", "weld_diff1": "weld_diff_t1",
               "hdiffz": f"hdiffz_diff_t{args.threads[0]}", "hdiffz1": "hdiffz_diff_t1",
               "weld_apply": "weld_apply", "hpatchz": "hdiffz_apply", "zstd": "zstd_diff_t1",
               "unzstd": "zstd_apply", "bsdiff": "bsdiff_diff_t1", "bspatch": "bsdiff_apply"}
    for alias, key in aliases.items():
        if key in result["summaries"]:
            result[alias + "_s"] = result["summaries"][key]["best_s"]
            result[alias + "_peak"] = result["summaries"][key]["peak_bytes"]
    for name, patch in patches.items():
        result[name] = "refused" if name in refused else patch.stat().st_size
    result["refused"] = refused
    if "weld" in patches and "weld" not in refused:
        info = run([tools["weld"], "info", patches["weld"]], gate)["stdout"]
        result["weld_memory"] = int(next(line.split()[-1] for line in info.splitlines() if line.startswith("apply memory")))
        result["large_patch"] = result["weld"] >= 512 * 1024
    result["status"] = "complete"
    save(work / "samples.json", result)
    return result
