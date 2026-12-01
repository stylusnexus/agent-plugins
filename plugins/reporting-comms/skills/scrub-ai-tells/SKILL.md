---
name: scrub-ai-tells
description: "Report and remove characters in prose: zero-width and other invisible characters, narrow no-break spaces, em dashes, curly quotes, ellipsis glyphs. Use before publishing a blog post, doc, or README written or edited with AI help, and when someone asks about invisible characters or AI watermarks, or wants invisible Unicode stripped. It removes characters only; it does not detect or remove watermarks."
---

# Scrub AI tells

If the current repo has its own `.agents/skills/scrub-ai-tells/` or `.claude/skills/scrub-ai-tells/`, that version is authoritative — follow it instead.

## What this actually is

**This removes characters only. It does not detect or remove any watermark, including statistical ones.** Say so plainly if the user assumes otherwise, because the assumption changes what they should do. Statistical watermarking, such as SynthID text watermarking, works through which tokens a model picks, so editing characters is not a way to find or strip it. For what any vendor marks in its output today, check that vendor's current docs; do not answer from memory. A clean report says nothing about who or what wrote the text.

Two classes, and the difference matters:

1. **Invisible and unusual characters.**
   - *Invisible:* zero-width space, word joiner, byte-order mark, soft hyphen and combining grapheme joiner. They are deleted. They can break search, diffing and `grep`. The script deliberately keeps zero-width joiner and non-joiner (emoji sequences and Persian/Indic text need them) and bidi controls.
   - *Unusual spaces:* non-breaking spaces (including U+202F) and other space characters that are not a plain space. They are collapsed to a plain space. **These can be intentional**, for example in French punctuation or between a number and its unit. If the text has them on purpose, use `--invisible-only`, which leaves every space alone.
2. **Visible punctuation:** em dash, en dash, curly quotes, the ellipsis glyph. Legitimate typography that some readers take as a sign of model-written prose. **Every one of these is a voice decision. Never rewrite them without asking.**

## Invocation

Invoked as `/scrub-ai-tells [target] [--write]`. Read the arguments and run the command yourself; the user should never type the interpreter path.

| The user types | You run |
|---|---|
| `/scrub-ai-tells` | Report on the file under discussion if one is obvious, or on pasted text piped through stdin |
| `/scrub-ai-tells draft.md` | Report on that path |
| `/scrub-ai-tells content/blog/` | Report across the tree |
| `/scrub-ai-tells draft.md --write` | Report, apply, then show the diff |
| `/scrub-ai-tells content/blog/ --write` | Report, ask before writing across the folder, then apply and show the diff |

Report-only unless `--write` is present. Exits 1 when tells are found. For a CI gate, add `--invisible-only`.

The script ships with this skill. Set `S` to `scripts/scrub_ai_tells.py` inside this skill's folder (wherever the skill is installed):

```bash
S=<this skill's folder>/scripts/scrub_ai_tells.py

python3 "$S" draft.md                             # report
python3 "$S" content/blog/                        # tree (.md .mdx .markdown .txt .rst .html .htm)
python3 "$S" < pasted.txt                         # report on pasted text (stdin)
python3 "$S" content/blog/ --invisible-only       # CI gate: fail only on invisible characters
python3 "$S" draft.md --write --invisible-only    # delete invisibles, keep every space
python3 "$S" draft.md --write --em-dash " - "     # apply, default replacement
python3 "$S" --write --em-dash " - " < pasted.txt > clean.txt
```

Optional clipboard use: on macOS, `pbpaste | python3 "$S"` reports on the clipboard and `pbpaste | python3 "$S" --write --em-dash " - " | pbcopy` scrubs it in place. On Linux use `xclip -selection clipboard -o` to read and `xclip -selection clipboard` to write (or `wl-paste` / `wl-copy` on Wayland); on Windows PowerShell use `Get-Clipboard | python "$S"` and `| Set-Clipboard`. The file and stdin forms above work everywhere.

Stdlib only, no install. Flags: `--em-dash STR`, `--en-dash STR`, `--ellipsis` (glyph to three periods), `--straighten-quotes`, `--invisible-only`, `--no-backup`. Every punctuation rewrite is off unless its flag is passed. A run of consecutive em dashes gets one replacement, and a line-initial dash is left alone. `--invisible-only` counts, fails on and removes only the invisible characters; it cannot be combined with a punctuation flag. Input on stdin that is not valid UTF-8 prints an error and exits 2.

### What `--write` protects

- **Backups:** before each change it saves the current content as `FILE.bak`, or `FILE.bak.1`, `FILE.bak.2` and so on if that name is taken. No backup is overwritten. `--no-backup` turns this off.
- **The file itself:** it writes a temporary file in the same folder and swaps it into place, keeping the file's permissions. Line endings stay as they were, CRLF included.
- **Symlinks:** it never writes through a symlinked file; it skips it with a message. Folder scans do not follow symlinked folders.
- **Markdown (`.md`, `.mdx`, `.markdown`):** no rewrite touches fenced code blocks or inline code spans. YAML front matter gets no punctuation rewrites; invisible characters and unusual spaces there are still cleaned. Report mode leaves protected hits out of the totals and exit code, and notes them as "left alone". Indented (four-space) code blocks are **not** protected. Pasted text on stdin gets none of these protections.
- **Quotes:** `--straighten-quotes` applies only to `.md`, `.txt` and `.rst` files and stdin, never to other file types, even when named directly. In Markdown it skips quotes inside HTML tags and comments.

## Procedure

1. **Report first, always.** Run without `--write` and show the counts before changing anything. The counts are the interesting part — they say whether the prose is drifting, and a writer who sees "31 em dashes" learns something a silent rewrite would have hidden.
2. **Then apply.** `--write` with no punctuation flags deletes invisible characters **and** collapses unusual spaces. Those spaces can be intentional, so if the report shows `exotic_space` hits, check whether to keep them (`--invisible-only` does). **Ask before running `--write` across a folder.**
3. **Em dashes become `" - "`.** Offer this as the default when you ask, and pass `--em-dash " - "` only after the user agrees or has already stated that preference (or the repository's instructions do). The reasoning, in case someone challenges it: the semicolon is what most style guides want but is the worst *automatic* choice, because a model's em dash often is not joining two independent clauses and the substitution then produces a grammatically wrong semicolon. The comma yields comma splices on the same sentences. The spaced hyphen preserves the intended break exactly and can never make a sentence ungrammatical. It reads slightly informal; that is the accepted cost.
4. **Re-read the diff after any punctuation rewrite.** A mechanical replacement can read badly — a human editor should still restructure the sentence. Errors of judgement do not show up in the counts.

## Not this skill

- **"Humanize this" / "make it sound less like AI"** is a rewrite of sentence *structure* and rhythm — cadence, burstiness, hedging, the tricolon habit. Use `human-writing` for that. This skill only touches characters, and a text can be fully scrubbed and still read as machine-written.
- **Image or video provenance** (C2PA, EXIF, visible vendor badges) is a different problem with different tools. Note that stripping provenance metadata can conflict with an image provider's terms of service; flag that rather than doing it silently.

## Wiring it into a repo

Copy `scrub_ai_tells.py` into the repo (or point at the installed skill folder) and add a `package.json` script or `Makefile` target that runs it. In CI, run report mode with `--invisible-only` on the docs/blog directory, so the build fails only on invisible characters and not on punctuation or intentional spaces. Do not put `--write` in CI — a pipeline that silently edits prose is worse than the tells.
