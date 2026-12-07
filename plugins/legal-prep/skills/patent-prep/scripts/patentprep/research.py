"""Attended prior-art search. Takes approved queries only and never reads the matter folder."""
import datetime, hashlib, json, re, unicodedata, webbrowser
from pathlib import Path
from urllib.parse import quote

DESTINATIONS = {
    "espacenet": "https://worldwide.espacenet.com/patent/search?q={}",
    "patentscope": "https://patentscope.wipo.int/search/en/result.jsf?query=FP:({})",
}
PATHLIKE = re.compile(r"[\\/]|~|\w\.(?:md|markdown|txt|docx?|pdf|json|csv|xlsx?|odt|rtf|sql|py|tsx?|js|pages|key|png|jpe?g)\b", re.I)


class Denied(ValueError):
    pass


def _digest(dest, query):
    return hashlib.sha256(f"{dest}\0{query}".encode()).hexdigest()


def approval(dest, query, operator):
    return {"destination": dest, "query": query, "operator": operator,
            "date": datetime.date.today().isoformat(), "sha256": _digest(dest, query)}


def screen(query, private):
    if PATHLIKE.search(query):
        raise Denied("query looks like it carries a file or path")
    def squash(s):
        return "".join(c for c in unicodedata.normalize("NFKC", s).casefold() if c.isalnum())
    for term in private:
        if squash(term) and squash(term) in squash(query):
            raise Denied("query contains a private term")


def confirm(dest, query, ask):
    """A person must type 'yes' after seeing exactly what would be sent."""
    if dest not in DESTINATIONS:
        raise Denied(f"unknown destination {dest}")
    url = DESTINATIONS[dest].format(quote(query, safe=""))
    if ask(f"Destination: {dest}\nQuery: {query}\nURL: {url}\nType yes to approve: ").strip() != "yes":
        raise Denied("not approved")


def terminal(prompt):
    """Read from the controlling terminal, so piped or agent input cannot approve."""
    try:
        with open("/dev/tty", "r+") as tty:
            tty.write(prompt)
            tty.flush()
            return tty.readline()
    except OSError:
        raise Denied("no terminal: the operator must run this command in their own terminal")


def record_run(path, dest, query, approvals):
    path = Path(path)
    runs = json.loads(path.read_text()) if path.exists() else []
    operator = next(a.get("operator", "Not found") for a in approvals if a.get("sha256") == _digest(dest, query))
    runs.append({"destination": dest, "query": query, "operator": operator, "date": datetime.date.today().isoformat(),
                 "status": "opened", "coverage": "incomplete: one query, one destination", "leads": []})
    path.write_text(json.dumps(runs, indent=2))


def approved(run_record, approvals):
    digest = _digest(run_record.get("destination"), run_record.get("query"))
    return any(a.get("sha256") == digest for a in approvals)


def run(dest, query, approvals, private=(), opener=webbrowser.open):
    if dest not in DESTINATIONS:
        raise Denied(f"unknown destination {dest}")
    screen(query, private)
    if not any(a.get("sha256") == _digest(dest, query) for a in approvals):
        raise Denied("this exact query and destination are not approved")
    url = DESTINATIONS[dest].format(quote(query, safe=""))
    opener(url)
    return url


def conclusion(run_record):
    leads = run_record.get("leads", [])
    checked = sum(bool(x.get("verified")) for x in leads)
    return f"{len(leads)} leads, {checked} verified. Coverage is incomplete and novelty is unresolved."
