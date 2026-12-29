#!/usr/bin/env python3
"""Warn when docs/feature-map/README.md and the project's features drift apart.

The map's README holds the command that lists what a user can reach, in a
fenced block marked `sh feature-list` (one item per output line), and a table
under "## All features" whose "Covers" column names those items in backticks.
A name may use * to cover a group. This script always exits 0: it warns.
"""
import fnmatch
import re
import subprocess
import sys
from pathlib import Path


def parse(text):
    command = re.search(r"^```sh feature-list\n(.*?)^```", text, re.M | re.S)
    section = re.search(r"^## All features$(.*?)(?=^## |\Z)", text, re.M | re.S)
    covers, column = [], None
    for line in (section.group(1) if section else "").splitlines():
        if not line.startswith("|"):
            column = None
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if "Covers" in cells:
            column = cells.index("Covers")
        elif column is not None and column < len(cells):
            covers += re.findall(r"`([^`]+)`", cells[column])
    return (command.group(1).strip() if command else None), covers


def compare(items, covers):
    # Exact match first: a route such as /maps/[id] is not a pattern.
    def hit(item, cover):
        return item == cover or ("*" in cover and fnmatch.fnmatchcase(item, cover.replace("[", "[[]")))

    missing = [i for i in items if not any(hit(i, c) for c in covers)]
    gone = [c for c in covers if not any(hit(i, c) for i in items)]
    return missing, gone


def main(argv):
    readme = Path(argv[1] if len(argv) > 1 else "docs/feature-map/README.md")
    command, covers = parse(readme.read_text(encoding="utf-8"))
    if not command or not covers:
        print(f"::warning::feature map not checked: {readme} needs a `sh feature-list` block and a Covers column")
        return 0
    run = subprocess.run(command, shell=True, capture_output=True, text=True)
    items = sorted({line.strip() for line in run.stdout.splitlines() if line.strip()})
    if run.returncode != 0 or not items:
        print(f"::warning::feature map not checked: the list command failed or listed nothing (exit {run.returncode})")
        return 0
    missing, gone = compare(items, covers)
    for item in missing:
        print(f"::warning::not in the feature index: {item}")
    for cover in gone:
        print(f"::warning::in the feature index but not in the product: {cover}")
    if not missing and not gone:
        print(f"feature index matches the {len(items)} items the product lists")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
