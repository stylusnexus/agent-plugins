---
name: counsel-brief
description: "Build a lawyer-ready legal package for a small business: one register that shows each legal question, what is still open, what was decided, what is live, and the linked tracker issues, plus a plain-words founders summary. Use before a lawyer consult, a launch, or a funding or partner review - \"prep for the lawyer\", \"legal package\", \"what do we need to ask counsel\". Prepares you for counsel; it is not legal advice."
license: MIT
metadata:
  argument-hint: "<folder or tracker with the legal material> [--audience counsel|founders|both]"
---

# Legal package - get a small business ready for its lawyer

## Overview

Works for any product or service a person wants reviewed by a lawyer: software and apps, hardware, a service business, a marketplace, a course, a content business. It does not assume a tracker, a repo, or a website. Use whatever sources of truth exist (documents, contracts, a tracker, code, a live site, the owner's answers) and say which ones were missing.

A lawyer's hour is the expensive part. Most of it goes to learning what the business does, what it already decided, and what is actually live. This skill does that homework first, so the hour goes to judgment.

It produces two documents from the same facts: a **counsel brief** (full detail, for the lawyer) and a **founders summary** (plain words, for the owners). Both say the same thing about every item.

**This is preparation, not legal advice.** Every output says so, and every legal reading is labeled as a question for counsel, never a conclusion.

**Announce at start:** "Building a legal package: I will read what you have, check what is actually live, and come back with questions for you before I write."

## The five columns

Every legal question gets one row with the same five things. A row missing one is not done.

| # | Column | Rule |
| --- | --- | --- |
| a | The question | Written as a question the lawyer can answer. Not a topic, not a statement. |
| b | Open sub-questions | What exactly the lawyer must decide. |
| c | Decisions we made | Who decided, when, and whether a lawyer reviewed it. A proposal or an AI draft is not a decision. |
| d | Live or not live | What is true in the product or on the site today, with the date checked. |
| e | Issues and status | Tracker numbers with OPEN or CLOSED read from the tracker, never from memory. |

Group rows by topic (for example: takedowns, terms, privacy promises, email, payments, children, vendors). Add a priority tag to each question (URGENT, SOON, CAN WAIT) and a consult plan (ASK TODAY, IF TIME, BY EMAIL). Say the tags are the assistant's sorting, not legal advice.

## Workflow

The scripts ship in `scripts/` next to this SKILL.md. Claude Code fills in `${CLAUDE_SKILL_DIR}` below with this skill's directory; on other hosts, read it as the folder this file is in. They are standard-library Python 3 and need nothing installed. See the pack's SECURITY.md for what they read and write.

1. **Collect.** List every source and mark it read in full or not read; keep this reading log in the package. Any unread file fails the run until it is read or named as unread. Read the folder, tracker (open and closed), and any earlier pack. Treat the private or "do not upload" folders as read-only: read from them, never copy them out.
2. **Ask first.** Before writing, ask the owner in one batch: output format, whether to rewrite stale statements in old documents, how frank to be with each audience, the consult date, and a token limit for the run if they want one. Use the host's question tool.
3. **Build the facts sheet first.** Before anyone reads the old documents for stale statements, gather today's facts into one sheet of at most two pages: one line per fact, each with a label, a source and a check date. Cover the tracker status and evidence for every item the documents name, every change shipped since the old documents' date, and what the live product or site shows. If the tracker is GitHub, run `${CLAUDE_SKILL_DIR}/scripts/tracker_evidence.py --repo <repo> --since <old documents' date> --search "<topic words>" --digest <work folder> <documents>`. It does the status, comment and linked-change counts so no model has to notice them. The evidence output also has "Last comment on each closed item" and, with `--since`, "Change notes" (what each merged change says shipped); the facts helper reads both before the digests, and every status or user-visible claim on the sheet cites an item or change number from them. `--label legal` (repeat for other labels the tracker uses, such as security, privacy, compliance) lists every item carrying the label that the documents do not name; labels are only one source, because an item nobody labeled is still found by the title searches and `--since`. `--related 8` searches the tracker for words taken from the named items' own titles, years first, and finds sibling items the documents forgot (for example a second item about the same 2014 table); `--search "words in:title"` (repeat it for each legal topic: license, privacy, terms, copyright, payments, and the product's own topics) does the same for words you choose. Each search prints at most 40 rows and counts the rest; narrow the words instead of reading thousands. A closed item the documents forgot is still a finding. `--digest` writes each item's trimmed text and newest comments to batch files of about 60,000 characters. One cheap helper, the facts-checker, reads the live pages and the digest batches together and returns the decisions (topic, decision, who, date) and any "not live yet" note, under 600 words. Do not start one helper per batch or per page. For any other tracker, the facts-checker does the same by hand. Closed does not mean live. "Closed, not released" has one test: the linked change merged into a branch production does not deploy from (for example dev while production runs main), or merged after the latest deploy; the merged-changes list shows each change's branch. Every "live" line names the deploy (time and id) it rests on, and the lead re-checks ten of them against the deploy list before the sheet goes to readers. "Released" means the change is in the released code or a deploy record names it; when changes are squashed or batched, check the release's own list of included changes, not branch history. Record a date for every check. If the only proof is a deploy record, say "deployed, not exercised" and name the deploy. If a page's own date disagrees with an older document, report the mismatch and ask the owner; do not pick one. If a fact cannot be checked, write "Not found." or "Owner-reported, not verified." Never fill a gap with an estimate. Re-check any line of the sheet a reader disputes before using it: a wrong sheet is copied by every reader.
3a. **Scan, then choose the setting.** The evidence script makes one `gh` call per named item, so on a big tracker run it in the background with its output going to a file; do not wait on it in the foreground. If the documents name no tracker items at all, say so in the brief and rely on `--label`, `--search`, `--related` and `--since`. A hosted product with no deploy record: mark what is live from the public site only and write "deploy status: Not found." A named number that is itself a merged pull request is labeled "closed pull request (is the change)", not as an item with no fix. If a `--label` does not exist in the tracker, the script prints the labels that do; use those. Run `${CLAUDE_SKILL_DIR}/scripts/tracker_evidence.py` (with `--since` and `--search`) into a file, then `${CLAUDE_SKILL_DIR}/scripts/scan_pack.py --evidence <that file> <documents>`. It is free. It names the setting to start with: LEAN (under 100,000 characters and no strong signal: the lead reads, no reader helpers), MIDDLE (the default), or MIDDLE WITH AN OFFER OF FULL when any strong or weak signal trips. List Full first and mark it recommended. When it says to offer Full, ask the owner once, before any helper starts, with the question tool and this text: "I scanned your pack: [signals]. Middle uses about 3 readers and one facts helper, about [N] tokens. Full uses a reader per chunk and adds a code check and an independent review, about [M] tokens; in our tests Full found 14 or 15 of 17 known facts and the cheapest run found 9. Middle is measured: four runs found 10, 13, 13 and 13 of 17, so expect to miss 4 to 7 facts; Full missed 2 or 3. I recommend Full for a pack this size because the facts it misses are status changes a lawyer would act on. If you choose Middle, [N] done items stay 'reported' and nobody but me reads the documents. Run Full (recommended), Middle, or Middle plus only the code check?" Record the choice with `run_state.py <work folder> level`. After the middle run, offer Full again only if it found new evidence (many claims the facts sheet does not cover, or done items still unconfirmed). Full then runs only the gaps: `${CLAUDE_SKILL_DIR}/scripts/thin_chunks.py <work folder> <reader files>` lists the chunks the readers found little in (no matched quote, or under half the median per 10,000 characters); start one fresh reader for each thin chunk and add the code check and the review. Never re-read a chunk that is not thin. Save each reader's three tables as one file per chunk in the work folder, so an upgrade adds only the missing work. The scan output also lists status mismatches, where a document states OPEN or CLOSED and the tracker says otherwise; copy them straight into the stale-statements table.
4. **Chunk and log.** Run `${CLAUDE_SKILL_DIR}/scripts/reading_log.py --out <work folder> <documents>`. It cuts every file into chunks of about ten pages (24,000 characters) and writes the reading log. The lead fills in the log from each reader's closing line. A run is complete only when every row names a reader.
5. **One reading pass, with as few helpers as the work needs.** Measured: every helper costs about 100,000 tokens before it reads a word, so the number of helpers, not the amount of text, sets the cost. LEAN (under 100,000 characters): start no reader helper; read the chunks yourself, in order. MIDDLE (the default above that): start three readers, splitting whole documents between them so each has about a third of the characters; split a document across readers only if it is more than a third of the total. FULL: one reader per chunk, up to twelve. Each reader reads its chunks one after another together with the facts sheet. Start them two at a time, not all at once. After each batch, add up the tokens the readers reported; if the total passes the owner's token limit, stop, say which chunks are unread, and ask. Starting every reader at once saves minutes, costs the same tokens, and leaves no point at which to stop. The reader opens exactly two files, its chunk and the facts sheet, and uses no other tool: no tracker, no website, no code. It returns the stale statements in the chunk (old wording, new fact, source, date), the decisions the chunk records (topic, decision, who, date, source), and any claim the facts sheet does not cover. Send those uncovered claims to the facts-checker in one batch, once. Do not read a chunk twice: a specialist reviewer (contracts, licenses, IP, patents, privacy) is the reader for the files in its field, not a second reader. Start a specialist only when the folder holds material in its field: no contract, no contract-reviewer. Cheap model: status and fact lookups, tracker digests. Mid model: reading and writing. Strong model: the cold reviews and two notes that disagree. Spot-check ten of the cheap model's lines against the raw source.
5a. **Cover the standard topics.** Run `${CLAUDE_SKILL_DIR}/scripts/coverage_check.py --repo <checkout> [--site <url>]` (free; the site check is GET only, one host, fixed pages). Then go through every topic in `${CLAUDE_SKILL_DIR}/references/standard-topics.md` (privacy and GDPR, transfers, VAT and sales tax, the EU AI Act, licenses, takedowns, claims and more). Each topic ends as raised (a row already covers it), checked free (quote the script's line), or not raised in your documents (add a row, written as a question for counsel, with the script's line). Silence in the documents is a finding, not a reason to skip. Name the jurisdictions the business sells into, or write "jurisdiction not given"; never give a tax rate, threshold or legal date from memory. Copy the warnings at the end of that file into both documents.
6. **Write both documents.** Put the output of `${CLAUDE_SKILL_DIR}/scripts/run_state.py <work folder> report` in both, so the documents say which checks ran and which did not; never write that list by hand. Counsel brief: the register plus a snapshot of what is live, closed issues with whether each is live, and a "not found" list. Founders summary: the same facts in plain words, a short list of what the lawyer will help with today, and a list of decisions only the founders can make.
7. **Check, decide, prompt.** If the checks you need would take the run past the owner's token limit, say so and ask the owner to raise the limit or skip a named check; never skip one silently. Pass `--tokens` on every `mark` and `level` call, or the report shows 0 tokens. The legal assistant must decide, for each optional check, whether this package needs it, and record every yes with `${CLAUDE_SKILL_DIR}/scripts/run_state.py <work folder> need <check> --why "<evidence>"` (for example "12 done items have no code check", "3 contracts in the folder", "two documents disagree on a deadline"). Every check it thinks is needed MUST be put to the owner with the host's question tool; it may not skip one on cost grounds, and it may not decide for the owner. `run_state.py <work folder> gate` exits 1 while a needed check has no answer, and step 9 may not start until it exits 0. Then: Run `${CLAUDE_SKILL_DIR}/scripts/privacy_scan.py <documents>` (free) and read every hit; a person or helper still judges names and context. Then run `${CLAUDE_SKILL_DIR}/scripts/run_state.py <work folder> offer` and put its list to the owner with the host's question tool: each optional check with why it matters, about 100,000 tokens, and what stays unchecked if skipped. Order: fix-confirmer, cold review, then specialists and the general-counsel ranking (only when the folder holds that material or the owner wants a ranking). Run what the owner picks, and record every answer with `run_state.py <work folder> mark <check> ran|skipped`. Regenerate the report block after the last mark. If the owner cannot be asked, run none of the optional checks and put them at the top of both documents as "RECOMMENDED, NOT RUN" with their reasons; the report block does this for you. Keep the facts sheet, reading log, drafts and manifest in the work folder: a skipped check can be run later with `run_state.py <work folder> stale` to see whether the inputs changed.
8. **Review before handing over.** Always, for free: run `${CLAUDE_SKILL_DIR}/scripts/carry_check.py <evidence file> <result file>`; it exits 1 while a status mismatch or no-fix-evidence item the scripts printed is missing from the written result, and you fix that first; then run `${CLAUDE_SKILL_DIR}/scripts/tracker_evidence.py` on the finished documents and compare every OPEN or CLOSED token with the tracker, and re-run the privacy scan. The independent reads (the fact-check helper's 40 spot claims, the legal-consultant read, the general-counsel ranking) run only if the owner picked them in step 7. Fix what any of them find. A review of your own work is not a review, so if no independent read ran, the documents say so through the report block.
9. **Deliver** (only after the gate in step 7 passes). One folder per audience. Remove duplicates and stale copies. Report what changed, what needs the owner's confirmation, and what you could not verify.

## One set of labels

Every "live" cell and every returned fact uses exactly one of these, so results merge without rewriting and two runs read the same way:

| Label | Means |
| --- | --- |
| SEEN LIVE | Someone on this run saw it in the live product or page, with the date. |
| DEPLOYED, NOT EXERCISED | A release or deploy record carries it; nobody ran it. Name the record. |
| CODE SHOWS | The code does it (fix-confirmer); says nothing about live. |
| REPORTED | A person or a note says so; name who and when. |
| NOT LIVE | Checked and absent, or closed before release. |
| NOT FOUND | Looked, could not find it. |

## Rules that keep it honest

- **Check decisions against each other.** For each topic, list every recorded decision with date and source, and flag any two that disagree. Show both; the owner picks.
- **Read every change shipped since the old documents.** For each release or deploy after the old documents' date, read its change notes or pull request, not only the tracker issues. Changes can ship with no issue.
- **Check "done" items for evidence.** Run it over every done item the old documents name, one by one, with the count of comments and linked changes for each. A done item with a linked change has evidence even when it has no comment: read the change. Only an item with no comment, no linked change and no other proof is "no fix evidence".

- **Decisions need an owner and a date.** If the source is an agent note or a proposal, label it so. When two sources disagree, show both and ask the owner to pick.
- **Confirm fixes against the code.** For items marked done but not confirmed, a read-only code check (the fix-confirmer role, offered in step 7 and recommended) says whether the code does what the promise says. Do the file-exists and text-search part with grep first; give the helper only what is left. Without it, those items stay "reported". "Code matches" is still not "live".
- **Say "live" only when you saw it live.** Otherwise write "reported live, not tested by us" and name the source.
- **State legal readings as questions.** AI research that cites a statute or case is unverified until counsel confirms. Mark it so at row level.
- **Look for gaps a careful consultant would raise.** Breach assessment, requests from people about their data, children's data, public claims the product does not meet, subscription and renewal rules, takedown records, accessibility claims. Only list gaps the sources support.
- **Read the tracker by reference, not by list.** Open every item the documents name, however old, plus everything updated since the old documents' date. A plain list cuts off at its limit. Closed items often close at merge, before release.
- **Security findings in the new-issues list.** One line each, no detail, tagged counsel and founders only.
- **No owner to ask.** If nobody can answer the step-2 questions, write the assumptions at the top of the package and carry on.
- **No sub-agents.** If the host cannot run agents in parallel, do the same phases in order, one chunk at a time, and keep the reading log.
- **Candor is the default.** If the business made a big call without a lawyer, or a published promise does not match the product, say so plainly in both documents.
- **Past-event dates stay.** Update status dates and filenames to the consult date. Do not rewrite when something happened.

## Privacy and safety

- No home addresses, personal emails, secrets, or individual names beyond roles. Use "the owner".
- Put a confidentiality line at the top of every document.
- **Unfixed security findings.** Describe them only as far as counsel needs. Keep the package to the lawyer and the founders, and say so. Prefer fixing before sharing wider.
- Never upload or share the package. The owner decides where it goes.

## Testing the skill

Score a run with `${CLAUDE_SKILL_DIR}/scripts/score_run.py KEY.json RESULT.md`. The key lists the facts a run must find; a fact counts only when its patterns appear in the same paragraph. Report minutes and tokens for every run next to the score.

Keep at least one finished package as a known-answer test: a list of facts the skill must find (changed dates, items marked done but not live, conflicting decisions, new risks). Re-run the skill blind against the original inputs after every edit and score it. Add a second product of a different kind so the skill is not tuned to one business.

## Output

The package is built in two tiers. Tier 1 is the two briefs, built first. Tier 2 is the full-detail files, built only after the checks gate passes. The cover comes last, because it reads the other files' sizes.

Write the rows once, as one JSON file, then run `python3 ${CLAUDE_SKILL_DIR}/scripts/build_package.py DATA.json OUTDIR --work WORKFOLDER`. It makes one folder, `Counsel Package <business> <date>`, with a `manifest.json`:

| File | Tier | What it is |
| --- | --- | --- |
| 00 Cover and Index | 1 | One page: counsel details, conflict-check line, privilege-wording draft, what is attached with read times, the four labels explained. Built last. |
| 01 Counsel Brief | 1 | Landscape. Page 1 front sheet (counsel strip, top questions, what changed, what could not be verified), checks block, register by topic, coverage strip, stale-statement redline table, live snapshot. |
| 02 Founders Summary (.docx) | 1 | Word only; nothing in the package is a PDF. Counsel sees what the owners were told. Add `--html` for an HTML copy if owners want to read it on a phone. One portrait page: what this is, do this next, decisions only the owners can make, what looks off, what to bring, the plain-word labels. |
| 03 Full Questions | 2 | Every question with background, sub-questions, decisions, live status, issues, update notes. |
| 04 Suggested Drafts | 2 | Replacement wording for counsel to mark up, with the redline table. |
| 05 Status Update | 2 | Tracker status and what is live, generated. |
| 06 Partner Summary | 2 | Plain guide by topic for a second reader. One paragraph per topic is written by an agent. |
| 07 Sources and Checks Log | 2 | Checks that ran and did not run, not-found list, coverage, reading log, generated. |
| 08, 09... Research | 2 | One sourced note per topic, wrapped in a banner and header, numbered after the fixed files. The note text is written by an agent. |

`build_docs.py` still builds only the two briefs when that is all you need. The package stays one flat folder: almost every file is for counsel, and the founders summary goes to both readers. Keep owner-only notes in the work folder; the build warns about any file in the package folder that is not part of the layout. Send counsel a zip of the folder without `manifest.json`.

**Labels.** Every row carries one of four words: [FACT] (checked, with date and method), [OWNER SAYS] (told to us, not checked), [AI RESEARCH] (sourced reading by an AI, not a lawyer's reading), [AI DRAFT] (suggested wording, never approved until marked APPROVED). The six live labels map in: SEEN LIVE, DEPLOYED, CODE SHOWS and NOT LIVE count as FACT; REPORTED counts as OWNER SAYS; NOT FOUND stays its own word. Set `source_type` on each question, redline row and draft; a missing one prints a warning.

**Counsel details.** Ask for them in the up-front question batch (step 2) and put them in one `counsel` object: `lawyer`, `contact`, `meeting`, `matter`, `scope`, `budget`, `conflict` (parties, related entities, owners' names for the firm's conflict check), `outcome` (what the owners want, at most three lines), `bring` (documents and logins). Never invent any of them and never suggest a budget: the budget is the owner's statement. The conflict line holds owners' names, which this skill otherwise keeps out of its files; get the owner's yes before filling it. Leave a field out and the cover says "Not found."

**Privilege.** The cover carries a draft legend marked AI DRAFT for counsel to accept or reject. It does not say anything is privileged. Do not edit its wording, and do not decide whether candid admissions or unfixed security findings go to counsel as written: put that to counsel.

Other fields: `business`, `prepared`, `consult`, `jurisdictions`; `questions` (each with `id`, `topic`, `tag` URGENT, SOON or CAN WAIT, `plan` ASK TODAY, IF TIME or BY EMAIL, `question`, `background`, `sub_questions` (a list), `decisions`, `update_notes`, `live` with `label` from the six above plus `checked`, `source`, `text`, and `issues` as `{n, state, note}`); `changed` (`id`, `text`); `not_verified` (`not_found`, `reported`, `checks_not_run` as counts); `checks_block` (the `run_state.py report` lines, pasted as is); `coverage` (`raised`, `checked`, `not_raised`, as topic names); `redline` (`id`, `where`, `old`, `new`, `source`, `date`); `drafts` (`id`, `qid`, `status` DRAFT, APPROVED or PUBLISHED, `text`, `source`); `research` (`file` with the agent's note, `topic`, `question_ids`, `verdict`, `sources`, `checked`); `topic_summaries` (topic to one paragraph); `snapshot`; `not_found_list`; `reading_log`; `founders` (`do_next`, `decisions`, `looks_off`, each item text or `{text, who, by}`). A field left out is written as "None." or "Not found." with a printed warning. Fix every warning before handing over.

Before the package goes anywhere, run `${CLAUDE_SKILL_DIR}/scripts/privacy_scan.py --counsel DATA.json "<package folder>"`. Counsel's contact details are allowed on the cover and brief page 1 and flagged in every other file. A person reads every hit.

Reading order for counsel: 00, then 01 and 02 (about half an hour), then the rest as reference. Page targets: cover 1, brief 6 to 10, founders 1, full questions at most 25, drafts at most 15, each research note at most 6, status 2, partner summary at most 6, log at most 4. Split a file over target by topic instead of trimming it. Cap of 12 files; a small file that supports one question and shares its parent's label goes in as an appendix.

Redline: the table is the default. The skill does not edit the owner's old documents unless they said to in step 2, and tracked changes (real Word insert and delete marks) need a separate script this skill does not have yet; say so if asked.

Open the finished Word files in Microsoft Word before sending them: the builder writes the files itself, and Word is stricter than the LibreOffice check this skill runs. If Word shows a repair message, say so and fix the build before sending. Do not ship a PDF: no file in the package is a PDF. To look at a file while building, open it in Word.

## Pass / fail

- **Pass:** every question has all five columns; every status token matches the tracker; every LIVE claim has a check date or a "reported" label; the two documents agree; every optional check the legal assistant thought was needed was put to the owner and answered (`run_state.py gate` exits 0), and both documents list which checks ran and which did not.
- **Fail:** a legal conclusion stated as fact, an estimate where a fact was missing, a personal detail in the package, a needed check dropped without asking the owner, a document that claims a check that did not run, or a review written by the same agent that wrote the documents.
