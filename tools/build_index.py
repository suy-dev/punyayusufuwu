#!/usr/bin/env python3
"""Regenerate the index table in the root README.md.

Each top-level folder (NN-name/) holds a README.md that starts with front matter:

    ---
    title: Structural Calculation Notes
    summary: one line
    standards: SNI 2847:2019, AISC 360-16
    status: active
    updated: 2026-12-11
    ---

The script reads those fields and rewrites everything between
<!-- INDEX:START --> and <!-- INDEX:END --> in the root README.md.

Usage:  python tools/build_index.py          # rewrite README.md
        python tools/build_index.py --check  # exit 1 if README.md is stale (for CI)
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- INDEX:START -->", "<!-- INDEX:END -->"
FIELDS = ("title", "summary", "standards", "status", "updated")
FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


def read_front_matter(path: Path) -> dict[str, str]:
    m = FM_RE.match(path.read_text(encoding="utf-8"))
    if not m:
        raise ValueError(f"{path.relative_to(ROOT)}: missing front matter")
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            data[key.strip()] = val.strip()
    missing = [f for f in FIELDS if f not in data]
    if missing:
        raise ValueError(f"{path.relative_to(ROOT)}: missing {', '.join(missing)}")
    return data


def build_table() -> str:
    sections = sorted(
        p for p in ROOT.iterdir()
        if p.is_dir() and re.match(r"^\d{2}-", p.name) and (p / "README.md").exists()
    )
    rows = [
        "| # | Section | What's inside | Standards | Status | Updated |",
        "|---|---|---|---|---|---|",
    ]
    for p in sections:
        fm = read_front_matter(p / "README.md")
        num = p.name[:2]
        rows.append(
            f"| {num} | [{fm['title']}](./{p.name}/) | {fm['summary']} | "
            f"{fm['standards']} | {fm['status']} | {fm['updated']} |"
        )
    return "\n".join(rows)


def render(readme_text: str) -> str:
    if START not in readme_text or END not in readme_text:
        raise ValueError("README.md has no INDEX markers")
    head, rest = readme_text.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n{build_table()}\n{END}{tail}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if README.md is out of date")
    args = ap.parse_args()

    current = README.read_text(encoding="utf-8")
    updated = render(current)
    if args.check:
        if updated != current:
            print("README.md index is stale: run python tools/build_index.py")
            return 1
        print("README.md index is up to date")
        return 0
    if updated != current:
        README.write_text(updated, encoding="utf-8")
        print("README.md index rewritten")
    else:
        print("README.md index already up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
