#!/usr/bin/env python3
"""List every tracker item the documents name, with its status and its evidence.

    tracker_evidence.py --repo <path-or-owner/name> [--since YYYY-MM-DD]
                        [--search "words"]... [--related N] [--label NAME]... [--digest DIR] FILE_OR_DIR...

Reads the documents, collects every "#123" reference, and asks GitHub (through the
`gh` command) for each one: state, close date, number of comments, and number of
linked changes that closed it. A closed item with no comment and no linked change is
flagged NO FIX EVIDENCE. With --since it also lists items and merged changes updated
after that date, because a change can ship with no item at all. --search lists items that
match a topic (for example "license", "privacy", "terms") and that the documents never
name: old closed work the documents forgot. --related N searches for N words taken from the named items' own titles (years first), which finds sibling items the documents forgot, such as another item about the same 2014 table. --digest writes each named item's text and
comments into files of about 60,000 characters, each item cut to its first 1,200 characters and its six newest comments, ready for a cheap reader to pull out the
decisions (who, when) and any "not live yet" notes.

Read-only. Standard library only. GitHub trackers only: for any other tracker the
facts-checker role does this by hand. A model noticing is not a check; this is.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

STOP = {"legal", "feat", "fix", "docs", "chore", "research", "security", "privacy", "terms", "issue", "update", "campaign", "campaigns", "should", "needs", "check", "after", "content", "account", "accounts", "launch", "their", "about", "before", "when", "users", "whether"}
SEARCH_SHOWN = 40       # topic-search rows printed per search; the rest are only counted


def title_words(titles, limit):
    """Pick words from the named items' titles worth searching: years and numbers, and words in 2 to 4 titles."""
    counts = {}
    for t in titles:
        for w in set(re.findall(r"[A-Za-z0-9][A-Za-z0-9'-]{3,}", t.lower())):
            counts[w] = counts.get(w, 0) + 1
    nums = sorted(w for w in counts if re.fullmatch(r"(19|20)\d\d", w))
    words = sorted((w for w, c in counts.items() if 2 <= c <= 4 and w not in STOP and not w.isdigit() and len(w) >= 5),
                   key=lambda w: (-counts[w], w))
    return (nums + words)[:limit]


REF = re.compile(r"(?<![\w&/])#(\d{1,6})\b")
# "#123 OPEN", "#123 (closed ...", "#123 is done": the status a document states next to a reference
STATED = re.compile(r"(?<![\w&/])#(\d{1,6})\b[^#\n]{0,110}?\b(OPEN|CLOSED|open|closed|done|shipped|merged)\b")


def stated_statuses(paths):
    """Return {number: [(file name, 'OPEN' or 'CLOSED')]} for each status a document states next to an item."""
    out = {}
    for root in paths:
        root = Path(root)
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
        for f in files:
            try:
                text = f.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for m in STATED.finditer(text):
                word = "OPEN" if m.group(2).lower() == "open" else "CLOSED"
                out.setdefault(int(m.group(1)), []).append((f.name, word))
    return out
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


def commit_refs(repo, number):
    """Count commits in a local checkout whose message names #number. Returns 0 for a remote repo."""
    if not os.path.isdir(repo):
        return 0
    try:
        out = subprocess.run(["git", "-C", repo, "log", "--all", "--oneline", "-E", "--grep=#{}([^0-9]|$)".format(number)],
                             capture_output=True, text=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return 0
    return len([l for l in out.splitlines() if l.strip()])


def classify(item):
    """Return the evidence label for one tracker item (a dict from gh).

    `commits` (optional key) is the count of commits that name the item; a closed item with
    a commit but no linked pull request is "closed, named by a commit", not "no fix evidence".
    """
    state = item.get("state", "")
    comments = len(item.get("comments") or [])
    linked = len(item.get("closedByPullRequestsReferences") or [])
    if state != "OPEN" and linked == 0 and item.get("commits"):
        return "closed, named by a commit"
    if state == "OPEN":
        return "open"
    if item.get("stateReason") == "NOT_PLANNED":
        return "closed, not planned"
    if item.get("is_pr"):
        return "closed pull request (is the change)"
    if comments == 0 and linked == 0:
        return "NO FIX EVIDENCE"
    if linked == 0:
        return "closed, no linked change"
    return "closed by a linked change"


BODY_LIMIT = 1200      # characters kept from an item body or a comment
COMMENT_LIMIT = 6      # newest comments kept per item


def digest_text(item):
    """Return one item as plain text: title, state, body, then each comment with author and date."""
    body = (item.get("body") or "").strip()
    parts = ["===== #{} {} [{}] closed {}".format(item["number"], item.get("title", ""), item.get("state", ""), (item.get("closedAt") or "-")[:10]),
             body[:BODY_LIMIT] + (" [...cut]" if len(body) > BODY_LIMIT else "")]
    for c in (item.get("comments") or [])[-COMMENT_LIMIT:]:
        who = (c.get("author") or {}).get("login", "?")
        text = (c.get("body") or "").strip()
        parts.append("--- comment by {} on {}\n{}".format(who, (c.get("createdAt") or "")[:16], text[:BODY_LIMIT] + (" [...cut]" if len(text) > BODY_LIMIT else "")))
    return "\n".join(parts) + "\n"


NOTE_WORDS = re.compile(r"\b(live|deployed|released|not live|trial|cookie|analytics|removed|no longer|opt-out|consent|terms|privacy|dmca|retention|delete[sd]?|strikes?|block(ed|ing)?|migration|applied)\b", re.I)


def change_notes(body, limit=3, width=200):
    """Up to `limit` lines of a change description that say what shipped or what a user sees."""
    out = []
    for line in (body or "").splitlines():
        line = line.strip(" -*>#\t")
        if len(line) >= 20 and NOTE_WORDS.search(line):
            out.append(line[:width])
        if len(out) >= limit:
            break
    return out


def last_word(item, width=300):
    """The newest comment on an item, trimmed, with its date."""
    cs = item.get("comments") or []
    if not cs:
        return ""
    c = cs[-1]
    return "{}: {}".format((c.get("createdAt") or "")[:10], " ".join((c.get("body") or "").split())[:width])


def is_pull_request(num, repo):
    """True when item number `num` is a pull request (a merged change is not an issue with no fix)."""
    if Path(repo).is_dir():
        path, cwd = "repos/{owner}/{repo}/issues/%d" % num, repo
    else:
        path, cwd = "repos/%s/issues/%d" % (repo, num), None
    try:
        out = subprocess.run(["gh", "api", path, "--jq", ".pull_request != null"], cwd=cwd, capture_output=True, text=True)
    except OSError:
        return False
    return out.returncode == 0 and out.stdout.strip() == "true"


def label_names(repo):
    code, out, _ = gh(["label", "list", "--limit", "200", "--json", "name"], repo)
    return [x["name"] for x in json.loads(out)] if code == 0 and out.strip() else []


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
    ap.add_argument("--search", action="append", default=[], help="topic words; repeatable")
    ap.add_argument("--digest", help="folder for item text and comments, in batches")
    ap.add_argument("--label", action="append", default=[], help="tracker label to list (for example legal); repeatable")
    ap.add_argument("--related", type=int, default=0, help="also search the tracker for this many words taken from the named items' titles")
    a = ap.parse_args(argv)

    refs = collect_refs(a.paths)
    stated = stated_statuses(a.paths)
    mismatches, no_link, search_unnamed, updated_unnamed, merged_count = [], 0, 0, 0, 0
    print("# Tracker evidence\n")
    print("{} item(s) named in the documents.\n".format(len(refs)))
    print("| Item | State | Closed | Comments | Linked changes | Evidence | Title (named in) |")
    print("|---|---|---|---|---|---|---|")
    missing, batch, batches, titles, lastwords = [], [], 0, [], []
    fields = FIELDS + (",body" if a.digest else "")
    if a.digest:
        Path(a.digest).mkdir(parents=True, exist_ok=True)

    def flush():
        nonlocal batch, batches
        if batch:
            batches += 1
            (Path(a.digest) / "items-{:02d}.txt".format(batches)).write_text("\n".join(batch), encoding="utf-8")
            batch = []

    for n, files in refs.items():
        code, out, _ = gh(["issue", "view", str(n), "--json", fields], a.repo)
        if code != 0:
            missing.append(n)
            continue
        item = json.loads(out)
        if item.get("state") != "OPEN" and not item.get("closedByPullRequestsReferences"):
            item["commits"] = commit_refs(a.repo, n)
        if classify(item) == "NO FIX EVIDENCE" and is_pull_request(n, a.repo):
            item["is_pr"] = True
        if classify(item) in ("NO FIX EVIDENCE", "closed, no linked change"):
            no_link += 1
        for fname, word in stated.get(n, []):
            if word != item.get("state"):
                mismatches.append((n, fname, word, item.get("state")))
        titles.append(item.get("title") or "")
        if item.get("state") != "OPEN" and item.get("comments"):
            lastwords.append((n, last_word(item)))
        print(row(item, files))
        if a.digest:
            batch.append(digest_text(item))
            if sum(len(x) for x in batch) > 60000:
                flush()
    if a.digest:
        flush()
        print("\n{} digest file(s) written to {}".format(batches, a.digest))
    if lastwords:
        print("\n## Last comment on each closed item (what was said after it closed)\n")
        for n, w in lastwords:
            print("- #{} {}".format(n, w))
    if missing:
        print("\nNot found in the tracker: " + ", ".join("#%d" % n for n in missing))

    related = [w + " in:title" for w in title_words(titles, a.related)] if a.related else []
    known = label_names(a.repo) if a.label else []
    for lb in a.label:
        if known and lb not in known:
            print("\nLabel \"{}\" does not exist in this tracker. Labels that do: {}.".format(lb, ", ".join(known[:40])))
    searches = [("topic", ["--search", w], w) for w in a.search + related] + [("label", ["--label", lb], lb) for lb in a.label]
    for kind, flag, words in searches:
        code, out, _ = gh(["issue", "list", "--state", "all", "--limit", "200"] + flag + ["--json", FIELDS], a.repo)
        found = [i for i in (json.loads(out) if code == 0 else []) if i["number"] not in refs]
        search_unnamed += len(found)
        print("\n## {} search: {} ({} item(s) the documents do not name)\n".format("Label" if kind == "label" else "Topic", words, len(found)))
        if found:
            print("| Item | State | Closed | Comments | Linked changes | Evidence | Title (named in) |")
            print("|---|---|---|---|---|---|---|")
        for i in sorted(found, key=lambda x: x["number"])[:SEARCH_SHOWN]:
            print(row(i, []))
        if len(found) > SEARCH_SHOWN:
            print("\n{} more not shown; narrow the words.".format(len(found) - SEARCH_SHOWN))

    if a.since:
        print("\n## Updated since {}\n".format(a.since))
        code, out, err = gh(["issue", "list", "--state", "all", "--limit", "1000", "--search",
                             "updated:>=" + a.since, "--json", "number,title,state,updatedAt"], a.repo)
        items = json.loads(out) if code == 0 else []
        new = [i for i in items if i["number"] not in refs]
        updated_unnamed = len(new)
        print("{} item(s) updated; {} not named in the documents:\n".format(len(items), len(new)))
        for i in new:
            print("- #{} {} ({}, {})".format(i["number"], i["title"][:90], i["state"], i["updatedAt"][:10]))
        if len(items) >= 1000:
            print("\nLIMIT REACHED: 1000 items returned; narrow --since.")
        print("\n## Changes merged since {}\n".format(a.since))
        code, out, err = gh(["pr", "list", "--state", "merged", "--limit", "500", "--search",
                             "merged:>=" + a.since, "--json", "number,title,mergedAt,baseRefName,body"], a.repo)
        merged = json.loads(out) if code == 0 else []
        merged_count = len(merged)
        for p in merged:
            print("- change #{} into {} on {}: {}".format(p["number"], p["baseRefName"], p["mergedAt"][:10], p["title"][:90]))
        print("\n## Change notes: what the merged changes say shipped\n")
        shown = 0
        for p in merged:
            notes = change_notes(p.get("body"))
            if notes and shown < 60:
                shown += 1
                print("- change #{} into {}:".format(p["number"], p["baseRefName"]))
                for line in notes:
                    print("    " + line)
    if mismatches:
        print("\n## Status mismatches: the document states one status, the tracker shows another\n")
        print("| Item | Document | Document says | Tracker says |\n|---|---|---|---|")
        for n, fname, word, state in sorted(set(mismatches)):
            print("| #{} | {} | {} | {} |".format(n, fname, word, state))
    print("\nSCAN " + json.dumps({"named": len(refs), "done_no_link": no_link, "status_mismatch": len({m[0] for m in mismatches}),
                                  "search_unnamed": search_unnamed, "updated_unnamed": updated_unnamed, "merged_since": merged_count}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
