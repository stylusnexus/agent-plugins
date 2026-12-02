#!/usr/bin/env python3
"""Build the whole counsel package: the two briefs first, then the full-detail files, then the cover.

Usage:
    build_package.py DATA.json OUTDIR [--work WORKFOLDER] [--html]

Order of work:
    1. Tier 1: 01 Counsel Brief, 02 Founders Summary as .docx and .pdf (build_docs.py; the PDF is
       made from the .docx with LibreOffice, and skipped with a warning if LibreOffice is missing).
       --html adds the old HTML copy of the founders page.
    2. Gate: runs `run_state.py WORKFOLDER gate`. If it fails, nothing else is built.
       Without --work the gate is skipped and the cover says so.
    3. Tier 2: 10 Full Questions, 11 Suggested Drafts, 12a.. Research Notes,
       13 Status Update, 14 Partner Summary, 15 Sources and Checks Log.
    4. 00 Cover and Index, last, because it reads the other files' word counts.

Everything lands in OUTDIR/"Counsel Package <business> <date>"/ with a manifest.json.
Every file is marked with one of four provenance words: FACT, OWNER SAYS, AI RESEARCH, AI DRAFT.
Fields the data file leaves out are written as "Not found." with a printed warning. The script
never invents counsel details, a budget, privilege wording beyond the clearly marked draft, or a
legal reading. Standard library only.
"""
import json
import math
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_docs as bd  # noqa: E402

KEY = [("FACT", "checked by a person or script, with date and method"),
       ("OWNER SAYS", "told to us, not checked"),
       ("AI RESEARCH", "sourced reading by an AI, not a lawyer's reading"),
       ("AI DRAFT", "wording an AI suggested; not approved until marked APPROVED")]
PRIVILEGE_DRAFT = ('Confidential. Prepared by the company to get legal advice from its lawyer. '
                   'Whether any privilege applies is for counsel to decide.')
TARGET_PAGES = {"01": 10, "02": 1, "10": 25, "11": 15, "12": 6, "13": 2, "14": 6, "15": 4}
WORDS_PER_PAGE = 450
MAX_FILES = 12


def missing(v, where):
    if v in (None, "", []):
        bd.warnings.append("{}: missing, wrote 'Not found.'".format(where))
        return "Not found."
    return "; ".join(v) if isinstance(v, list) else str(v)


def docx_words(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    return len(re.findall(r"\w+", " ".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", xml))))


def banner(label, biz, matter, d, lawyer):
    """Header block every tier-2 file starts with: dominant label plus one line of counsel details."""
    x = bd.para(bd.run("[{}]".format(label), bold=True) + bd.run("  " + dict(KEY)[label]), "Notice")
    x += bd.para(bd.run("{}  |  {}  |  {}  |  {}".format(biz, matter or "matter not given", d, lawyer or "lawyer not given"), size=9))
    x += bd.para(bd.run(bd.NOT_ADVICE, italic=True, size=9))
    return x


def doc(title, label, ctx, body):
    return (bd.para(bd.run(title), "Title") + banner(label, ctx["biz"], ctx["matter"], ctx["date"], ctx["lawyer"]) + body)


def save(folder, name, body, ctx, landscape=False):
    p = folder / name
    bd.write_docx(p, body, name[:-5], "{} | {} | AI-assisted preparation, not legal advice.".format(ctx["biz"], ctx["date"]), landscape)
    return p


def ctx_of(data):
    co = data.get("counsel") or {}
    lawyer = co.get("lawyer") or ""
    return {"biz": bd.need(data, "business", "Not found.", "data"), "date": data.get("prepared") or date.today().isoformat(),
            "matter": co.get("matter") or "", "lawyer": lawyer.split(",")[0] if lawyer else "", "co": co}


def questions(data):
    return sorted(data.get("questions", []), key=bd.order_key)


# ------------------------------------------------------------------ tier 2
def build_full_questions(data, folder, ctx):
    body = ""
    for q in questions(data):
        qid = q.get("id", "Q?")
        pv = bd.prov_of(q, qid, (q.get("live") or {}).get("label"))
        body += bd.para(bd.run("{}  {}  [{}]".format(qid, q.get("question", "Not found."), pv or "UNLABELED")), "Heading2")
        body += bd.para(bd.run("{} | {} | topic: {}".format(q.get("tag", "no tag"), q.get("plan", "no plan"), q.get("topic", "Other")), bold=True))
        for head, key in (("Background", "background"), ("Open sub-questions", "sub_questions"), ("Decisions made", "decisions"), ("Update notes", "update_notes")):
            body += bd.para(bd.run(head), "Heading3")
            v = q.get(key)
            if not v:
                bd.warnings.append("{} {}: missing, wrote 'None.'".format(qid, key)) if key in ("background", "update_notes") else None
            for ln in bd.lines(v, "None."):
                body += bd.bullet(ln) if key in ("sub_questions", "decisions") else bd.para(bd.run(ln))
        body += bd.para(bd.run("Live or not live"), "Heading3")
        live = q.get("live") or {}
        body += bd.para(bd.run("{} | {} | {}".format(live.get("label", "NOT FOUND"), live.get("checked", "no check date"), live.get("source", "no source")), bold=True))
        if live.get("text"):
            body += bd.para(bd.run(live["text"]))
        body += bd.para(bd.run("Issues"), "Heading3")
        iss = bd.issues_cell(q)
        for ln in (iss if isinstance(iss, list) else [iss]):
            body += bd.bullet(ln)
    return save(folder, "10 Full Questions.docx", doc("Full Questions", "FACT", ctx, body or bd.para(bd.run("None."))), ctx)


def build_drafts(data, folder, ctx):
    body = ""
    drafts = data.get("drafts") or []
    for d in drafts:
        status = d.get("status", "DRAFT")
        if status not in ("DRAFT", "APPROVED", "PUBLISHED"):
            bd.warnings.append("{}: draft status {!r} is not DRAFT, APPROVED or PUBLISHED; wrote DRAFT".format(d.get("id", "?"), status))
            status = "DRAFT"
        body += bd.para(bd.run("{}  for {}  |  status: {}".format(d.get("id", "D?"), d.get("qid", "no question"), status)), "Heading3")
        body += bd.para(bd.run("[AI DRAFT] ", bold=True) + bd.run(d.get("text", "Not found.")))
        body += bd.para(bd.run("Source: {}".format(d.get("source", "Not found.")), size=9))
    if not drafts:
        body += bd.para(bd.run("No suggested wording was prepared."))
    rl = data.get("redline") or []
    if rl:
        body += bd.para(bd.run("Stale statements (same table as the brief)"), "Heading2")
        body += bd.table(["ID", "Where", "Old wording", "New wording", "Source and date"],
                         [[r.get("id", "R?"), r.get("where", "Not found."),
                           ("raw", bd.run(r.get("old", ""), strike=True, color="8A1C14")),
                           ("raw", bd.run(r.get("new", ""), underline=True, color="0B5D2A")),
                           "{} ({})".format(r.get("source", "no source"), r.get("date", "no date"))] for r in rl], [700, 2200, 4400, 4400, 2700])
    return save(folder, "11 Suggested Drafts.docx", doc("Suggested Drafts", "AI DRAFT", ctx, body), ctx, landscape=bool(rl))


def build_research(data, folder, ctx):
    made = []
    for i, r in enumerate(data.get("research") or []):
        letter = "abcdefghijklmnopqrstuvwxyz"[i % 26]
        topic = r.get("topic", "topic not given")
        body = bd.para(bd.run("Topic: {}  |  questions: {}  |  verdict: {}".format(topic, ", ".join(r.get("question_ids", [])) or "none", r.get("verdict", "Not found.")), bold=True))
        body += bd.para(bd.run("Checked: {}".format(r.get("checked", "Not found.")), size=9))
        f = r.get("file")
        text = Path(f).read_text(encoding="utf-8") if f and Path(f).is_file() else None
        if text is None:
            bd.warnings.append("research {}: note file {!r} not found, wrote 'Not found.'".format(letter, f))
            body += bd.para(bd.run("Not found."))
        else:
            for blk in re.split(r"\n\s*\n", text.strip()):
                blk = blk.strip()
                if blk.startswith("#"):
                    body += bd.para(bd.run(blk.lstrip("# ").strip()), "Heading2")
                else:
                    body += bd.para(bd.run(" ".join(blk.split())))
        body += bd.para(bd.run("Sources"), "Heading2")
        for s in r.get("sources") or []:
            body += bd.bullet(s)
        if not r.get("sources"):
            bd.warnings.append("research {}: no sources listed".format(letter))
            body += bd.bullet("Not found.")
        name = "12{} Research - {}.docx".format(letter, re.sub(r"[^A-Za-z0-9 -]", "", topic)[:40].strip())
        made.append(save(folder, name, doc("Research Notes: " + topic, "AI RESEARCH", ctx, body), ctx))
    return made


def build_status(data, folder, ctx):
    rows = []
    for q in questions(data):
        live = q.get("live") or {}
        iss = bd.issues_cell(q)
        rows.append([q.get("id", "Q?"), q.get("question", "Not found."), live.get("label", "NOT FOUND"), live.get("checked", "no check date"),
                     "; ".join(iss) if isinstance(iss, list) else iss])
    body = bd.table(["Q", "Question", "Live label", "Checked", "Issues and status"], rows or [["", "None.", "", "", ""]], [700, 5200, 2600, 1600, 4300])
    return save(folder, "13 Status Update.docx", doc("Status Update", "FACT", ctx, body), ctx, landscape=True)


def build_partner(data, folder, ctx):
    summ = data.get("topic_summaries") or {}
    qs = questions(data)
    topics = []
    for q in qs:
        t = q.get("topic") or "Other"
        if t not in topics:
            topics.append(t)
    body = ""
    for t in topics:
        group = [q for q in qs if (q.get("topic") or "Other") == t]
        body += bd.para(bd.run("{} ({} question{})".format(t, len(group), "" if len(group) == 1 else "s")), "Heading2")
        if t in summ:
            body += bd.para(bd.run("[AI RESEARCH] ", bold=True) + bd.run(summ[t]))
        else:
            bd.warnings.append("topic_summaries: no paragraph for {!r}, wrote 'Not found.'".format(t))
            body += bd.para(bd.run("Not found."))
        for q in group:
            body += bd.bullet("{} {} ({})".format(q.get("id", "Q?"), q.get("question", ""), q.get("plan", "no plan")))
    return save(folder, "14 Partner Summary.docx", doc("Partner Summary", "AI RESEARCH", ctx, body or bd.para(bd.run("None."))), ctx)


def build_log(data, folder, ctx):
    nv = data.get("not_verified") or {}
    cov = data.get("coverage") or {}
    body = bd.para(bd.run("Checks that ran and did not run"), "Heading2")
    for ln in bd.lines(data.get("checks_block"), "Not found."):
        body += bd.para(bd.run(ln))
    body += bd.para(bd.run("Could not verify"), "Heading2")
    body += bd.bullet("NOT FOUND cells: {}".format(nv.get("not_found", 0)))
    body += bd.bullet("REPORTED only cells: {}".format(nv.get("reported", 0)))
    body += bd.bullet("Checks not run: {}".format(nv.get("checks_not_run", "see block")))
    body += bd.para(bd.run("Standard topics"), "Heading2")
    body += bd.table(["State", "Topics"], [["Raised in the documents", ", ".join(cov.get("raised", [])) or "None."],
                                           ["Checked free", ", ".join(cov.get("checked", [])) or "None."],
                                           ["Not raised in the documents", ", ".join(cov.get("not_raised", [])) or "None."]], [4200, 10200])
    body += bd.para(bd.run("Not found or not verified"), "Heading2")
    for ln in bd.lines(data.get("not_found_list"), "None."):
        body += bd.bullet(ln)
    body += bd.para(bd.run("Reading log"), "Heading2")
    for ln in bd.lines(data.get("reading_log"), "Not found."):
        body += bd.para(bd.run(ln))
    return save(folder, "15 Sources and Checks Log.docx", doc("Sources and Checks Log", "FACT", ctx, body), ctx, landscape=True)


# ------------------------------------------------------------------ cover
KNOWN_NAME = re.compile(r"^(0[012]|1[0-5][a-z]?) .+\.(docx|pdf|html)$|^manifest\.json$")


def to_pdf(docx_path):
    """Convert a .docx to a PDF beside it with LibreOffice. Returns the PDF path, or None with a warning."""
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe:
        bd.warnings.append("LibreOffice not found: no PDF of the founders summary; send the .docx")
        return None
    res = subprocess.run([exe, "--headless", "--convert-to", "pdf", "--outdir", str(docx_path.parent), str(docx_path)], capture_output=True, text=True)
    pdf = docx_path.with_suffix(".pdf")
    if res.returncode != 0 or not pdf.exists():
        bd.warnings.append("PDF conversion failed for {}; send the .docx".format(docx_path.name))
        return None
    return pdf


def unknown_names(folder):
    """Names in the package folder that are not part of the layout; owner-only notes must not sit here."""
    return sorted(p.name for p in folder.iterdir() if p.is_file() and not KNOWN_NAME.match(p.name))


def read_time(words):
    return max(5, int(math.ceil(words / 200.0 / 5.0)) * 5)


DOMINANT = {"01": "FACT, OWNER SAYS", "02": "OWNER SAYS", "10": "FACT, OWNER SAYS", "11": "AI DRAFT", "12": "AI RESEARCH",
            "13": "FACT", "14": "AI RESEARCH", "15": "FACT"}
JOB = {"01": "Questions by topic; ASK TODAY rows first", "02": "Plain-words page: what the owners were told", "10": "Full wording and background",
       "11": "Wording to mark up", "12": "Sourced notes, one topic", "13": "Tracker status; what is live", "14": "Plain guide by topic",
       "15": "Checks that ran and did not run"}


def build_cover(data, folder, ctx, files, gate_note):
    co = ctx["co"]
    body = bd.para(bd.run("{}: COUNSEL PACKAGE, prepared {}".format(ctx["biz"].upper(), ctx["date"])), "Heading1")
    body += bd.para(bd.run("CONFIDENTIAL: for the company's lawyer and the owners only. " + bd.NOT_ADVICE, italic=True), space_after=20)
    rows = []
    for label, key in (("Conflict check", "conflict"), ("Lawyer", "lawyer"), ("Contact", "contact"), ("Meeting", "meeting"), ("Matter", "matter"),
                       ("Scope", "scope"), ("Budget", "budget"), ("Owners want", "outcome"), ("Owners bring", "bring")):
        v = missing(co.get(key), "counsel.{}".format(key))
        tag = "[OWNER SAYS] " if key in ("budget", "outcome") and v != "Not found." else ""
        rows.append([label, tag + v])
    body += bd.table(["Item", "Detail"], rows, [2400, 8000])
    body += bd.para(bd.run("Privilege marking"), "Heading2")
    body += bd.para(bd.run("[AI DRAFT] ", bold=True) + bd.run("Wording for counsel to accept or reject: \"{}\"".format(PRIVILEGE_DRAFT)))
    body += bd.para(bd.run("Not an assertion that anything is privileged. Counsel decides the legend, and whether the candid items in these files go out as they are.", italic=True, size=9), space_after=0)
    body += bd.para(bd.run("What is attached, in reading order"), "Heading2")
    idx = []
    for f in files:
        n = f["no"]
        shown = f["name"] if f.get("formats", ["docx"]) == ["docx"] else "{} and .{}".format(f["name"], " and .".join(x for x in f["formats"] if x != "docx"))
        idx.append([shown, str(f["tier"]), "{} min".format(f["read"]), f["label"], f["job"]])
    body += bd.table(["File", "Tier", "Read", "Label", "Job"], idx, [3500, 500, 800, 1800, 3500])
    t1 = sum(f["read"] for f in files if f["tier"] == 1)
    body += bd.para(bd.run("Start: read 00, 01, 02 (about {} minutes). Everything else is reference.".format(t1), bold=True))
    for w, m in KEY:
        body += bd.para(bd.run("[{}] ".format(w), bold=True, size=9) + bd.run(m, size=9), space_after=0)
    body += bd.para(bd.run("Checks gate: {}".format(gate_note), size=9))
    return save(folder, "00 Cover and Index.docx", body, ctx)


# ------------------------------------------------------------------ main
def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    work = None
    html_page = "--html" in argv
    argv = [a for a in argv if a != "--html"]
    if "--work" in argv:
        i = argv.index("--work")
        work = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) != 2:
        print(__doc__)
        return 2
    data = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    ctx = ctx_of(data)
    safe_biz = re.sub(r"[^A-Za-z0-9 &.-]", "", ctx["biz"]).strip() or "Business"
    folder = Path(argv[1]) / "Counsel Package {} {}".format(safe_biz, ctx["date"])
    folder.mkdir(parents=True, exist_ok=True)
    stale = {p.name for p in folder.iterdir() if p.is_file()}
    built, tmp = [], folder / ".tmp"
    tmp.mkdir(exist_ok=True)

    def tier1():
        brief = bd.build_brief(data, tmp)
        docx, html = bd.build_founders(data, tmp, html_page)
        pairs = [(brief, "01 Counsel Brief.docx"), (docx, "02 Founders Summary.docx")] + ([(html, "02 Founders Summary.html")] if html else [])
        for src, dst in pairs:
            (folder / dst).write_bytes((tmp / src).read_bytes())
            (tmp / src).unlink()
            built.append(folder / dst)
        tmp.rmdir()
        pdf = to_pdf(folder / "02 Founders Summary.docx")
        if pdf:
            built.append(pdf)

    tier1()
    gate_note = "not run (no --work folder given)"
    if work:
        res = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "run_state.py"), work, "gate"], capture_output=True, text=True)
        if res.returncode != 0:
            print("GATE FAILED: tier 1 is built, but tier 2 and the cover are not. Answer the open checks, then run again.")
            print(res.stdout.strip() or res.stderr.strip())
            for w in dict.fromkeys(bd.warnings):
                print("WARNING:", w)
            return 1
        gate_note = "passed on {}".format(date.today().isoformat())
    else:
        bd.warnings.append("gate not run: pass --work WORKFOLDER so the cover can say the checks gate passed")
    built += [build_full_questions(data, folder, ctx), build_drafts(data, folder, ctx)]
    built += build_research(data, folder, ctx)
    built += [build_status(data, folder, ctx), build_partner(data, folder, ctx), build_log(data, folder, ctx)]

    files = []
    for p in sorted(built, key=lambda x: x.name):
        if p.suffix != ".docx":
            continue
        no = p.name[:2]
        words = docx_words(p)
        label = DOMINANT.get(no, "FACT")
        pages = max(1, math.ceil(words / WORDS_PER_PAGE))
        if no in TARGET_PAGES and pages > TARGET_PAGES[no]:
            bd.warnings.append("{}: about {} pages, over the {}-page target; split it by topic".format(p.name, pages, TARGET_PAGES[no]))
        sibs = [s.suffix[1:] for s in sorted(built) if s.stem == p.stem]
        files.append({"no": p.name[:3].strip(), "name": p.name, "formats": sibs, "tier": 1 if no in ("01", "02") else 2, "words": words,
                      "read": read_time(words), "label": label, "job": JOB.get(no, "")})
    files.insert(0, {"no": "00", "name": "00 Cover and Index.docx", "tier": 1, "words": 0, "read": 5, "label": "FACT", "job": "This page"})
    cover = build_cover(data, folder, ctx, files, gate_note)
    files[0]["words"] = docx_words(cover)
    files[0]["read"] = read_time(files[0]["words"])
    cover = build_cover(data, folder, ctx, files, gate_note)
    built.append(cover)
    if len(files) > MAX_FILES:
        bd.warnings.append("{} files; the layout allows {}. Fold small ones into appendices.".format(len(files), MAX_FILES))
    names = {p.name for p in built}
    for u in unknown_names(folder):
        bd.warnings.append("unexpected file in the package folder: {} (owner-only notes belong in the work folder; remove it before sending)".format(u))
    for s in sorted(stale - names):
        bd.warnings.append("stale file in the folder from an earlier run: {} (move it to Superseded/)".format(s))
    (folder / "manifest.json").write_text(json.dumps({"business": ctx["biz"], "prepared": ctx["date"], "gate": gate_note, "files": files}, indent=2), encoding="utf-8")
    for p in sorted(names):
        print("wrote", folder / p)
    for w in dict.fromkeys(bd.warnings):
        print("WARNING:", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
