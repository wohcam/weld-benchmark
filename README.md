# weld-benchmark

Reproducible measurements of [weld](https://github.com/wohcam/weld), a binary diff and patch library, against
other diff tools: patch size, diff and apply time, CPU time and peak memory, on pinned public file pairs or on your
own. weld itself carries no benchmark code. This repository fetches weld at a pinned commit, builds it as a user
would, drives it through its command-line tool and its public API, and keeps every competitor and its licence out
of weld.

- `src/`: in-process drivers. `weld_apply_bench` times `weld::apply_file` and `weld::apply` against hpatch,
  `weld_diff_bench` times `weld::diff_file` and `weld::diff` against HDiffPatch's generator, `weld_batch_bench`
  times both over a folder of files, and `weld_process_bench` (Linux) measures a child process.
- `src/internal/`: `weld_sa_bench` times weld's suffix array against libsais, and `weld_hash_bench` times the BLAKE3
  tree weld hashes files with against other layouts and XXH3. They build against weld's internal sources, so they
  follow weld's internals and may need updating when those change. Turn them off with
  `-DWELD_BENCHMARK_INTERNAL=OFF`.
- `harness/`: the Python harness, `bench.py`, with `tables.py`, which writes a run's comparison tables, and its tests
  in `harness/tests/`.
- `data/`: the public pairs (`pairs.json`, `pairs-nonx64.json`, `pairs-field.json`, `pairs-large.json`) and the
  pinned competitor sources (`competitors.json`).
- `bidiff/`: a Rust driver that times bidiff in process.

## Results

`results/` holds the runs that weld's documentation quotes, each with its report, every sample, the commits and the
machine: `results/weld-1.0.0` is the comparison in weld 1.0.0's README.

## Building

CMake 4.5, Ninja, vcpkg (`VCPKG_ROOT`) and a C++23 compiler: MSVC or clang-cl on Windows, GCC or Clang on Linux.
Python 3.12 or newer runs the harness and its tests.

```powershell
cmake --preset msvc-release
cmake --build --preset msvc-release
ctest --preset msvc-release
```

The presets are `msvc-debug`, `msvc-release`, `clangcl-debug` and `clangcl-release` on Windows (the clang-cl ones
run clang-tidy, warnings as errors), and `gcc-debug`, `gcc-release`, `clang-debug` and `clang-release` on Linux.
Every executable lands in `build/<preset>/bin`, weld's `weld` tool among them.

The configure step clones weld from `WELD_GIT_REPOSITORY` (default `https://github.com/wohcam/weld.git`) at
`WELD_GIT_TAG`, a pinned commit, and builds its tool and library without tests. A local clone works as the repository
too: `-DWELD_GIT_REPOSITORY=C:/src/weld` clones it, so later changes to that working tree do not reach the build.
vcpkg installs weld's dependencies at the builtin baseline weld uses, since patch bytes depend on the zstd version,
plus HDiffPatch (`ports/hdiffpatch`), libsais (`ports/libsais`) and zstd's command-line tool.

`ctest` runs the harness's tests, which also check the drivers and a short end-to-end run of `bench.py`. On
Windows, run it and `bench.py` from a Visual Studio developer shell: a run's metadata records the compiler's banner.

## Running

Python 3.12 or newer, and `bsdiff4==1.4.4` for bsdiff, which the default `--competitors weld hdiffz zstd bsdiff`
include. To keep it apart from your other packages, install it with `pip install --target <folder>` and set `PYTHONPATH`
to the folder. Do not use a virtual environment on Windows: its `python.exe` starts the real interpreter as a child, whose
memory and CPU time the harness then does not see.

```powershell
py harness/bench.py --build build/msvc-release --protocol screen
```

`--build` names a release build of this repository: its `bin` holds the weld tool and the drivers, and its
`vcpkg_installed` holds hdiffz, hpatchz and zstd. `--weld PATH` measures another weld executable instead of the
build's. Downloads are cached in `<build>/bench/downloads`, or the folder `--downloads` names, and checked against
`data/pairs.json`. The inputs are
written to `<build>/bench`, `<build>/bench/<name>` for `--pairs <name>.json`, or the folder `--data` names. Each run
writes a new `runs/<timestamp>` folder there, or the new folder `--output` names.

On a machine that other work shares, `--lock-file <file>` (or `WELD_BENCH_LOCK`) names a file that the other work
creates while it runs and removes when it is done. The harness starts once the file has been absent for 90 continuous
seconds (`--quiet-seconds`). If the file appears during the run, the harness stops the running tool's process tree,
the run's metadata becomes `interrupted-discard`, and no measurement from that run should be used. The harness never
creates or removes the file.

A tool that fails on a pair stops the run, except the ones that refuse some inputs by design (MSDelta, Zucchini,
Courgette, qbdiff, bsdiff). With `--tolerate-failures` the run records any tool's failure on a pair as refused, with
its error, and goes on without that tool for the pair; `--timeout <seconds>` stops a tool's run after that long and
counts it as a failure. bsdiff is not run on an old file above 1 GiB, since it holds about 17 times the old file.
`--process-only` leaves out the in-process drivers, for runs that measure the command-line tools alone.

### Profiles

Each tool also runs at its fast and max profile, so that each can be compared at its own setting of that kind:

| tier | weld | HDiffPatch | bidiff | zstd `--patch-from` | xdelta3 |
|---|---|---|---|---|---|
| fast | `weld-fast`: `diff --fast` | `hdiffz-fast`: `-s-64 -SD -c-zstd-3-23` | `bidiff`: defaults | `zstd-fast`: `-3 --long=31` | `xdelta3-fast`: `-1` |
| standard | `weld`: defaults | `hdiffz`: `-m-6 -SD -c-zstd-19-23` | `bidiff`: defaults | `zstd`: `-19 --long=31` | `xdelta3`: `-9` |
| max | `weld-max`: `diff --max` | `hdiffz-max`: `-m-6 -SD -c-lzma2-9-16m` | `bidiff-max`: `--max` | `zstd-max`: `--ultra -22 --long=31` | `xdelta3-max`: `-9 -B <old size>` |

bsdiff has one setting. bidiff's default is already its fast hash matcher at zstd level 3. `hdiffz-max` uses the
LZMA2 build of HDiffPatch, from `prepare_competitors.py --tools hdiffz-lzma2`, with the 16 MiB dictionary of
HDiffPatch's own benchmarks; xdelta3 applies `xdelta3-max` patches with the same source window. `weld-mem` applies
weld's standard patch with `apply --memory` set to the memory the patch states, which makes weld read the patch front
to back instead of rebuilding chunks side by side on every core.

`py harness/tables.py <run>/results.json [...]` writes a table per tier: each tool's total patch bytes, the pairs it
made the smallest patch on, its summed best diff and apply times (apply at its fastest thread count) and its peak
memory, over the pairs every tool of the tier finished, with the per-pair sizes and times.

### Comparing two weld commits

Build the other weld commit in a second build folder, then pair its tool with this build's:

```powershell
cmake --preset msvc-release -B build/weld-<sha> -DWELD_GIT_TAG=<sha>
cmake --build build/weld-<sha> --target weld_tool
py harness/bench.py --build build/msvc-release --baseline-weld build/weld-<sha>/bin/weld.exe --baseline-revision <sha>
```

The baseline is paired with the current weld at every diff thread count and for apply. Both executables' hashes are
kept, `--baseline-revision` is recorded with the arguments, and the metadata records the weld commit the main build
fetched (`weld_revision`) apart from this repository's own (`benchmark_revision`). The in-process drivers use weld's
public API at `WELD_GIT_TAG`; a commit that changes that API may need them updated.

### Rounds, statistics and evidence

`--protocol screen` runs three rotating diff and apply rounds in one window. `--protocol confirm` runs seven diff
rounds and 21 apply rounds in each of two windows, with an idle gap of 60 seconds. Override with `--diff-runs`,
`--apply-runs`, `--windows` and `--window-gap`; `--runs` overrides both round counts. `--yardstick-runs` sets the
rounds of zstd, bsdiff, xdelta3 and MSDelta separately (three for screening, seven for confirmation). Adding
`weld-general` to `--competitors` also runs weld with `diff --no-exe`, the general method alone, and pairs weld with
it for diff and apply; on executables this measures the executable-aware mode's cost.

weld and HDiffPatch default to 32 and one requested diff threads. For scaling, pass `--threads 1 2 4 8 16 32`. All
supported hpatch configurations, `--hpatch-threads 1 2 3 4 5`, run by default. Requested thread counts are stored
per sample; no tool reports how many workers it started.

Every generated patch is applied and checked against the expected new file outside timing, on every round and
thread count. Every timed apply output is checked and removed outside timing. weld's patch must stay byte for byte
the same across rounds, windows and thread counts. All tools get fresh output paths.

A run's folder contains:

- `metadata.json`: this repository's revision and dirty status, the fetched weld's source folder and revision, the
  compiler and CMake configuration, executable hashes and versions, arguments, platform, affinity, the input list's
  hash, timestamps, cache policy and completion status.
- `results.json`: the results array with raw samples, descriptive summaries and separate-window paired ratios, MAD,
  p10/p90 and deterministic bootstrap 95% confidence intervals. Single samples have no CI.
- `patches/<pair>/samples.json`: atomic snapshots after each verified operation, with wall time, child CPU time,
  child peak RSS or working set, command, requested threads, cache preparation and patch bytes. Patches stay beside
  the samples for further checks. A partial snapshot is not a completed run.
- `report.md`: per-file sizes, memory and timings, paired comparisons and whole-update totals. Update ratios sum
  corresponding rounds across every file before forming ratios. Partial update selections are labelled.

A `results.json` beside the inputs also receives the results after a successful run. Its `*_s` values mean best of
runs; their ratios are estimates and are labelled separately. Use paired ratios for decisions. Per-window confidence
intervals describe that window's dispersion; confirmation also requires agreement in the second window. Small files
(new size at most 1 MiB) are identified individually.

Windows uses the tool's process handle for CPU time and peak working set. On Linux, `weld_process_bench` measures
elapsed time from spawning the tool through waiting for it, and the CPU time and peak RSS of that child, so Python's
resident-set high-water mark is not inherited. The launcher's own start is outside its timer; the tool's process
start is included. The outer launcher's elapsed time is kept too. No estimated start-up cost is subtracted.

### Cache and checksum semantics

Warm measurements read the operation's inputs sequentially just before timing. Linux `--cache old-file-evicted` then
uses `POSIX_FADV_DONTNEED` on the old file and checks its residency with `mincore`; the run fails if pages remain
resident. Only the old file is evicted; other inputs and device, host or storage caches are not cold. Windows rejects
this mode because cache eviction there has not been demonstrated.

Under WSL2, both input and output folders must be on ext4. Select `--data <ext4 folder>` and, if overriding it, an
ext4 `--output`. The executable paths and mount descriptions are kept in the metadata. `--tool NAME=PATH` can point
tools at copies on ext4.

`weld_apply_bench` reports file to file and memory to memory separately, rotates and reverses the order of
implementations, uses private output folders, and checks every result outside timing. Its `*_ms` pairs are
`[best, median]`; `samples_ms` holds each sample. All its results are warm, even when the command-line run evicts
old files. Its process-level CPU time and peak memory include loading inputs and untimed checks.

Raw hpatch timings do not include weld's two BLAKE3 checks. The driver also times hpatch with both checks, computed
as weld computes them (keyed BLAKE3 over a tree of 1 MiB leaves, on one thread), against the output it produced.
File mode includes reading the old and output files for hashing; memory mode hashes the buffer. These checked
operations have their own samples and paired ratios. The sum of separate hpatch and hash timings remains labelled as
an estimate. Command-line comparisons keep each tool's own checksum behaviour; do not substitute an in-process
checked timing for a command-line measurement.

`weld_diff_bench` times file and memory generation directly, with weld's API and HDiffPatch's block matcher at its
default command-line settings. It rotates the order, creates fresh outputs and checks every patch outside timing.
Each library's normal self-check stays timed. Per-round patch sizes and patch hashes are kept. CPU time and peak
memory cover the driver process, including setup and untimed checks. These samples are always warm. Non-default
HDiffPatch window and format configurations remain command-line measurements.

## Competitors

| tool | licence | how it is obtained |
|---|---|---|
| HDiffPatch (`hdiffz`, `hpatchz`, and its libraries in the drivers) | MIT | vcpkg overlay port `ports/hdiffpatch`, pinned commit, zstd only |
| HDiffPatch with LZMA2 (`hdiffz-lzma2`) | MIT; LZMA SDK public domain | `prepare_competitors.py --tools hdiffz-lzma2`, sources at pinned commits |
| zstd `--patch-from` | BSD-3-Clause or GPL-2.0-only | vcpkg `zstd[tools]` at weld's builtin baseline (1.6.0) |
| bsdiff4 | BSD-2-Clause; its C core derives from cx_bsdiff, under the BSD Protection License | `pip install bsdiff4==1.4.4` |
| xdelta3 | Apache-2.0 | `prepare_competitors.py`, pinned commit |
| bidiff | MIT or Apache-2.0 | `prepare_competitors.py`, pinned commit, locked by `bidiff/bidiff-cli.Cargo.lock` |
| qbdiff | LGPL-3.0 | `prepare_competitors.py --tools qbdiff`, Linux only |
| Courgette (standalone) | BSD-3-Clause | `prepare_competitors.py --tools courgette`, Linux only |
| Zucchini | BSD-3-Clause | a standalone `zucchini` executable on `PATH` |
| MSDelta (`msdelta.dll`) | part of Windows | called through ctypes by `harness/msdelta.py` |
| libsais (`weld_sa_bench`) | Apache-2.0 WITH LLVM-exception | vcpkg overlay port `ports/libsais` |

No competitor's sources are vendored here: `data/competitors.json`, the vcpkg baseline and overlay ports, and the
Cargo lockfiles pin them, and they are fetched when built. With a C++ compiler, CMake, Ninja and Rust available:

```powershell
py harness/prepare_competitors.py --destination build/bench-deps
py harness/bench.py --build build/msvc-release --tool-manifest build/bench-deps/builds.json --competitors weld hdiffz bidiff bidiff-max zstd bsdiff xdelta3
```

The preparation script records revisions, executable hashes, toolchain versions and build elapsed, CPU and memory
samples; a failed build is recorded in its manifest, not treated as a win. bidiff runs its hash matcher at default
compression and with `--max`, with separate thread scaling. Its Rust driver times checksum-inclusive file and memory
apply with a persistent Rayon pool whose size it reports, and with `--diff` times default and max generation with the
pinned CLI's mimalloc allocator, block size 32, 1 MiB scan chunks and compression levels 3 and 22. bidiff's
generation API does not self-check its patch; every patch is applied with both checksums and compared to the new file
outside timing. The command-line timings include the pool's start.

HDiffPatch's `-m-6 -SD -c-zstd-19-23` settings are the default. `--hdiff-format WD` and `--hdiff-window 2m`,
`4m-128k` or `16m-256k` select its windowed baselines; the in-process drivers do not read WD patches, so those
results are command-line only.

On Windows, `--competitors msdelta msdelta-raw` adds MSDelta: `CreateDeltaW` with the CRC32 signature and
`DELTA_FILE_TYPE_SET_EXECUTABLES_LATEST` (msdelta) or `DELTA_FILE_TYPE_SET_RAW_ONLY` (msdelta-raw), and
`ApplyDeltaW`, on one thread. Each create and apply is a Python child process, so elapsed times and peaks include the
interpreter; the report also gives the time inside each call. MSDelta refuses inputs above about 32 MB; such a pair
is reported as refused. The metadata records the DLL's path, file version and SHA-256.

## Pairs and corpora

`--pairs <file>` runs another list laid out like `data/pairs.json`, cached in `<build>/bench/<its name>`. A
downloaded source is used as it is, or names an archive `"member"` (zip or tar), or sets `"decompress"` (gzip, bzip2
or xz, by the download's suffix), `"base64"` (the download is base64 text) or `"repack": "tar"` (a zip's files, in
name order, written as an uncompressed tar). A source may also be a local file, `{"path": ...}`, with an optional
`"sha256"`. A pair may name the `"update"` it belongs
to; the file's `"updates"` list describes each update (`"name"`, `"note"`, and the `"unchanged"`, `"added"` and
`"removed"` files it does not patch), and the report then adds each update's totals. Local source files are only
read; the harness copies them into its input cache and checks cached inputs before reuse. `--only` selects pairs and
labels incomplete update totals as partial. `harness/generate_corpora.py` writes deterministic large, adversarial
and tiny-file corpora with such a list.

`data/pairs-field.json` holds what the other tools publish their own benchmarks on, as far as it is public: the
Linux, LLVM, WordPress and zstd tarballs of zstd's `--patch-from` release notes; the Wine and Firefox tarballs and the
Chrome binary of bidiff's benchmark; Courgette's own test executables and Chrome's `chrome.dll`; the Firefox
`libxul` Mozilla compared Zucchini, Courgette and bsdiff on; the curl, PostgreSQL, FFmpeg, Go and VS Code releases of
HDiffPatch's test set; the Python tarballs and MicroPython firmware detools uses; and, beyond them, an Android APK,
a Debian ISO, a Debian cloud VM image and a set of Windows PDBs. `data/pairs-large.json` holds pairs of 1 GB and up:
bidiff's and HDiffPatch's own Linux kernel pairs, an Ubuntu server ISO, a Raspberry Pi OS disk image and a game
release. These need 32 GB of RAM and about 25 GB of disk for downloads and inputs; run them with `--diff-runs 1
--apply-runs 1 --yardstick-runs 1 --tolerate-failures`.

With bsdiff4 installed, set `WELD_BENCH_DEPS` to a completed competitor manifest to have `ctest` also run zstd,
bsdiff, xdelta3 and bidiff, with bidiff's Rust driver.

## Licence

This repository's own files are under the MIT licence in `LICENSE`. weld, the competitors above, the libraries vcpkg
installs and the files `data/pairs.json` names are fetched from their publishers when built or run, keep their own
licences, and are not part of this repository.
