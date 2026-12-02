#!/usr/bin/env python3
"""List every tracker item the documents name, with its status and its evidence.

    tracker_evidence.py --repo <path-or-owner/name> [--since YYYY-MM-DD] FILE_OR_DIR...

Reads the documents, collects every "#123" reference, and asks GitHub (through the
`gh` command) for each one: state, close date, number of comments, and number of
linked changes that closed it. A closed item with no comment and no linked change is
flagged NO FIX EVIDENCE. With --since it also lists items and merged changes updated
after that date, because a change can ship with no item at all.

Read-only. Standard library only. GitHub trackers only: for any other tracker the
facts-checker role does this by hand. A model noticing is not a check; this is.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

REF = re.compile(r"(?<![\w&/])#(\d{1,6})\b")
FIELDS = "number,title,state,stateReason,closedAt,comments,closedByPullRequestsReferences"


def collect_refs(paths):
    """Return {number: [files that name it]} for every text file under paths."""
    refs = {}
    for root in paths:
        root = Path(root)
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
        for f in files:
            try:
                text = f.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for m in REF.finditer(text):
                refs.setdefault(int(m.group(1)), set()).add(f.name)
    return {n: sorted(v) for n, v in sorted(refs.items())}


def classify(item):
    """Return the evidence label for one tracker item (a dict from gh)."""
    state = item.get("state", "")
    comments = len(item.get("comments") or [])
    linked = len(item.get("closedByPullRequestsReferences") or [])
    if state == "OPEN":
        return "open"
    if item.get("stateReason") == "NOT_PLANNED":
        return "closed, not planned"
    if comments == 0 and linked == 0:
        return "NO FIX EVIDENCE"
    if linked == 0:
        return "closed, no linked change"
    return "closed by a linked change"


def gh(args, repo):
    cmd = ["gh"] + args
    cwd = None
    if Path(repo).is_dir():
        cwd = repo
    else:
        cmd += ["-R", repo]
    out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return out.returncode, out.stdout, out.stderr


def row(item, files):
    title = (item.get("title") or "").replace("|", "/")[:70]
    return "| #{} | {} | {} | {} | {} | {} | {} |".format(
        item["number"], item.get("state", "?"), (item.get("closedAt") or "")[:10],
        len(item.get("comments") or []), len(item.get("closedByPullRequestsReferences") or []),
        classify(item), title + (" (" + ", ".join(files) + ")" if files else ""))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--repo", required=True, help="local checkout or owner/name")
    ap.add_argument("--since", help="also list items and merged changes since YYYY-MM-DD")
    a = ap.parse_args(argv)

    refs = collect_refs(a.paths)
    print("# Tracker evidence\n")
    print("{} item(s) named in the documents.\n".format(len(refs)))
    print("| Item | State | Closed | Comments | Linked changes | Evidence | Title (named in) |")
    print("|---|---|---|---|---|---|---|")
    missing = []
    for n, files in refs.items():
        code, out, _ = gh(["issue", "view", str(n), "--json", FIELDS], a.repo)
        if code != 0:
            missing.append(n)
            continue
        print(row(json.loads(out), files))
    if missing:
        print("\nNot found in the tracker: " + ", ".join("#%d" % n for n in missing))

    if a.since:
        print("\n## Updated since {}\n".format(a.since))
        code, out, err = gh(["issue", "list", "--state", "all", "--limit", "1000", "--search",
                             "updated:>=" + a.since, "--json", "number,title,state,updatedAt"], a.repo)
        items = json.loads(out) if code == 0 else []
        new = [i for i in items if i["number"] not in refs]
        print("{} item(s) updated; {} not named in the documents:\n".format(len(items), len(new)))
        for i in new:
            print("- #{} {} ({}, {})".format(i["number"], i["title"][:90], i["state"], i["updatedAt"][:10]))
        if len(items) >= 1000:
            print("\nLIMIT REACHED: 1000 items returned; narrow --since.")
        print("\n## Changes merged since {}\n".format(a.since))
        code, out, err = gh(["pr", "list", "--state", "merged", "--limit", "500", "--search",
                             "merged:>=" + a.since, "--json", "number,title,mergedAt,baseRefName"], a.repo)
        for p in (json.loads(out) if code == 0 else []):
            print("- change #{} into {} on {}: {}".format(p["number"], p["baseRefName"], p["mergedAt"][:10], p["title"][:90]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
