"""Confined, read-only access to the operator's selected source files."""
import hashlib, re, shutil, subprocess, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PLAIN = {".txt", ".md", ".sql", ".json", ".csv"}


class Escape(ValueError):
    pass


def resolve(matter, rel):
    """Return the real path of rel inside matter. Reject anything that leaves it."""
    root = Path(matter).resolve()
    if Path(rel).is_absolute():
        raise Escape(f"path must be relative: {rel}")
    path = (root / rel).resolve()
    if not path.is_relative_to(root):
        raise Escape(f"path leaves the matter folder: {rel}")
    return path


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def text(path):
    path = Path(path)
    kind = path.suffix.lower()
    if kind in PLAIN:
        return path.read_text(encoding="utf-8")
    if kind == ".docx":
        root = ET.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
        return "\n".join("".join(t.text or "" for t in p.iter(W + "t")) for p in root.iter(W + "p"))
    if kind == ".pdf":
        if not shutil.which("pdftotext"):
            raise ValueError("pdftotext is not installed")
        out = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True, check=True).stdout
        if not out.strip():
            raise ValueError("PDF has no text layer")
        return out
    raise ValueError(f"unsupported type {kind or '(none)'}")


def inventory(matter, rels):
    rows = []
    for n, rel in enumerate(rels, 1):
        path = resolve(matter, rel)
        row = {"id": f"S{n}", "path": rel, "type": path.suffix.lstrip("."), "date": "unknown",
               "sha256": "", "status": "missing", "reason": "file not found"}
        if path.is_file():
            row.update(sha256=sha256(path), status="read", reason="")
            try:
                text(path)
            except Exception as e:  # unreadable input is a recorded gap, not a crash
                row.update(status="skipped", reason=re.sub(r"\s+", " ", str(e))[:120])
        rows.append(row)
    return rows
