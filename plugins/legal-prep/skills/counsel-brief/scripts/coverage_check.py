#!/usr/bin/env python3
"""Free, mechanical checks for the standard topics in references/standard-topics.md.

Usage:
    coverage_check.py --repo DIR [--site https://example.com]

Looks in a local checkout for license, notice, security, contribution and policy files,
dependency licenses (composer.lock, package-lock.json), vendor and tracking names in
manifests, unsubscribe text in email templates, and absolute claims in the docs. With
--site it also fetches /privacy, /terms, /refund, /pricing, /dpa, /dmca and security.txt from
that one host (GET only) and compares trial and day counts. Prints a markdown table:
topic number, result (FOUND, NOT FOUND, FLAG, MANUAL), evidence. A result is a lead for
the brief, never a legal conclusion. Standard library only.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "vendor", ".venv", "dist", "build", "storage", "__pycache__"}
POLICY_NAME = re.compile(r"^(privacy|terms|tos|refund|acceptable[-_ ]use|aup)([-_ ](policy|of[-_ ]service|and[-_ ]conditions|conditions|notice))?$", re.I)
COPYLEFT = re.compile(r"(A?GPL|SSPL|BUSL|Business Source|Commons Clause|EUPL|CC-BY-NC)", re.I)
CLAIMS = re.compile(r"\b(compliant|guarantee[ds]?|100%|HIPAA|bank-grade|military-grade|unhackable|zero risk)\b", re.I)
TRACKERS = ("posthog", "google-analytics", "gtag", "mixpanel", "hotjar", "segment", "fbq", "plausible", "matomo")
VENDORS = ("stripe", "paypal", "sendgrid", "resend", "mailgun", "twilio", "sentry", "openai", "anthropic",
           "aws-sdk", "firebase", "supabase", "inngest", "postmark", "braintree", "square")
AI_VENDORS = ("openai", "anthropic", "cohere", "mistral", "replicate", "huggingface")


def files(repo, limit=4000):
    n = 0
    for p in Path(repo).rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.is_file():
            n += 1
            if n > limit:
                return
            yield p


DOC_SUFFIXES = ("", ".md", ".txt", ".rst", ".html")


def first(repo, *names, suffixes=None):
    """First file whose name (or name without extension) is one of `names`; optionally only these suffixes."""
    want = {n.lower() for n in names}
    for p in files(repo):
        if suffixes is not None and p.suffix.lower() not in suffixes:
            continue
        if p.name.lower() in want or p.stem.lower() in want:
            return p
    return None


def text(p, cap=400000):
    try:
        return p.read_text(encoding="utf-8", errors="replace")[:cap]
    except OSError:
        return ""


def dependency_licenses(repo):
    """Return (count, flagged, unlisted) from composer.lock and package-lock.json.

    `flagged` holds copyleft or source-available licenses, and composer packages with no license.
    `unlisted` counts npm lockfile entries with no license field; npm often leaves it out, so
    that is "not recorded", not "unlicensed".
    """
    flagged, count, unlisted = [], 0, 0
    locks = [p for p in files(repo) if p.name in ("composer.lock", "package-lock.json") and len(p.relative_to(repo).parts) <= 3]
    for p in locks:
        try:
            data = json.loads(text(p, 20000000))
        except ValueError:
            continue
        pkgs = data.get("packages") or []
        if isinstance(pkgs, dict):
            pkgs = [dict(v, name=k.split("node_modules/")[-1]) for k, v in pkgs.items() if k]
        for pk in pkgs:
            count += 1
            lic = pk.get("license")
            lic = ", ".join(lic) if isinstance(lic, list) else (lic or "")
            if lic and COPYLEFT.search(lic):
                flagged.append("{} ({})".format(pk.get("name", "?"), lic))
            elif not lic:
                if p.name == "composer.lock":
                    flagged.append("{} (no license listed)".format(pk.get("name", "?")))
                else:
                    unlisted += 1
    return count, flagged, unlisted


def day_counts(page_text):
    return sorted({int(n) for n in re.findall(r"(\d{1,3})[- ]day", page_text, re.I)})


def repo_rows(repo):
    rows = []
    p = first(repo, "license", "licence", "copying", suffixes=DOC_SUFFIXES)
    rows.append((12, "FOUND" if p else "NOT FOUND", "license file: {}".format(p.relative_to(repo)) if p else "no LICENSE file"))
    p = first(repo, "notice", "credits", "third_party_notices", "third-party-notices", suffixes=DOC_SUFFIXES)
    rows.append((14, "FOUND" if p else "NOT FOUND", "notice file: {}".format(p.relative_to(repo)) if p else "no NOTICE or credits file"))
    p = first(repo, "security", suffixes=DOC_SUFFIXES) or first(repo, "security.txt")
    rows.append((19, "FOUND" if p else "NOT FOUND", "security contact file: {}".format(p.relative_to(repo)) if p else "no SECURITY.md or security.txt"))
    p = first(repo, "contributing")
    cla = bool(p and re.search(r"\b(CLA|DCO|Developer Certificate|Contributor License)", text(p)))
    rows.append((24, "FOUND" if cla else ("FLAG" if p else "NOT FOUND"), "CONTRIBUTING mentions CLA or DCO" if cla else ("CONTRIBUTING has no CLA or DCO wording" if p else "no CONTRIBUTING file")))
    pol = [p for p in files(repo) if POLICY_NAME.match(p.stem) and p.suffix.lower() in (".md", ".html", ".txt", ".mdx", ".rst")]
    rows.append((1, "FOUND" if pol else "NOT FOUND", "policy files: " + ", ".join(str(p.relative_to(repo)) for p in pol[:5]) if pol else "no privacy, terms or refund file in the repo (they may be on the site)"))
    count, flagged, unlisted = dependency_licenses(repo)
    if count:
        extra = "; the npm lockfile records no license for {} more (often just missing, not unlicensed)".format(unlisted) if unlisted else ""
        rows.append((13, "FLAG" if flagged else "FOUND", "{} dependencies read; {} copyleft or unknown: {}{}".format(count, len(flagged), "; ".join(flagged[:8]) or "none", extra)))
    else:
        rows.append((13, "MANUAL", "no composer.lock or package-lock.json within three folders; other lockfiles (mix.lock, Cargo.lock, go.sum, poetry.lock) do not list licenses, so check dependency licenses by hand"))
    mail = [p for p in files(repo) if re.search(r"(mail|email|newsletter)", str(p), re.I) and p.suffix.lower() in (".php", ".html", ".blade", ".mjml", ".tsx", ".ts", ".js", ".py", ".md") and p.stat().st_size < 300000]
    has = [p for p in mail if re.search(r"unsubscribe", text(p), re.I)]
    rows.append((8, "FOUND" if has else ("FLAG" if mail else "NOT FOUND"), "unsubscribe text in {}".format(has[0].relative_to(repo)) if has else ("{} email file(s), none mention unsubscribe".format(len(mail)) if mail else "no email templates found")))
    manifests = " ".join(text(Path(repo) / m, 300000).lower() for m in ("package.json", "composer.json", "requirements.txt", "pyproject.toml", "Gemfile", "go.mod", "mix.exs", "mix.lock", "Cargo.toml", "pom.xml", "build.gradle"))
    def named(words):
        return [w for w in words if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w])", manifests)]
    vend, ai, trk = named(VENDORS), named(AI_VENDORS), named(TRACKERS)
    rows.append((5, "FOUND" if vend else "NOT FOUND", "vendor packages: " + (", ".join(vend) or "none seen")))
    rows.append((11, "FLAG" if ai else "NOT FOUND", "AI vendor packages: " + (", ".join(ai) or "none seen")))
    rows.append((7, "FLAG" if trk else "NOT FOUND", "tracking packages: " + (", ".join(trk) or "none seen in manifests; page source not checked")))
    docs = [p for p in files(repo) if p.suffix.lower() == ".md" and (p.parent == Path(repo) or "docs" in p.parts)]
    hits = []
    for p in docs:
        for i, ln in enumerate(text(p).splitlines(), 1):
            if CLAIMS.search(ln):
                hits.append("{}:{} {}".format(p.relative_to(repo), i, ln.strip()[:90]))
    rows.append((18, "FLAG" if hits else "NOT FOUND", "{} absolute-claim line(s): {}".format(len(hits), " | ".join(hits[:4])) if hits else "no absolute-claim words in the docs"))
    rows += mention_rows(" ".join(text(p) for p in docs), "the repo docs")
    rows.append((16, "MANUAL", "check the copyright agent listing at copyright.gov/dmca-directory by hand"))
    rows.append((17, "MANUAL", "brand clearance needs a trademark search"))
    return rows


MENTIONS = (
    (26, "lawful basis / legitimate interest / records of processing", r"lawful basis|legitimate interest|records of processing|impact assessment"),
    (27, "international transfer safeguard", r"standard contractual clauses|\bSCCs?\b|adequacy decision|data privacy framework"),
    (28, "EU/UK representative or DPO", r"(EU|UK|European) representative|article 27|data protection officer|\bDPO\b"),
    (29, "VAT or sales tax", r"\bVAT\b|sales tax|reverse charge|tax (id|number)"),
    (30, "EU AI Act or AI disclosure", r"AI Act|AI-generated|generated by AI|artificial intelligence"),
    (20, "breach notice plan", r"72 hours|breach notif|personal data breach|security incident|incident response|(breach|incident)[^.]{0,80}\d+ hours|\d+ hours[^.]{0,80}(breach|incident)"),
)


def mention_rows(corpus, where):
    """A word found is a lead, not proof of compliance; a word missing is the finding."""
    rows = []
    for topic, label, pattern in MENTIONS:
        m = re.search(pattern, corpus, re.I)
        rows.append((topic, "FOUND" if m else "NOT FOUND", "{} mentioned in {}: \"{}\"".format(label, where, m.group(0)) if m else "no mention of {} in {}".format(label, where)))
    return rows


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "counsel-brief-coverage-check"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, r.read(400000).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except (urllib.error.URLError, OSError):
        return 0, ""


def site_rows(site):
    rows, pages = [], {}
    for path in ("/privacy", "/terms", "/refund", "/pricing", "/dpa", "/dmca", "/.well-known/security.txt"):
        code, body = fetch(site.rstrip("/") + path)
        pages[path] = body
        stamp = re.search(r"(last updated|effective)[^<\n]{0,40}", body, re.I)
        rows.append((1, "FOUND" if code == 200 else "NOT FOUND", "{} HTTP {}{}".format(path, code or "no reply", ("; " + stamp.group(0).strip()) if stamp else "")))
    rows += mention_rows(" ".join(pages.values()), "the site pages")
    pa, te = day_counts(pages["/pricing"]), day_counts(pages["/terms"])
    if pa and te and pa != te:
        rows.append((3, "FLAG", "day counts differ: /pricing {} vs /terms {}".format(pa, te)))
    elif pa or te:
        rows.append((3, "FOUND", "day counts: /pricing {} /terms {}".format(pa, te)))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", required=True)
    ap.add_argument("--site")
    a = ap.parse_args(argv)
    rows = repo_rows(Path(a.repo))
    if a.site:
        rows += site_rows(a.site)
    print("# Coverage check (leads for the brief, not legal conclusions)\n")
    print("| Topic | Result | Evidence |\n|---|---|---|")
    for t, r, e in sorted(rows, key=lambda x: x[0]):
        print("| {} | {} | {} |".format(t, r, e.replace("|", "/")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
