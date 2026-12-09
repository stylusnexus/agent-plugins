"""trademark-prep command line. Logs source IDs and status only."""
import argparse, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from . import conflicts, docx, filing, interview, record, research, sources


def _load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _optional(matter, name, default):
    path = sources.resolve(matter, name)
    return _load(path) if path.is_file() else default


def one_page(path):
    """True or False, or None when LibreOffice and pdfinfo are not available to check."""
    if not (shutil.which("soffice") and shutil.which("pdfinfo")):
        return None
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, str(path)], capture_output=True)
        pdf = Path(tmp) / (path.stem + ".pdf")
        info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout if pdf.exists() else ""
    m = re.search(r"Pages:\s+(\d+)", info)
    return int(m.group(1)) == 1 if m else None


def _next_number(out):
    used = [int(m.group(1)) for p in out.iterdir() if (m := re.match(r"(\d+) ", p.name))]
    return max(used, default=0) + 1


def _emit(out, name, blocks):
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{_next_number(out):02d} {name}.docx"
    docx.write(path, blocks)
    return path


def _where(r):
    return " ".join(x for x in (r.get("source"), r.get("locator"), r.get("url") and f"{r['url']} fetched {r.get('fetched')}") if x) or "no source"


def _note(rec, runs, items):
    m = rec["mark"]
    hits = [h for r in runs for h in r.get("hits", [])]
    blocks = [("title", f"Counsel Update: {m['text']}"),
              ("p", f"Matter {rec['matter_id']}. Draft for counsel. Owner: {m['owner']['name']}."),
              ("p", f"Goods and services: " + "; ".join(f"{g['description']} (class {', '.join(str(c) for c in g['classes'])})" for g in rec["goods"])),
              ("p", f"Decision we are asking for: {rec['decision']}"),
              ("p", f"Search so far: {len(hits)} similar marks recorded, {sum(h['origin'] == 'memory' for h in hits)} of them UNVERIFIED. "
                    "This search cannot show that the mark is clear."),
              ("h", "Priority questions")]
    for n, q in enumerate(sorted(rec["questions"], key=lambda q: q.get("priority", 99)), 1):
        gap = f" Missing: {q['missing']}" if q.get("missing") else ""
        blocks.append(("p", f"{n}. {q['decision']}{gap} (Evidence: {', '.join(q['evidence'])})"))
    if items:
        blocks.append(("h", "Closest marks to read first"))
        hmap = {h["id"]: h for r in runs for h in r.get("hits", [])}
        blocks += [("p", f"{c['id']} {hmap[c['hit']]['mark']}: {c['question']}") for c in conflicts.ranked(items)[:3]]
    blocks.append(("p", "Row IDs refer to the Evidence Table. Counsel owns every legal reading, the classes, the filing basis and the filing."))
    return blocks


def _table(rec):
    blocks = [("title", f"Evidence Table: {rec['mark']['text']}"), ("h", "Goods and services"),
              ("table", [["ID", "In plain words", "Nice classes", "Label", "Source"]] + [
                  [g["id"], g["description"], ", ".join(str(c) for c in g["classes"]), record.LABELS.get(g.get("label"), "Not found"), _where(g)]
                  for g in rec["goods"]]),
              ("h", "Evidence"),
              ("table", [["ID", "Kind", "Statement", "Date", "Label", "Source"]] + [
                  [r["id"], record.KINDS[r["kind"]], "Not found" if r.get("gap") else r["statement"], r.get("date") or "Not found",
                   "Gap" if r.get("gap") else record.LABELS[r["label"]], _where(r)] for r in rec["evidence"]])]
    answers = interview.summary(rec)
    if answers:
        blocks += [("h", "Owner interview"), ("table", [["Topic", "Answer", "Label"]] + [[a["key"], a["answer"], record.LABELS[a["status"]]] for a in answers])]
    blocks += [("h", "Sources"), ("table", [["ID", "Path", "Read status", "SHA-256 (first 12)"]]
               + [[s["id"], s["path"], f"{s['status']} {s.get('reason', '')}".strip(), s.get("sha256", "")[:12]] for s in rec["sources"]])]
    return blocks


def _problems(matter, rec):
    errs = record.validate(rec, matter)
    runs, approvals, items = (_optional(matter, n, []) for n in ("runs.json", "approvals.json", "conflicts.json"))
    return errs + research.check_runs(runs, approvals) + conflicts.validate(items, runs), runs, items


def render(matter, out):
    rec = _load(sources.resolve(matter, "matter.json"))
    errs, runs, items = _problems(matter, rec)
    if errs:
        raise SystemExit("Record is not valid. Nothing written.\n" + "\n".join(errs))
    out = Path(out)
    files = {"Counsel Update": _note(rec, runs, items), "Evidence Table": _table(rec)}
    if items:
        files["Conflict Table"] = [("title", f"Conflict Table: {rec['mark']['text']}"),
                                   ("p", "Marks are ordered by sound, look, meaning and how close the goods are. The order shows what to read first. It is not a finding. Each row is a question for counsel."),
                                   ("table", conflicts.table(items, runs))]
    return [_emit(out, name, blocks) for name, blocks in files.items()]  # all built before the first write


def report(runs, approvals=(), rec_title="Trademark search"):
    blocks = [("title", "Search Report"),
              ("p", "Only pages that were fetched are listed with a URL and a date. Anything else is UNVERIFIED. This search cannot show that a mark is clear.")]
    for r in runs:
        blocks += [("h", f"{r['destination']} {r['date']}: {r['query']}"), ("p", f"Approved by {research.operator_for(r, approvals)}.")]
        if r.get("no_hits"):
            blocks.append(("p", f"No similar marks in what was fetched: {r['url']} (fetched {r['fetched']}). This does not show the mark is clear."))
        if r.get("hits"):
            blocks.append(("table", [["ID", "Mark", "Owner", "Status", "Classes", "Goods", "Source"]] + [
                [h["id"], h["mark"], h.get("owner") or "Not found", h["status"], ", ".join(str(c) for c in h.get("classes", [])) or "Not found",
                 h.get("goods") or "Not found", research.hit_label(h)] for h in r["hits"]]))
    return blocks


def main(argv=None):
    ap = argparse.ArgumentParser(prog="trademark-prep")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, *args):
        p = sub.add_parser(name)
        for a in args:
            p.add_argument(a)
        return p

    add("inventory", "matter").add_argument("files", nargs="+")
    add("validate", "matter")
    add("next-question", "matter")
    add("render", "matter", "out")
    add("hits", "matter", "out")
    add("is-approved", "approvals", "destination", "query")
    p = add("approve-query", "approvals", "destination", "query")
    p.add_argument("--private", action="append", required=True, help="private term, repeatable; 'none' if there are none")
    p.add_argument("--operator", required=True)
    add("filing", "matter").add_argument("--out")
    a = ap.parse_args(argv)

    if a.cmd == "inventory":
        print(json.dumps(sources.inventory(a.matter, a.files), indent=2))
    elif a.cmd == "validate":
        rec = _load(sources.resolve(a.matter, "matter.json"))
        errs = _problems(a.matter, rec)[0]
        print("\n".join(errs) or "valid")
        return 1 if errs else 0
    elif a.cmd == "next-question":
        q = interview.next_question(_load(sources.resolve(a.matter, "matter.json")))
        print(q["question"] if q else "Interview complete.")
    elif a.cmd == "render":
        paths = render(a.matter, a.out)
        for p in paths:
            print(p)
        fits = one_page(paths[0])
        if not fits:
            print("WARNING: counsel update is longer than one page. Shorten it." if fits is False
                  else "WARNING: one-page limit not checked. Open the counsel update and check it.")
    elif a.cmd == "hits":
        runs, approvals = _optional(a.matter, "runs.json", []), _optional(a.matter, "approvals.json", [])
        errs = research.check_runs(runs, approvals)
        if errs or not runs:
            raise SystemExit("Search report not written.\n" + ("\n".join(errs) or "no runs recorded"))
        print(_emit(Path(a.out), "Search Report", report(runs, approvals)))
    elif a.cmd == "is-approved":
        path = Path(a.approvals)
        ok = path.exists() and research.is_approved(a.destination, a.query, _load(path))
        print("approved" if ok else "not approved")
        return 0 if ok else 1
    elif a.cmd == "approve-query":
        path = Path(a.approvals)
        approvals = _load(path) if path.exists() else []
        try:
            research.screen(a.query, [t for t in a.private if t != "none"])
            research.confirm(a.destination, a.query, research.terminal)
        except research.Denied as e:
            raise SystemExit(f"Denied: {e}")
        approvals.append(research.approval(a.destination, a.query, a.operator))
        path.write_text(json.dumps(approvals, indent=2))
        print("approved")
    else:
        rec = _load(sources.resolve(a.matter, "matter.json"))
        errs = record.validate(rec, a.matter)
        if errs:
            raise SystemExit("Record is not valid. Nothing written.\n" + "\n".join(errs))
        f = _load(sources.resolve(a.matter, "filing.json"))
        findings = filing.check(f, rec)
        print(f"state: {filing.state(f, rec)}")
        print("\n".join(findings) or "no findings")
        if a.out:
            print(_emit(Path(a.out), "Filing Checklist", filing.blocks(f, rec)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
