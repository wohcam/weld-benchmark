"""Deterministic generators for large-file, adversarial, and tiny-file stress corpora.

Every generated pair is deterministic across OSes and architectures and emits a
bench.py-compatible pairs JSON manifest with verified SHA-256 digests.
"""

import argparse
import hashlib
import json
import random
import struct
import zipfile
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(4 << 20):
            h.update(chunk)
    return h.hexdigest()


def prng_block(seed: int, size: int) -> bytes:
    """Fast deterministic pseudo-random bytes via repeated BLAKE2b counter blocks."""
    out = bytearray()
    ctr = 0
    prefix = struct.pack("<Q", seed)
    while len(out) < size:
        h = hashlib.blake2b(prefix + struct.pack("<Q", ctr), digest_size=64).digest()
        out.extend(h)
        ctr += 1
    return bytes(out[:size])


def make_structured_pak(path_old: Path, path_new: Path, total_mib: int, edit_pct: float, seed: int):
    """Create a structured archive pair with code-like records, tables, text, and incompressible blocks."""
    chunk_size = 1 << 20
    rng = random.Random(seed)
    tmpl_code = bytearray(chunk_size)
    for i in range(0, chunk_size, 16):
        struct.pack_into(
            "<BBHIQ",
            tmpl_code,
            i,
            0xE8 if (i & 63) == 0 else 0x48,
            (i >> 4) & 0xFF,
            (i >> 8) & 0xFFFF,
            (i * 2654435761) & 0xFFFFFFFF,
            (i * 11400714819323198485) & 0xFFFFFFFFFFFFFFFF,
        )
    tmpl_table = bytearray(chunk_size)
    for i in range(0, chunk_size, 8):
        struct.pack_into("<II", tmpl_table, i, i // 8, ((i // 8) * 17 + 13) & 0xFFFFFFFF)
    tmpl_text = (
        b"asset_entry_record: version=1.0.0 path=/data/textures/hero_albedo_4k.dds flags=0x00001024\n"
        * (chunk_size // 89 + 1)
    )[:chunk_size]
    tmpl_incomp = prng_block(seed + 99, chunk_size)

    templates = [bytes(tmpl_code), bytes(tmpl_table), tmpl_text, tmpl_incomp]
    num_chunks = total_mib
    edit_chunks = set(rng.sample(range(num_chunks), max(1, int(num_chunks * edit_pct / 100.0))))
    shift_at = num_chunks // 4
    insert_blob = prng_block(seed + 777, 16384)

    with path_old.open("wb") as fo, path_new.open("wb") as fn:
        for idx in range(num_chunks):
            kind = idx % 4
            base = bytearray(templates[kind])
            stamp = struct.pack("<I", idx ^ (seed & 0xFFFFFFFF))
            for off in range(0, chunk_size, 4096):
                base[off : off + 4] = stamp
            fo.write(base)

            if idx == shift_at:
                fn.write(insert_blob)
            if idx in edit_chunks:
                mut = bytearray(base)
                r2 = random.Random(seed + idx * 31)
                for _ in range(256):
                    pos = r2.randrange(0, chunk_size - 64)
                    mut[pos : pos + 64] = struct.pack("<QQQQQQQQ", *[r2.getrandbits(64) for _ in range(8)])
                fn.write(mut)
            else:
                fn.write(base)


def generate_large(out_dir: Path, sizes_mib=(512, 1024, 2048)):
    out_dir.mkdir(parents=True, exist_ok=True)
    pairs = []
    configs = [(512, 1.5, 1001, "pak-512m"), (1024, 1.0, 1002, "pak-1g"), (2048, 0.5, 1003, "pak-2g")]
    for mib, pct, seed, name in configs:
        if mib not in sizes_mib:
            continue
        p_old = out_dir / f"{name}.old"
        p_new = out_dir / f"{name}.new"
        if not (p_old.exists() and p_new.exists()):
            print(f"Generating {name} ({mib} MiB, {pct}% edited chunks)...", flush=True)
            make_structured_pak(p_old, p_new, mib, pct, seed)
        pairs.append(
            {
                "name": name,
                "kind": "large",
                "old": {"path": str(p_old.resolve()), "sha256": sha256_file(p_old)},
                "new": {"path": str(p_new.resolve()), "sha256": sha256_file(p_new)},
            }
        )
    manifest = out_dir / "pairs-large.json"
    manifest.write_text(json.dumps({"pairs": pairs}, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {manifest}", flush=True)


def generate_adversarial(out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    pairs = []

    p_old, p_new = out_dir / "rand-32m-full.old", out_dir / "rand-32m-full.new"
    if not (p_old.exists() and p_new.exists()):
        print("Generating rand-32m-full...", flush=True)
        p_old.write_bytes(prng_block(2001, 32 << 20))
        p_new.write_bytes(prng_block(2002, 32 << 20))
    pairs.append(
        {
            "name": "rand-32m-full",
            "kind": "incompressible",
            "old": {"path": str(p_old.resolve()), "sha256": sha256_file(p_old)},
            "new": {"path": str(p_new.resolve()), "sha256": sha256_file(p_new)},
        }
    )

    p_old, p_new = out_dir / "rand-32m-edit.old", out_dir / "rand-32m-edit.new"
    if not (p_old.exists() and p_new.exists()):
        print("Generating rand-32m-edit...", flush=True)
        base = prng_block(2003, 32 << 20)
        p_old.write_bytes(base)
        mut = bytearray(base[: 8 << 20]) + bytearray(prng_block(2004, 65536)) + bytearray(base[8 << 20 :])
        rng = random.Random(2005)
        for _ in range(1000):
            pos = rng.randrange(0, len(mut) - 100)
            mut[pos : pos + 100] = prng_block(2006 + pos, 100)
        p_new.write_bytes(mut)
    pairs.append(
        {
            "name": "rand-32m-edit",
            "kind": "incompressible",
            "old": {"path": str(p_old.resolve()), "sha256": sha256_file(p_old)},
            "new": {"path": str(p_new.resolve()), "sha256": sha256_file(p_new)},
        }
    )

    p_old, p_new = out_dir / "zip-32m-recompress.old", out_dir / "zip-32m-recompress.new"
    if not (p_old.exists() and p_new.exists()):
        print("Generating zip-32m-recompress...", flush=True)
        members = [(f"asset_{i:03d}.bin", prng_block(3000 + i, 512 << 10)) for i in range(64)]
        with zipfile.ZipFile(p_old, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for name, data in members:
                zi = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
                zf.writestr(zi, data)
        with zipfile.ZipFile(p_new, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for i, (name, data) in enumerate(members):
                zi = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
                if i == 10:
                    data = prng_block(3999, 520 << 10)
                zf.writestr(zi, data)
    pairs.append(
        {
            "name": "zip-32m-recompress",
            "kind": "compressed",
            "old": {"path": str(p_old.resolve()), "sha256": sha256_file(p_old)},
            "new": {"path": str(p_new.resolve()), "sha256": sha256_file(p_new)},
        }
    )

    p_old, p_new = out_dir / "repeat-16m-pathological.old", out_dir / "repeat-16m-pathological.new"
    if not (p_old.exists() and p_new.exists()):
        print("Generating repeat-16m-pathological...", flush=True)
        period = b"ABCD1234abcd5678"
        base = bytearray(period * ((16 << 20) // len(period)))
        rng = random.Random(4001)
        for _ in range(500):
            base[rng.randrange(0, len(base))] = rng.randrange(0, 256)
        p_old.write_bytes(base)
        mut = bytearray(base)
        for _ in range(500):
            mut[rng.randrange(0, len(mut))] = rng.randrange(0, 256)
        p_new.write_bytes(mut)
    pairs.append(
        {
            "name": "repeat-16m-pathological",
            "kind": "pathological",
            "old": {"path": str(p_old.resolve()), "sha256": sha256_file(p_old)},
            "new": {"path": str(p_new.resolve()), "sha256": sha256_file(p_new)},
        }
    )

    manifest = out_dir / "pairs-adversarial.json"
    manifest.write_text(json.dumps({"pairs": pairs}, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {manifest}", flush=True)


def generate_tiny_batch(out_dir: Path, count: int = 100):
    old_dir = out_dir / "tiny-batch" / "old"
    new_dir = out_dir / "tiny-batch" / "new"
    old_dir.mkdir(parents=True, exist_ok=True)
    new_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(5001)
    pairs = []
    for i in range(count):
        size = rng.choice([512, 1024, 4096, 8192, 16384, 32768, 65536])
        if i % 2 == 0:
            lines = [f'{{"id":{i},"line":{j},"key":"val_{j % 17}","enabled":true}}\n' for j in range(size // 45 + 1)]
            old_b = "".join(lines).encode()[:size]
            new_b = old_b.replace(b'"enabled":true', b'"enabled":false', 2) + b"\n# updated\n"
        else:
            old_b = prng_block(5100 + i, size)
            pos = size // 3
            new_b = old_b[:pos] + prng_block(5900 + i, 128) + old_b[pos + 64 :]
        name = f"tiny_{i:03d}.dat"
        po, pn = old_dir / name, new_dir / name
        po.write_bytes(old_b)
        pn.write_bytes(new_b)
        if i < 10:
            pairs.append(
                {
                    "name": f"tiny_{i:03d}",
                    "kind": "tiny",
                    "old": {"path": str(po.resolve()), "sha256": sha256_file(po)},
                    "new": {"path": str(pn.resolve()), "sha256": sha256_file(pn)},
                }
            )
    manifest = out_dir / "pairs-tiny-sample.json"
    manifest.write_text(json.dumps({"pairs": pairs}, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {count} tiny pairs in {out_dir / 'tiny-batch'} and {manifest}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument(
        "--only", nargs="*", choices=("large", "adversarial", "tiny"), default=["large", "adversarial", "tiny"]
    )
    parser.add_argument("--large-mib", type=int, nargs="+", default=[512, 1024, 2048])
    args = parser.parse_args()
    if "large" in args.only:
        generate_large(args.out / "large", sizes_mib=args.large_mib)
    if "adversarial" in args.only:
        generate_adversarial(args.out / "adversarial")
    if "tiny" in args.only:
        generate_tiny_batch(args.out / "tiny")


if __name__ == "__main__":
    main()
