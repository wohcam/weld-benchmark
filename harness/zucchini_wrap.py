"""Thin wrapper around Chromium's standalone zucchini binary with outer zstd-19 or xz compression."""

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def run_cmd(cmd):
    t0 = time.perf_counter()
    res = subprocess.run(list(map(str, cmd)), capture_output=True, text=True)
    dt = time.perf_counter() - t0
    return res, dt


def main():
    if len(sys.argv) < 7:
        raise SystemExit("usage: zucchini_wrap.py <gen|apply> <zstd|xz|raw> <zucchini> <codec_bin> <a1> <a2> <a3>")
    action, codec, zucchini, codec_bin, a1, a2, a3 = sys.argv[1:8]
    with tempfile.TemporaryDirectory() as tmp:
        raw_patch = Path(tmp) / "raw.zucchini"
        if action == "gen":
            old, new, out_patch = Path(a1), Path(a2), Path(a3)
            res, zuc_s = run_cmd([zucchini, "-gen", old, new, raw_patch])
            if res.returncode != 0 or not raw_patch.is_file():
                msg = (res.stderr or res.stdout).strip().splitlines()
                print(json.dumps({"refused": f"exit {res.returncode}: {msg[-1] if msg else 'failed'}"}))
                return
            raw_bytes = raw_patch.stat().st_size
            codec_s = 0.0
            if codec == "raw":
                raw_patch.replace(out_patch)
            elif codec == "zstd":
                res2, codec_s = run_cmd([codec_bin, "-q", "-f", "-19", "--long=23", "-T1", raw_patch, "-o", out_patch])
                if res2.returncode != 0:
                    raise SystemExit(f"zstd failed: {res2.stderr}")
            elif codec == "xz":
                res2, codec_s = run_cmd([codec_bin, "-9", "-c", raw_patch])
                if res2.returncode != 0:
                    raise SystemExit(f"xz failed: {res2.stderr}")
                out_patch.write_bytes(res2.stdout.encode("latin1") if isinstance(res2.stdout, str) else res2.stdout)
            else:
                raise SystemExit(f"unknown codec {codec}")
            print(json.dumps({"zucchini_s": zuc_s, "codec_s": codec_s, "raw_patch_bytes": raw_bytes}))
        elif action == "apply":
            old, in_patch, out_new = Path(a1), Path(a2), Path(a3)
            codec_s = 0.0
            if codec == "raw":
                apply_src = in_patch
            elif codec == "zstd":
                res2, codec_s = run_cmd([codec_bin, "-q", "-f", "-d", "--long=23", in_patch, "-o", raw_patch])
                if res2.returncode != 0:
                    raise SystemExit(f"zstd -d failed: {res2.stderr}")
                apply_src = raw_patch
            elif codec == "xz":
                t0 = time.perf_counter()
                with open(raw_patch, "wb") as sink:
                    res2 = subprocess.run([codec_bin, "-d", "-c", str(in_patch)], stdout=sink, stderr=subprocess.PIPE)
                codec_s = time.perf_counter() - t0
                if res2.returncode != 0:
                    raise SystemExit(f"xz -d failed: {res2.stderr.decode(errors='replace')}")
                apply_src = raw_patch
            else:
                raise SystemExit(f"unknown codec {codec}")
            res, zuc_s = run_cmd([zucchini, "-apply", old, apply_src, out_new])
            if res.returncode != 0:
                raise SystemExit(f"zucchini -apply failed ({res.returncode}): {res.stderr}")
            print(json.dumps({"zucchini_s": zuc_s, "codec_s": codec_s}))
        else:
            raise SystemExit(f"unknown action {action}")


if __name__ == "__main__":
    # Binary-safe xz stdout capture needs bytes mode; fix xz gen to write directly to file.
    if len(sys.argv) >= 8 and sys.argv[1] == "gen" and sys.argv[2] == "xz":
        _, _, codec, zucchini, codec_bin, a1, a2, a3 = sys.argv[:8]
        with tempfile.TemporaryDirectory() as tmp:
            raw_patch = Path(tmp) / "raw.zucchini"
            res, zuc_s = run_cmd([zucchini, "-gen", a1, a2, raw_patch])
            if res.returncode != 0 or not raw_patch.is_file():
                msg = (res.stderr or res.stdout).strip().splitlines()
                print(json.dumps({"refused": f"exit {res.returncode}: {msg[-1] if msg else 'failed'}"}))
                raise SystemExit(0)
            raw_bytes = raw_patch.stat().st_size
            t0 = time.perf_counter()
            with open(a3, "wb") as sink:
                res2 = subprocess.run([codec_bin, "-9", "-c", str(raw_patch)], stdout=sink, stderr=subprocess.PIPE)
            codec_s = time.perf_counter() - t0
            if res2.returncode != 0:
                raise SystemExit(f"xz failed: {res2.stderr.decode(errors='replace')}")
            print(json.dumps({"zucchini_s": zuc_s, "codec_s": codec_s, "raw_patch_bytes": raw_bytes}))
    else:
        main()
