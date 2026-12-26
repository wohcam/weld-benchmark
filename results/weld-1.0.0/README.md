# weld 1.0.0 against other diff tools

The run behind the comparison in weld's README and its Performance page: every tool at its fast, standard and max
profile (see Profiles in this repository's README) on 39 public pairs.

- weld: commit `52b100dcc04dd96f5f655a752af19a9a52543f16`, built by this repository's `msvc-release` preset (MSVC
  19.51). weld 1.0.0 is that commit plus documentation, CI and test changes and two build fixes for macOS, WebAssembly
  and FreeBSD, which leave its patches the same.
- This repository: commit `963f5ecd64d959fb07b2b989c6acae1bc5bb2f04`, clean.
- Machine: Lenovo Yoga Pro 7 laptop, AMD Ryzen AI 9 365 (10 cores, 20 threads), 32 GB of LPDDR5X-7500 RAM, NVMe SSD,
  Windows 11, on mains power in the Best performance power mode, otherwise idle.
- Tools: weld, HDiffPatch 5.1.3 (zstd and LZMA2 builds) and bidiff at 20 diff threads, zstd `--patch-from` 1.6.0,
  bsdiff4 1.4.4 and xdelta3 3.3.0, as each set's `metadata.json` records with their revisions and hashes.

| set | pairs | new files | rounds |
|---|---:|---:|---|
| `core`: `data/pairs.json` | 12 | 361 MB | three of each diff and apply |
| `field`: `data/pairs-field.json` | 22 | 5.5 GB | three, one for zstd, xdelta3 and bsdiff |
| `large`: `data/pairs-large.json` | 5 | 8.4 GB | one |

Commands, from this repository with the build and competitors prepared as its README says:

```powershell
$common = "--build", "build/msvc-release", "--tool-manifest", "build/bench-deps/builds.json", "--competitors",
  "weld", "weld-fast", "weld-max", "weld-mem", "hdiffz", "hdiffz-fast", "hdiffz-max", "bidiff", "bidiff-max",
  "zstd", "zstd-fast", "zstd-max", "xdelta3", "xdelta3-fast", "xdelta3-max", "bsdiff",
  "--threads", "20", "--tolerate-failures", "--timeout", "10800"
py harness/bench.py @common --protocol screen --output core
py harness/bench.py @common --pairs data/pairs-field.json --yardstick-runs 1 --process-only --output field
py harness/bench.py @common --pairs data/pairs-large.json --diff-runs 1 --apply-runs 1 --yardstick-runs 1 `
  --process-only --output large
```

`tables.md` holds the tables `harness/tables.py` writes for each set. In each set's folder, `report.md` is the
harness's report, `results.json` every sample and summary, and `metadata.json` the commits, tools, compiler,
configuration and arguments. The paths in them are the benchmark machine's, with the user name replaced by `<user>`.
The patches themselves are left out: they are derived from the pairs' third-party files and take gigabytes.

Not every tool ran on every pair. bsdiff was not run where the old file is above 1 GiB: the field set's Linux
tarball and four of the large pairs. zstd failed on the Raspberry Pi OS image at every level with `Can't handle files
larger than 2 GB`.

bsdiff runs through bsdiff4, a Python package, in a child Python process: its times include the interpreter's start.
Peak memory is the peak working set of each tool's process, which counts the pages of files a tool maps, such as
weld's apply mapping the old file.
