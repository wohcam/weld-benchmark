"""Build pinned benchmark-only competitors; does not modify weld's dependencies or install system tools."""

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

from bench import sha256
from measurement import QuietMachine, capture, run, save

ROOT = Path(__file__).resolve().parent.parent

HDIFF_LZMA2_CMAKE = """cmake_minimum_required(VERSION 3.20)
project(hdiffpatch_lzma2 LANGUAGES C CXX)
find_package(Threads REQUIRED)
set(CMAKE_CXX_STANDARD 11)
set(definitions
\t_IS_NEED_ALL_CompressPlugin=0
\t_IS_NEED_DEFAULT_CompressPlugin=0
\t_IS_NEED_ALL_ChecksumPlugin=0
\t_IS_NEED_DEFAULT_ChecksumPlugin=0
\t_IS_NEED_DIR_DIFF_PATCH=0
\t_IS_NEED_BSDIFF=0
\t_IS_NEED_VCDIFF=0
\t_CompressPlugin_lzma
\t_CompressPlugin_lzma2
\t_IS_USED_MULTITHREAD=1
\t_CRT_SECURE_NO_WARNINGS)
set(LZMA_C "${LZMA_SRC}/C")
set(lzma_patch_sources
\t"${LZMA_C}/LzmaDec.c"
\t"${LZMA_C}/Lzma2Dec.c"
\t"${LZMA_C}/7zStream.c"
\t"${LZMA_C}/CpuArch.c"
\t"${LZMA_C}/Alloc.c"
\t"${LZMA_C}/MtDec.c"
\t"${LZMA_C}/Threads.c"
\t"${LZMA_C}/Lzma2DecMt.c")
set(lzma_diff_sources
\t"${LZMA_C}/LzFind.c"
\t"${LZMA_C}/LzFindOpt.c"
\t"${LZMA_C}/LzmaEnc.c"
\t"${LZMA_C}/Lzma2Enc.c"
\t"${LZMA_C}/LzFindMt.c"
\t"${LZMA_C}/MtCoder.c")
set(hpatch_mt "${HDIFF_SRC}/libHDiffPatch/HPatch/hpatch_mt")
set(patch_sources
\t"${HDIFF_SRC}/libHDiffPatch/HPatch/patch.c"
\t"${HDIFF_SRC}/libHDiffPatch/HDiff/private_diff/limit_mem_diff/adler_roll.c"
\t"${HDIFF_SRC}/file_for_patch.c"
\t"${hpatch_mt}/_hcache_old_mt.c"
\t"${hpatch_mt}/_hcache_window_old_mt.c"
\t"${hpatch_mt}/_hinput_mt.c"
\t"${hpatch_mt}/_houtput_mt.c"
\t"${hpatch_mt}/_hpatch_mt.c"
\t"${hpatch_mt}/hpatch_mt.c"
\t"${HDIFF_SRC}/libParallel/parallel_import_c.c"
\t${lzma_patch_sources})
add_executable(hpatchz-lzma2 "${HDIFF_SRC}/hpatchz.c" ${patch_sources})
target_include_directories(hpatchz-lzma2 PRIVATE "${HDIFF_SRC}" "${LZMA_C}")
target_compile_definitions(hpatchz-lzma2 PRIVATE ${definitions})
target_link_libraries(hpatchz-lzma2 PRIVATE Threads::Threads)

set(diff_dir "${HDIFF_SRC}/libHDiffPatch/HDiff")
set(diff_sources
\t"${HDIFF_SRC}/compress_parallel.cpp"
\t"${HDIFF_SRC}/libParallel/parallel_channel.cpp"
\t"${HDIFF_SRC}/libHDiffPatch/HPatchLite/hpatch_lite.c"
\t"${diff_dir}/diff.cpp"
\t"${diff_dir}/private_diff/match_block.cpp"
\t"${diff_dir}/private_diff/bytes_rle.cpp"
\t"${diff_dir}/private_diff/suffix_string.cpp"
\t"${diff_dir}/private_diff/compress_detect.cpp"
\t"${diff_dir}/private_diff/limit_mem_diff/digest_matcher.cpp"
\t"${diff_dir}/private_diff/limit_mem_diff/stream_serialize.cpp"
\t"${diff_dir}/private_diff/libdivsufsort/divsufsort.cpp"
\t"${diff_dir}/private_diff/libdivsufsort/divsufsort64.cpp"
\t"${diff_dir}/private_diff/window_diff/window_matcher.cpp"
\t"${diff_dir}/private_diff/window_diff/covers_range.cpp"
\t${lzma_diff_sources})
add_executable(hdiffz-lzma2 "${HDIFF_SRC}/hdiffz.cpp" "${HDIFF_SRC}/hdiffz_import_patch.c" ${diff_sources} ${patch_sources})
target_include_directories(hdiffz-lzma2 PRIVATE "${HDIFF_SRC}" "${LZMA_C}")
target_compile_definitions(hdiffz-lzma2 PRIVATE ${definitions})
target_link_libraries(hdiffz-lzma2 PRIVATE Threads::Threads)
"""


def checkout(destination, spec, gate):
    if not destination.exists():
        run(["git", "clone", "--quiet", spec["repository"], destination], gate)
    actual = capture(["git", "rev-parse", "HEAD"], destination)["output"]
    if capture(["git", "status", "--porcelain"], destination)["output"]:
        raise RuntimeError(f"refusing a modified dependency checkout: {destination}")
    if actual != spec["revision"]:
        run(["git", "fetch", "origin", spec["revision"]], gate, cwd=destination)
        run(["git", "checkout", "--detach", spec["revision"]], gate, cwd=destination)
    if (destination / ".gitmodules").exists():
        run(["git", "submodule", "update", "--init", "--recursive", "--depth", "1"], gate, cwd=destination, timeout=180)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--tools", nargs="+",
                        choices=("bidiff", "xdelta3", "courgette", "qbdiff", "hdiffz-lzma2"),
                        default=["bidiff", "xdelta3"])
    parser.add_argument("--lock-file", type=Path, default=os.environ.get("WELD_BENCH_LOCK"))
    parser.add_argument("--quiet-seconds", type=float, default=90)
    args = parser.parse_args()
    gate = QuietMachine(args.lock_file, args.quiet_seconds)
    gate.wait()
    destination = args.destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    specifications = json.loads((ROOT / "data" / "competitors.json").read_text())
    manifest_path = destination / "builds.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"tools": {}, "builds": [], "toolchains": {}}
    manifest.update(status="running", requested={name: specifications.get(name, {}) for name in args.tools})
    manifest.pop("error", None)
    suffix = ".exe" if os.name == "nt" else ""

    def build(command, cwd=None):
        sample = run(command, gate, cwd=cwd)
        manifest["builds"].append(sample)
        save(destination / "builds.json", manifest)

    try:
        for name in args.tools:
            if name == "hdiffz-lzma2":
                hdiff_src = checkout(destination / "hdiffpatch", specifications["hdiffpatch"], gate)
                lzma_src = checkout(destination / "lzma", specifications["lzma"], gate)
                wrapper = destination / "hdiffz-lzma2-src"
                wrapper.mkdir(parents=True, exist_ok=True)
                (wrapper / "CMakeLists.txt").write_text(HDIFF_LZMA2_CMAKE, encoding="utf-8")
                binary = destination / "hdiffz-lzma2-build"
                manifest["toolchains"]["cmake"] = capture(["cmake", "--version"])
                build(["cmake", "-S", wrapper, "-B", binary, "-G", "Ninja", "-DCMAKE_BUILD_TYPE=Release",
                       f"-DHDIFF_SRC={hdiff_src.as_posix()}", f"-DLZMA_SRC={lzma_src.as_posix()}"])
                build(["cmake", "--build", binary])
                hdiff_exe = binary / ("hdiffz-lzma2" + suffix)
                hpatch_exe = binary / ("hpatchz-lzma2" + suffix)
                manifest["tools"]["hdiffz-lzma2"] = {
                    "hdiffpatch": specifications["hdiffpatch"],
                    "lzma": specifications["lzma"],
                    "path": str(hdiff_exe),
                    "sha256": sha256(hdiff_exe),
                }
                manifest["tools"]["hpatchz-lzma2"] = {
                    "hdiffpatch": specifications["hdiffpatch"],
                    "lzma": specifications["lzma"],
                    "path": str(hpatch_exe),
                    "sha256": sha256(hpatch_exe),
                }
                save(destination / "builds.json", manifest)
                continue

            spec = specifications[name]
            source = checkout(destination / name, spec, gate)
            if name == "bidiff":
                if not shutil.which("cargo"):
                    raise RuntimeError("cargo is required to build bidiff; install the Rust toolchain first")
                manifest["toolchains"]["cargo"] = capture(["cargo", "--version"])
                manifest["toolchains"]["rustc"] = capture(["rustc", "--version", "--verbose"])
                # Upstream has no committed lockfile. Retain the first resolution and use --locked thereafter.
                committed_lock = ROOT / "bidiff" / "bidiff-cli.Cargo.lock"
                if committed_lock.exists():
                    shutil.copyfile(committed_lock, source / "Cargo.lock")
                elif not (source / "Cargo.lock").exists():
                    build(["cargo", "generate-lockfile", "--manifest-path", source / "Cargo.toml"])
                shutil.copyfile(source / "Cargo.lock", destination / "bidiff-Cargo.lock")
                build(["cargo", "build", "--locked", "--release", "--manifest-path", source / "Cargo.toml", "-p", "bidiff-cli"])
                executable = source / "target" / "release" / ("bidiff" + suffix)
                driver_manifest = ROOT / "bidiff" / "Cargo.toml"
                driver_target = destination / "bidiff-driver"
                build(["cargo", "build", "--locked", "--release", "--manifest-path", driver_manifest,
                       "--target-dir", driver_target])
                driver = driver_target / "release" / ("weld-bidiff-bench" + suffix)
                manifest["tools"]["bidiff_bench"] = {"path": str(driver), "sha256": sha256(driver),
                                                       "revision": spec["revision"],
                                                       "cargo_lock_sha256": sha256(driver_manifest.with_name("Cargo.lock"))}
            elif name == "xdelta3":
                manifest["toolchains"]["cmake"] = capture(["cmake", "--version"])
                binary = destination / "xdelta3-build"
                build(["cmake", "-S", source / "xdelta3", "-B", binary, "-G", "Ninja", "-DCMAKE_BUILD_TYPE=Release",
                       "-DXD3_BUILD_TESTS=OFF", "-DXD3_BUILD_LIB=OFF", "-DXD3_LZMA_FETCH=ON",
                       "-DXD3_LZMA_TAG=" + spec["xz_revision"], "-DXD3_BLAKE3_TAG=" + spec["blake3_revision"]])
                build(["cmake", "--build", binary, "--target", "xdelta3"])
                executable = binary / ("xdelta3" + suffix)
            elif name == "qbdiff":
                if os.name == "nt":
                    raise RuntimeError("qbdiff uses POSIX autotools; build on Linux")
                build(["bash", "-lc", "autoreconf -fi || ./bootstrap.sh"], cwd=source)
                build_dir = destination / "qbdiff-build"
                build_dir.mkdir(parents=True, exist_ok=True)
                prefix = destination / "qbdiff-install"
                build([str(source / "configure"), f"--prefix={prefix}", "CFLAGS=-O3 -fopenmp"], cwd=build_dir)
                build(["make", f"-j{os.cpu_count() or 4}", "install"], cwd=build_dir)
                executable = prefix / "bin" / "qbdiff"
                qbpatch = prefix / "bin" / "qbpatch"
                manifest["tools"]["qbpatch"] = {**spec, "path": str(qbpatch), "sha256": sha256(qbpatch)}
            else:
                if os.name == "nt":
                    raise RuntimeError("this standalone Courgette build uses Linux libevent/dl sources; Windows is unavailable")
                meson = Path(sys.executable).parent / "meson"
                if not meson.exists():
                    meson = shutil.which("meson")
                if not meson:
                    raise RuntimeError("meson is required for the standalone Courgette build")
                binary = destination / "courgette-build"
                build([meson, "setup", binary, source, "--buildtype=release", "-Dcpp_std=c++17"])
                build(["ninja", "-C", binary, "-j4"])
                executable = binary / "courgette"
            manifest["tools"][name] = {**spec, "path": str(executable), "sha256": sha256(executable)}
            if name == "bidiff":
                manifest["tools"][name]["cargo_lock_sha256"] = sha256(destination / "bidiff-Cargo.lock")
            save(destination / "builds.json", manifest)
        manifest["status"] = "complete"
    except BaseException as error:
        manifest["status"] = "failed"
        manifest["error"] = str(error)
        raise
    finally:
        save(destination / "builds.json", manifest)
    print(json.dumps(manifest["tools"], indent=2))


if __name__ == "__main__":
    main()
