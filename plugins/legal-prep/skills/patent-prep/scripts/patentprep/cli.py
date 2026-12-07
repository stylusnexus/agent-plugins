"""patent-prep command line. Logs source IDs and status only."""
import argparse, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from . import docx, filing, interview, record, research, sources


def _load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _matter_file(matter, name):
    return sources.resolve(matter, name)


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


def _note(rec):
    blocks = [("title", f"Counsel Update: {rec['title']}"), ("p", f"Matter {rec['matter_id']}. Draft for counsel."),
              ("p", f"Decision we are asking for: {rec['decision']}"), ("h", "Priority questions")]
    for n, q in enumerate(sorted(rec["questions"], key=lambda q: q.get("priority", 99)), 1):
        gap = f" Missing: {q['missing']}" if q.get("missing") else ""
        blocks.append(("p", f"{n}. {q['decision']}{gap} (Evidence: {', '.join(q['evidence'])})"))
    blocks.append(("p", "Row IDs refer to the Evidence Table. Counsel owns inventorship, ownership, patentability and filing decisions."))
    return blocks


def _where(r):
    return " ".join(x for x in (r.get("source"), r.get("locator")) if x) or "no source"


def _table(rec):
    blocks = [("title", f"Evidence Table: {rec['title']}")]
    sections = [
        ("Evidence", "evidence", [("Statement", "statement"), ("Mechanism", "mechanism"), ("Version or date", "version")]),
        ("Exposure and version events", "exposure", [("Event", "event"), ("Date or range", "date"), ("What was exposed", "content"),
                                                    ("Audience and terms", "audience"), ("Missing facts", "missing")]),
        ("Contributions", "contributions", [("Evidence of", "kind"), ("Element", "element"), ("Reported human contribution", "human"),
                                           ("AI assistance", "ai"), ("Gaps", "missing")]),
        ("Technical differences", "differences", [("Closest approach", "baseline"), ("Changed mechanism", "change"),
                                                 ("Observed effect", "effect"), ("Unresolved", "missing")]),
    ]
    for heading, key, cols in sections:
        if not rec.get(key):
            continue
        head = ["ID"] + [c for c, _ in cols] + ["Status", "Source"]
        rows = [[r["id"]] + [r.get(k) or "Not found" for _, k in cols]
                + [r["status"] + (f" with {', '.join(r['conflicts_with'])}" if r.get("conflicts_with") else ""), _where(r)]
                for r in rec[key]]
        blocks += [("h", heading), ("table", [head] + rows)]
    answers = interview.summary(rec)
    if answers:
        blocks += [("h", "Inventor interview"), ("table", [["Topic", "Answer", "Status"]] + [[a["key"], a["answer"], a["status"]] for a in answers])]
    blocks += [("h", "Sources"), ("table", [["ID", "Path", "Read status", "SHA-256 (first 12)"]]
               + [[s["id"], s["path"], f"{s['status']} {s.get('reason', '')}".strip(), s.get("sha256", "")[:12]] for s in rec["sources"]])]
    return blocks


def render(matter, out):
    rec = _load(_matter_file(matter, "matter.json"))
    errs = record.validate(rec, matter)
    if errs:
        raise SystemExit("Record is not valid. Nothing written.\n" + "\n".join(errs))
    out = Path(out)
    note, table = _note(rec), _table(rec)  # build both before writing either
    return [_emit(out, "Counsel Update", note), _emit(out, "Evidence Table", table)]


def main(argv=None):
    ap = argparse.ArgumentParser(prog="patent-prep")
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
    add("leads", "runs", "approvals", "out")
    for name in ("approve-query", "search"):
        p = add(name, "approvals", "destination", "query")
        p.add_argument("--private", action="append", required=True, help="private term, repeatable; 'none' if there are none")
        if name == "approve-query":
            p.add_argument("--operator", required=True)
        else:
            p.add_argument("--runs", required=True)
    add("approve-files", "matter")
    add("filing", "matter").add_argument("--out")
    a = ap.parse_args(argv)

    if a.cmd == "inventory":
        print(json.dumps(sources.inventory(a.matter, a.files), indent=2))
    elif a.cmd == "validate":
        errs = record.validate(_load(_matter_file(a.matter, "matter.json")), a.matter)
        print("\n".join(errs) or "valid")
        return 1 if errs else 0
    elif a.cmd == "next-question":
        q = interview.next_question(_load(_matter_file(a.matter, "matter.json")))
        print(q["question"] if q else "Interview complete.")
    elif a.cmd == "render":
        paths = render(a.matter, a.out)
        for p in paths:
            print(p)
        fits = one_page(paths[0])
        if not fits:
            print("WARNING: counsel update is longer than one page. Shorten it." if fits is False
                  else "WARNING: one-page limit not checked. Open the counsel update and check it.")
    elif a.cmd in ("approve-query", "search"):
        path = Path(a.approvals)
        approvals = _load(path) if path.exists() else []
        private = [t for t in a.private if t != "none"]
        try:
            if a.cmd == "approve-query":
                research.screen(a.query, private)
                research.confirm(a.destination, a.query, research.terminal)
                approvals.append(research.approval(a.destination, a.query, a.operator))
                path.write_text(json.dumps(approvals, indent=2))
                print("approved")
            else:
                research.confirm(a.destination, a.query, research.terminal)
                print(research.run(a.destination, a.query, approvals, private))
                research.record_run(a.runs, a.destination, a.query, approvals)
        except research.Denied as e:
            raise SystemExit(f"Denied: {e}")
    elif a.cmd == "leads":
        runs, approvals = _load(a.runs), _load(a.approvals)
        if not all(research.approved(r, approvals) for r in runs):
            raise SystemExit("Denied: a run in this file has no matching approval. Nothing written.")
        blocks = [("title", "Prior Art Leads")]
        for r in runs:
            get = lambda k: r.get(k) or "Not found"
            blocks += [("h", f"{get('destination')} {get('date')}: {get('query')}"),
                       ("p", f"Operator: {get('operator')}. Coverage: {get('coverage')}."),
                       ("p", f"Run status: {get('status')}. {research.conclusion(r)}")]
            if r.get("leads"):
                blocks.append(("table", [["Publication", "Date", "Passage", "Element", "Question", "Checked"]] + [
                    [x.get(k) or "Not found" for k in ("publication", "date", "passage", "element", "question")]
                    + ["verified" if x.get("verified") else "not verified"] for x in r["leads"]]))
        print(_emit(Path(a.out), "Prior Art Leads", blocks))
    else:
        path = _matter_file(a.matter, "filing.json")
        f = _load(path)
        if a.cmd == "approve-files":
            try:
                filing.approve(f, a.matter)
            except (OSError, ValueError, KeyError, TypeError) as e:
                raise SystemExit(f"Not approved: {e}")
            path.write_text(json.dumps(f, indent=2))
            print(f"approved {len(f['manifest'])} files")
            return 0
        findings, state, next_step = filing.check(f, a.matter), filing.state(f, a.matter), filing.follow_on(f, a.matter)
        print(f"state: {state}")
        print("\n".join(findings) or "no findings")
        if a.out:
            blocks = [("title", f"Filing Checklist: {f.get('title', 'Not found')}"), ("p", f"State: {state}"), ("h", "Open items")]
            blocks += [("p", x) for x in findings] or [("p", "No findings.")]
            blocks += [("h", "Approved files"), ("table", [["File", "Role", "Pages", "SHA-256 (first 12)"]] + [
                [m["path"], m["role"], m["pages"], m["sha256"][:12]] for m in f.get("manifest", [])])]
            if next_step:
                blocks += [("h", "After filing")] + [("p", f"{k.replace('_', ' ')}: {v}") for k, v in next_step.items()]
            blocks += [("p", "The filer completes portal fields, signs, pays, submits and saves the receipt: https://patentcenter.uspto.gov")]
            print(_emit(Path(a.out), "Filing Checklist", blocks))
    return 0


if __name__ == "__main__":
    sys.exit(main())
