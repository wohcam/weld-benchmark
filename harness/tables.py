"""Writes the comparison tables, one per profile tier, from one or more results.json files, as Markdown.

    py harness/tables.py results/<run>/results.json [...]

A tier sets every tool to its own profile of that kind: fast, standard (the settings each tool is usually run with) or
max (the smallest patch the tool can make). Times are sums of each tool's best run per pair, process start included;
apply takes the best of the thread counts measured. Totals cover the pairs every tool of the tier finished.
"""

import argparse
import json
from pathlib import Path

TIERS = {
    "fast": [("weld", "weld-fast", "`diff --fast`"),
             ("HDiffPatch", "hdiffz-fast", "`-s-64 -SD -c-zstd-3-23`"),
             ("bidiff", "bidiff", "defaults"),
             ("zstd", "zstd-fast", "`-3 --long=31 --patch-from`"),
             ("xdelta3", "xdelta3-fast", "`-1`")],
    "standard": [("weld", "weld", "defaults"),
                 ("HDiffPatch", "hdiffz", "`-m-6 -SD -c-zstd-19-23`"),
                 ("bidiff", "bidiff", "defaults"),
                 ("zstd", "zstd", "`-19 --long=31 --patch-from`"),
                 ("xdelta3", "xdelta3", "`-9`"),
                 ("bsdiff", "bsdiff", "bsdiff4, its only setting")],
    "max": [("weld", "weld-max", "`diff --max`"),
            ("HDiffPatch", "hdiffz-max", "`-m-6 -SD -c-lzma2-9-16m`"),
            ("bidiff", "bidiff-max", "`--max`"),
            ("zstd", "zstd-max", "`--ultra -22 --long=31 --patch-from`"),
            ("xdelta3", "xdelta3-max", "`-9 -B <old size>`")],
}
MIB = 1 << 20


def best(result, prefix):
    keys = [key for key in result["summaries"] if key == prefix or key.startswith(prefix + "_t")]
    if not keys:
        return None, None
    return (min(result["summaries"][key]["best_s"] for key in keys),
            max(result["summaries"][key]["peak_bytes"] for key in keys))


def measured(result, name):
    """Patch bytes, diff seconds and peak, apply seconds and peak, or None where the tool did not finish."""
    size = result.get(name)
    if not isinstance(size, int):
        return None
    diff = best(result, f"{name}_diff")
    apply = best(result, f"{name}_apply")
    if diff[0] is None or apply[0] is None:
        return None
    return size, *diff, *apply


def number(value):
    return f"{value:,}"


def seconds(value):
    return f"{value:.2f}" if value < 100 else f"{value:,.0f}"


def tier_table(results, tier):
    tools = [(label, name, flags) for label, name, flags in TIERS[tier] if any(name in r for r in results)]
    rows = {r["name"]: {name: measured(r, name) for _, name, _ in tools} for r in results}
    common = [r for r in results if all(rows[r["name"]][name] for _, name, _ in tools)]
    smallest = {name: 0 for _, name, _ in tools}
    for r in common:
        low = min(rows[r["name"]][name][0] for _, name, _ in tools)
        for _, name, _ in tools:
            smallest[name] += rows[r["name"]][name][0] == low
    lines = [f"### {tier.capitalize()}", "",
             f"{len(common)} of {len(results)} pairs, {number(sum(r['new'] for r in common))} bytes of new files.", "",
             "| Tool | Settings | Patch bytes | Smallest on | Diff s | Apply s | Peak diff MiB | Peak apply MiB |",
             "|---|---|---:|---:|---:|---:|---:|---:|"]
    for label, name, flags in sorted(tools, key=lambda tool: sum(rows[r["name"]][tool[1]][0] for r in common)):
        values = [rows[r["name"]][name] for r in common]
        lines.append(f"| {label} | {flags} | {number(sum(v[0] for v in values))} | {smallest[name]} "
                     f"| {seconds(sum(v[1] for v in values))} | {seconds(sum(v[3] for v in values))} "
                     f"| {number(round(max(v[2] for v in values) / MIB))} | {number(round(max(v[4] for v in values) / MIB))} |")
    missing = [(r, label, name) for r in results for label, name, _ in tools if not rows[r["name"]][name]]
    if missing:
        lines += ["", "Left out of the totals:", ""]
        for r, label, name in missing:
            reason = r.get("refused", {}).get(name, "not measured")
            lines.append(f"- {r['name']}, {label}: {reason.splitlines()[0][:160]}")
    lines += ["", "| Pair | Kind | New bytes | " + " | ".join(label for label, _, _ in tools) + " |",
              "|---|---|---:|" + "---:|" * len(tools)]
    for r in results:
        sizes = [rows[r["name"]][name][0] if rows[r["name"]][name] else None for _, name, _ in tools]
        low = min((size for size in sizes if size is not None), default=None)
        cells = ["-" if size is None else f"**{number(size)}**" if size == low else number(size) for size in sizes]
        lines.append(f"| {r['name']} | {r['kind']} | {number(r['new'])} | " + " | ".join(cells) + " |")
    lines += ["", "| Pair | " + " | ".join(f"{label} diff s" for label, _, _ in tools) + " | "
              + " | ".join(f"{label} apply s" for label, _, _ in tools) + " |",
              "|---|" + "---:|" * (2 * len(tools))]
    for r in results:
        cells = [rows[r["name"]][name] for _, name, _ in tools]
        lines.append(f"| {r['name']} | " + " | ".join("-" if c is None else seconds(c[1]) for c in cells) + " | "
                     + " | ".join("-" if c is None else seconds(c[3]) for c in cells) + " |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", nargs="+", type=Path)
    args = parser.parse_args()
    results = [r for path in args.results for r in json.loads(path.read_text())]
    print("\n\n".join(tier_table(results, tier) for tier in TIERS))
    if any("weld-mem" in r for r in results):
        lines = ["", "### weld, applying in the memory the patch states", "",
                 "| Pair | Stated MiB | Apply s | Peak apply MiB | Default apply s | Default peak MiB |",
                 "|---|---:|---:|---:|---:|---:|"]
        for r in results:
            limited, default = best(r, "weld-mem_apply"), best(r, "weld_apply")
            if limited[0] is not None and default[0] is not None:
                lines.append(f"| {r['name']} | {r.get('weld_memory', 0) / MIB:.1f} | {seconds(limited[0])} "
                             f"| {limited[1] / MIB:.1f} | {seconds(default[0])} | {default[1] / MIB:.1f} |")
        print("\n".join(lines))


if __name__ == "__main__":
    main()
