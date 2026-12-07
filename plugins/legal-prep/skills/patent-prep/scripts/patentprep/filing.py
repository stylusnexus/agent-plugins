"""U.S. provisional handoff. Checks files and records evidence; never signs, pays, or submits."""
import json, re, shutil, subprocess
from . import sources


def _files(f, matter):
    return [(x, sources.resolve(matter, x["path"])) for x in f.get("files", [])]


def pages(path):
    if path.suffix.lower() != ".pdf" or not shutil.which("pdfinfo"):
        return "Not found"
    m = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True).stdout)
    return int(m.group(1)) if m else "Not found"


def approve(f, matter):
    """Record the file set counsel approved, with hashes."""
    f["manifest"] = [{"path": x["path"], "role": x["role"], "pages": pages(p), "sha256": sources.sha256(p)}
                     for x, p in _files(f, matter)]


def _figures(path):
    return set(re.findall(r"FIG\.?\s*(\d+)", sources.text(path), re.I))


def _matter_id(matter):
    try:
        return json.loads(sources.resolve(matter, "matter.json").read_text()).get("matter_id")
    except (OSError, ValueError, AttributeError):
        return None


def _package(f, matter):
    try:
        return _checks(f, matter)
    except sources.Escape as e:
        return [str(e)]
    except (KeyError, TypeError, AttributeError) as e:
        return [f"filing.json is malformed ({type(e).__name__}: {e})"]


def _checks(f, matter):
    out, approved = [], {m["path"]: m["sha256"] for m in f.get("manifest", [])}
    files = _files(f, matter)
    if not f.get("matter_id") or f["matter_id"] != _matter_id(matter):
        out.append("matter_id does not match matter.json")
    if len({p for _, p in files}) != len(files):
        out.append("one file is listed under two roles")
    roles = {x["role"] for x, _ in files}
    out += [f"missing required file: {r}" for r in f.get("required_roles", []) if r not in roles]
    if not f.get("required_roles"):
        out.append("no required file list from counsel")
    described, drawn = set(), set()
    for x, path in files:
        if not path.is_file():
            out.append(f"{x['path']}: missing")
            continue
        if path.suffix.lower() not in (".pdf", ".docx"):
            out.append(f"{x['path']}: upload files must be PDF or DOCX")
        if path.suffix.lower() == ".pdf" and (not x.get("pages") or pages(path) != x["pages"]):
            out.append(f"{x['path']}: state the intended pages and match them (found {pages(path)})")
        elif path.suffix.lower() != ".pdf" and x.get("pages"):
            out.append(f"{x['path']}: pages can only be checked on a PDF")
        if approved.get(x["path"]) != sources.sha256(path):
            out.append(f"{x['path']}: not approved or changed since approval")
        try:
            figs = _figures(path)
        except Exception:
            out.append(f"{x['path']}: cannot be read")
            continue
        if x["role"] == "specification":
            described |= figs
            if " ".join(f.get("title", "").split()).casefold() not in " ".join(sources.text(path).split()).casefold():
                out.append(f"{x['path']}: matter title is not in the specification text")
            out += [f"{x['path']}: no {k} recorded" for k in ("title", "inventors") if not x.get(k)]
        if x["role"] == "drawings":
            drawn |= figs
        if "title" in x and x["title"] != f.get("title"):
            out.append(f"{x['path']}: title differs from the matter title")
        if "inventors" in x and sorted(x["inventors"]) != sorted(f.get("inventors", [])):
            out.append(f"{x['path']}: inventor names differ")
    out += [f"FIG. {n} is described but not drawn" for n in sorted(described - drawn)]
    out += [f"FIG. {n} is drawn but not described" for n in sorted(drawn - described)]
    if not f.get("coverage"):
        out.append("coverage: no technical difference is mapped to the description")
    for c in f.get("coverage", []):
        gaps = [k for k in ("description", "figure", "example") if not c.get(k)]
        if gaps:
            out.append(f"coverage: '{c.get('difference', '?')}' has no {', '.join(gaps)}")
        if c.get("figure") and not re.search(r"FIG\.?\s*\d", c["figure"], re.I):
            out.append(f"coverage: '{c.get('difference', '?')}' names no FIG. number")
        out += [f"coverage: FIG. {n} is not in any drawing" for n in re.findall(r"\d+", c.get("figure", "")) if n not in drawn]
    return out


def _submitted(f):
    sub = f.get("submitted") or {}
    return sub if isinstance(sub, dict) else {}


def _unlisted(f):
    sub = _submitted(f)
    if "acknowledged" not in sub:
        return []
    return [f"acknowledgement does not list {m['path']}" for m in f.get("manifest", []) if m["path"] not in sub["acknowledged"]]


def check(f, matter):
    out = _package(f, matter)
    if f.get("submitted") and not _submitted(f):
        out.append("filing.json is malformed: submitted must be an object")
    return out if out and "malformed" in out[-1] else out + _unlisted(f)


def _verified(f, matter):
    """Receipt or counsel confirmation for this matter, with its file on disk, and a clean approved package."""
    sub = _submitted(f)
    r = sub.get("receipt") or sub.get("counsel_confirmation")
    if not isinstance(r, dict) or not all(r.get(k) for k in ("matter_id", "application_number", "filing_date", "source")):
        return None
    date = str(r["filing_date"])
    if r["matter_id"] != f.get("matter_id") or not re.search(r"\b(19|20)\d\d\b", date) or len(re.findall(r"\d+|[A-Za-z]{3,}", date)) < 3:
        return None
    if sub.get("receipt") and "acknowledged" not in sub:
        return None
    try:
        path = sources.resolve(matter, r["source"])
        known = [x["path"] for x in f.get("manifest", [])]
        known += [s["path"] for s in json.loads(sources.resolve(matter, "matter.json").read_text()).get("sources", [])]
        if not path.is_file() or path in {sources.resolve(matter, k) for k in known}:
            return None
    except (OSError, ValueError, TypeError, KeyError):
        return None
    if not f.get("manifest") or _package(f, matter) or _unlisted(f):
        return None
    return r


def state(f, matter):
    if _verified(f, matter):
        return "filed with verified evidence"
    if f.get("submitted"):
        return "receipt pending"
    return "draft" if _package(f, matter) else "ready for filer review"


def follow_on(f, matter):
    r = _verified(f, matter)
    if not r:
        return None
    return {"filing_date": r["filing_date"], "source": r["source"],
            "note": "A U.S. provisional usually has a 12-month follow-on window. Counsel confirms the date and any foreign plan.",
            "deadline_confirmed_by_counsel": f.get("counsel_deadline", "Not found"),
            "next_decision_owner": f.get("next_owner", "Not found"),
            "check_in": f.get("check_in", "Not found")}
