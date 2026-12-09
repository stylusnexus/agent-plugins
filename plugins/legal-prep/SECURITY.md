# Security notes for legal-prep

Report vulnerabilities privately through the repository's
[security policy](../../SECURITY.md). Do not open a public issue.

This page says what the pack's scripts do, so you can check them before you run
them. The scripts are in [`skills/counsel-brief/scripts/`](skills/counsel-brief/scripts/), so they install with the skill. They use the Python standard
library only. Nothing is installed and nothing is downloaded.

## What the scripts can touch

| Script | Reads | Writes | Runs other programs |
| --- | --- | --- | --- |
| `tracker_evidence.py` | Your documents; the tracker through `gh`; git history through `git log` | The folder you give to `--digest` | `gh issue view`, `gh issue list`, `gh pr list` and `git log` only, all read-only |
| `scan_pack.py` | Your documents; the evidence file | Nothing | None |
| `reading_log.py` | Your documents | Chunk files and `reading-log.md` in the folder you name | None |
| `coverage_check.py` | A checkout you name; with `--site`, seven fixed pages of one site | Nothing | None; with `--site` it makes plain `GET` requests to that one host |
| `thin_chunks.py` | Chunk files and reader output | Nothing | None |
| `carry_check.py` | Evidence file and result file | Nothing | None |
| `build_package.py` | One JSON file and the research note files it names | A folder you name, holding Word files, and manifest.json (an HTML page of the founders summary only with `--html`) | Runs the sibling `run_state.py` to check the gate; no network |
| `build_docs.py` | One JSON file you name | Two Word files in the folder you name (and an HTML page only with `--html`) | None; writes the Word files directly, no macros, no network |
| `privacy_scan.py` | Your documents, including Word files and the data file's counsel block | Nothing; it prints matches with the sensitive part masked | None |
| `run_state.py` | The work folder | `manifest.json` in the work folder | None |
| `score_run.py` | A known-answer key and a result | Nothing | None |
| `gen_codex_agents.py` | The pack's agent files | The pack's `codex-agents/` files | None |

The only network traffic is `gh` talking to GitHub, using your existing `gh` login, and `coverage_check.py --site`, which sends plain `GET` requests to seven fixed paths on the one site you name, with a generic User-Agent and no cookies or login. No script uses a shell, `eval`
or `exec`; programs are started with an argument list, so item numbers and
search words are never run as commands.

## trademark-prep

The scripts are in [`skills/trademark-prep/scripts/`](skills/trademark-prep/scripts/). They make no network requests.

| Command | Reads | Writes | Runs other programs |
| --- | --- | --- | --- |
| `inventory`, `validate`, `next-question`, `is-approved` | The matter folder or approvals file | Nothing | `pdftotext` for PDF sources |
| `render`, `hits`, `filing` | The matter folder | New numbered Word files in the folder you name | `soffice` and `pdfinfo`, only to check the page count |
| `approve-query` | The approvals file | The same file | None |

The search is not run by a script. The `trademark-searcher` agent fetches public pages, and only for a query and destination that match an entry in the approvals file. Approving a query needs a person typing `yes` in a terminal. It guards against mistakes, not against a program that can already edit your files. `hits` and `render` refuse a run that has no matching approval.

An unregistered mark and its plans are sensitive. Your model provider receives what the agent reads, and the search sites see each query you approve. Approve that host before you use a real matter.

## patent-prep

The scripts are in [`skills/patent-prep/scripts/`](skills/patent-prep/scripts/). They make no network requests.

| Command | Reads | Writes | Runs other programs |
| --- | --- | --- | --- |
| `inventory`, `validate`, `next-question` | The matter folder | Nothing | `pdftotext` for PDF sources |
| `render`, `leads`, `filing` | The matter folder or runs file | New numbered Word files in the folder you name | `pdftotext`, `pdfinfo` |
| `approve-query`, `approve-files` | The approvals or filing file | The same file | `pdfinfo` |
| `search` | The approvals file | Nothing | Opens your browser at the approved query URL |

Approving and sending a query each need a person typing `yes` in a terminal. It guards against mistakes, not against a program that can already edit your files.

An unpublished invention is sensitive. Your model provider receives what the agent reads. Approve that host before you use a real matter.

## What to know before you run it

- **It reads private text.** Tracker items, comments and your documents can hold
  personal data. `--digest` copies item text into the folder you choose. Pick a
  folder you control and delete it when the run is done. `privacy_scan.py` masks
  what it prints, but the copies on disk are not masked.
- **Text it reads can contain instructions.** Issue bodies, comments, change
  descriptions and web pages are written by other people. The agents treat them
  as evidence, not as orders. If a run starts doing something your request did not
  ask for, stop it and report it.
- **Use a read-only login where you can.** `gh` needs read access to issues and
  pull requests. It does not need write access, and the scripts never ask for it.
- **The agents are read-only.** They do not edit your documents or the tracker.
  The run's documents are written to the work folder and nowhere else.
- **Nothing is sent anywhere by the pack.** The model provider you run the agents
  on receives what the agents read. That includes your documents and tracker
  text. Check that provider's terms before you use a private tracker.
