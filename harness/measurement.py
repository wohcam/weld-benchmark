"""Process measurements and paired statistics; no benchmark-only dependencies in weld."""

import ctypes
import datetime
import json
import math
import os
import platform
import random
import signal
import statistics
import subprocess
import tempfile
import threading
import time
from pathlib import Path


class Interrupted(RuntimeError):
    """The lock file appeared during this run; discard every measurement from it."""


class QuietMachine:
    def __init__(self, lock=None, quiet_seconds=90):
        self.lock = Path(lock) if lock else None
        self.quiet_seconds = quiet_seconds
        self.clear_since = None

    def check(self):
        if self.lock and self.lock.exists():
            self.clear_since = None
            raise Interrupted("lock file appeared; discard this run's measurements")

    def wait(self):
        if not self.lock:
            return
        while True:
            now = time.monotonic()
            if self.lock.exists():
                self.clear_since = None
            elif self.clear_since is None:
                self.clear_since = now
            elif now - self.clear_since >= self.quiet_seconds:
                return
            time.sleep(0.1 if self.quiet_seconds < 1 else 1)


def stop(process, reap=True):
    # Stop only the process tree this invocation created, including compiler/tool subprocesses.
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], capture_output=True)
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    if reap:
        process.wait()


def windows_usage(process):
    from ctypes import wintypes

    class Counters(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [
            (field, ctypes.c_size_t) for field in (
                "PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage", "QuotaPagedPoolUsage",
                "QuotaPeakNonPagedPoolUsage", "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage")]

    class IoCounters(ctypes.Structure):
        _fields_ = [(field, ctypes.c_ulonglong) for field in (
            "ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
            "ReadTransferCount", "WriteTransferCount", "OtherTransferCount")]

    counters = Counters()
    counters.cb = ctypes.sizeof(counters)
    handle = wintypes.HANDLE(int(process._handle))
    if not ctypes.WinDLL("psapi").GetProcessMemoryInfo(handle, ctypes.byref(counters), counters.cb):
        raise ctypes.WinError()
    times = [ctypes.c_ulonglong() for _ in range(4)]
    if not ctypes.WinDLL("kernel32").GetProcessTimes(handle, *(ctypes.byref(value) for value in times)):
        raise ctypes.WinError()
    io_counters = IoCounters()
    io_info = {}
    if ctypes.WinDLL("kernel32").GetProcessIoCounters(handle, ctypes.byref(io_counters)):
        io_info = {"read_ops": io_counters.ReadOperationCount, "write_ops": io_counters.WriteOperationCount,
                   "read_bytes": io_counters.ReadTransferCount, "write_bytes": io_counters.WriteTransferCount}
    sys_s = times[2].value / 10_000_000
    user_s = times[3].value / 10_000_000
    return counters.PeakWorkingSetSize, user_s + sys_s, user_s, sys_s, counters.PageFaultCount, io_info


def run(command, gate=None, timeout=None, cwd=None, env=None):
    """Wall time includes process start/exit. CPU and peak RSS belong to this child, not the Python parent."""
    command = list(map(str, command))
    runner = os.environ.get("WELD_BENCH_RUNNER") if os.name != "nt" else None
    faults, switches, io_info = {}, {}, {}
    user_s, sys_s = None, None
    if gate:
        gate.check()
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with tempfile.TemporaryFile() as output, tempfile.TemporaryFile() as error:
        start = time.perf_counter()
        process = subprocess.Popen([runner, *command] if runner else command, stdout=output, stderr=error, cwd=cwd,
                                   env={**os.environ, **env} if env else None, start_new_session=os.name != "nt")
        finished = threading.Event()
        interruptions = []

        def watch():
            while not finished.wait(0.02):
                try:
                    if gate:
                        gate.check()
                    if timeout and time.perf_counter() - start > timeout:
                        raise TimeoutError(f"timed out: {command}")
                except (Interrupted, TimeoutError) as problem:
                    interruptions.append(problem)
                    stop(process, reap=False)
                    return

        watcher = threading.Thread(target=watch, daemon=True)
        watcher.start()
        try:
            if os.name == "nt":
                process.wait()
                seconds = time.perf_counter() - start
                peak, cpu, user_s, sys_s, faults["total"], io_info = windows_usage(process)
            else:
                _, status, usage = os.wait4(process.pid, 0)
                seconds = time.perf_counter() - start
                process.returncode = os.waitstatus_to_exitcode(status)
                peak = usage.ru_maxrss * 1024
                user_s, sys_s = usage.ru_utime, usage.ru_stime
                cpu = user_s + sys_s
                faults = {"minor": usage.ru_minflt, "major": usage.ru_majflt}
                switches = {"voluntary": usage.ru_nvcsw, "involuntary": usage.ru_nivcsw}
                io_info = {"inblock": usage.ru_inblock, "oublock": usage.ru_oublock}
        except BaseException:
            stop(process)
            raise
        finally:
            finished.set()
            watcher.join()
        if interruptions:
            raise interruptions[0]
        if gate:
            gate.check()
        output.seek(0)
        error.seek(0)
        stdout = output.read().decode(errors="replace")
        stderr = error.read().decode(errors="replace")
    parent_seconds = seconds
    if runner and process.returncode == 0:
        before, separator, resource_line = stderr.rpartition("\nWELD_BENCH_USAGE=")
        if not separator:
            raise RuntimeError("native child timer did not report resource usage")
        usage = json.loads(resource_line)
        seconds, cpu, peak = usage["elapsed_s"], usage["cpu_s"], usage["peak_bytes"]
        user_s, sys_s = usage.get("user_s"), usage.get("sys_s")
        faults = {"minor": usage.get("minor_faults"), "major": usage.get("major_faults")}
        switches = {"voluntary": usage.get("voluntary_switches"), "involuntary": usage.get("involuntary_switches")}
        io_info = {"inblock": usage.get("inblock"), "oublock": usage.get("oublock")}
        stderr = before
    if process.returncode:
        raise RuntimeError(f"{command} failed with {process.returncode}: {stderr}\n{stdout}")
    return {"command": command, "cwd": str(cwd) if cwd else str(Path.cwd()), "environment_overrides": env or {},
            "started_utc": started, "elapsed_s": seconds, "cpu_s": cpu, "user_s": user_s, "sys_s": sys_s,
            "launcher_elapsed_s": parent_seconds, "resource_runner": runner,
            "faults": faults, "context_switches": switches, "io": io_info,
            "peak_bytes": peak, "measurement": "command-line", "stdout": stdout, "stderr": stderr}


def quantile(values, fraction):
    values = sorted(values)
    position = (len(values) - 1) * fraction
    lo = int(position)
    hi = min(lo + 1, len(values) - 1)
    return values[lo] + (values[hi] - values[lo]) * (position - lo)


def paired(a, b):
    """Median of within-round elapsed ratios, MAD, and a deterministic percentile bootstrap 95% CI."""
    if len(a) != len(b) or not a or any(not math.isfinite(x) or x <= 0 for x in a + b):
        raise ValueError("paired measurements require equal, nonempty lists of positive times")
    ratios = [x / y for x, y in zip(a, b)]
    median = statistics.median(ratios)
    rng = random.Random(0)
    bootstrap = [statistics.median(rng.choices(ratios, k=len(ratios))) for _ in range(2000)]
    return {"n": len(ratios), "ratios": ratios, "median": median,
            "mad": statistics.median(abs(value - median) for value in ratios),
            "p10": quantile(ratios, 0.1), "p90": quantile(ratios, 0.9),
            "ci95": [quantile(bootstrap, 0.025), quantile(bootstrap, 0.975)] if len(ratios) > 1 else None,
            "ci_method": "paired percentile bootstrap of median, 2000 resamples, seed 0"}


def warm(paths):
    for path in paths:
        with open(path, "rb") as file:
            while file.read(1 << 20):
                pass


def residency(path):
    """Linux page-cache residency via mincore; mapping is never touched."""
    size = path.stat().st_size
    if not size:
        return {"resident_pages": 0, "pages": 0}
    libc = ctypes.CDLL(None, use_errno=True)
    libc.mmap.restype = ctypes.c_void_p
    libc.mmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_longlong]
    libc.mincore.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p]
    libc.munmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    pages = (size + os.sysconf("SC_PAGESIZE") - 1) // os.sysconf("SC_PAGESIZE")
    states = (ctypes.c_ubyte * pages)()
    with open(path, "rb") as file:
        address = libc.mmap(None, size, 1, 2, file.fileno(), 0)  # PROT_READ, MAP_PRIVATE
        if address == ctypes.c_void_p(-1).value:
            raise OSError(ctypes.get_errno(), "mmap for mincore")
        try:
            if libc.mincore(address, size, states):
                raise OSError(ctypes.get_errno(), "mincore")
            return {"resident_pages": sum(state & 1 for state in states), "pages": pages}
        finally:
            libc.munmap(address, size)


def prepare_cache(policy, old, other):
    warm([old, *other])
    if policy == "warm":
        return {"policy": "warm", "method": "sequentially read inputs before every operation"}
    if platform.system() != "Linux":
        raise ValueError("old-file eviction is only implemented on Linux; Windows cold results are unavailable")
    with open(old, "rb") as file:
        os.fsync(file.fileno())
        os.posix_fadvise(file.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
    after = residency(old)
    if after["resident_pages"]:
        raise RuntimeError(f"old-file eviction not demonstrated: {after}")
    return {"policy": "old-file-evicted", "method": "POSIX_FADV_DONTNEED; mincore verified; other inputs warm",
            "residency_after": after, "scope": "old file only; OS/device/storage caches are not evicted"}


def capture(command, cwd=None):
    result = subprocess.run(list(map(str, command)), cwd=cwd, capture_output=True, text=True, errors="replace", timeout=30)
    return {"command": list(map(str, command)), "exit": result.returncode,
            "output": (result.stdout + result.stderr).strip()[:4000]}


def metadata(build, tools, arguments, digest):
    root = Path(__file__).resolve().parents[1]
    cache = build / "CMakeCache.txt"
    variables = {}
    if cache.exists():
        for line in cache.read_text().splitlines():
            if line.startswith(("CMAKE_CXX_COMPILER:", "CMAKE_BUILD_TYPE:", "CMAKE_CXX_FLAGS", "WELD_",
                                "FETCHCONTENT_BASE_DIR:", "FETCHCONTENT_SOURCE_DIR_WELD:")) and "=" in line:
                key, value = line.split("=", 1)
                variables[key] = value
    weld_source = Path(variables.get("FETCHCONTENT_SOURCE_DIR_WELD:PATH")
                       or Path(variables.get("FETCHCONTENT_BASE_DIR:PATH", build / "_deps")) / "weld-src")
    versions = {}
    for name, path in tools.items():
        if not path:
            continue
        flag = "--version" if name.startswith(("weld", "zstd", "xdelta3", "xz", "qbdiff", "qbpatch")) else "-v"
        versions[name] = {"path": str(path), "sha256": digest(path)}
        if name not in ("apply_bench", "bidiff_bench", "process_bench", "diff_bench", "zucchini", "courgette"):
            versions[name]["version"] = capture([path, flag])
    compiler = next((value for key, value in variables.items() if key.startswith("CMAKE_CXX_COMPILER:")), None)
    return {"schema": 3, "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "benchmark_revision": capture(["git", "rev-parse", "HEAD"], root)["output"],
            "benchmark_working_tree": capture(["git", "status", "--porcelain"], root)["output"],
            "weld_source": str(weld_source),
            "weld_revision": capture(["git", "rev-parse", "HEAD"], weld_source)["output"] if weld_source.is_dir() else None,
            "platform": platform.platform(), "python": sys_version(), "machine": platform.machine(),
            "cpu": platform.processor(), "logical_cpus": os.cpu_count(),
            "affinity": sorted(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "arguments": arguments, "tools": versions, "cmake_cache": variables,
            "compiler": capture([compiler, "--version"] if os.name != "nt" else [compiler]) if compiler else None,
            "ci_caution": "Per-window CIs describe timing dispersion, not cross-window or cross-machine uncertainty"}


def sys_version():
    import sys
    return sys.version


def save(path, value):
    """Atomic snapshot, so interrupted runs keep valid raw evidence from earlier completed pairs."""
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Run a command while the lock file stays absent")
    parser.add_argument("--lock-file", type=Path)
    parser.add_argument("--quiet-seconds", type=float, default=90)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    gate = QuietMachine(args.lock_file, args.quiet_seconds)
    gate.wait()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("a command is required after --")
    result = run(command, gate)
    print(result["stdout"], end="")
    print(result["stderr"], end="", file=__import__("sys").stderr)
