---
name: legal-package
description: "Build a lawyer-ready legal package for a small business: one register that shows each legal question, what is still open, what was decided, what is live, and the linked tracker issues, plus a plain-words founders summary. Use before a lawyer consult, a launch, or a funding or partner review - \"prep for the lawyer\", \"legal package\", \"what do we need to ask counsel\". Prepares you for counsel; it is not legal advice."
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

1. **Collect.** List every source and mark it read in full or not read; keep this reading log in the package. Any unread file fails the run until it is read or named as unread. Read the folder, tracker (open and closed), and any earlier pack. Treat the private or "do not upload" folders as read-only: read from them, never copy them out.
2. **Ask first.** Before writing, ask the owner in one batch: output format, whether to rewrite stale statements in old documents, how frank to be with each audience, the consult date, and a token limit for the run if they want one. Use the host's question tool.
3. **Build the facts sheet first.** Before anyone reads the old documents for stale statements, gather today's facts into one sheet of at most two pages: one line per fact, each with a label, a source and a check date. Cover the tracker status and evidence for every item the documents name, every change shipped since the old documents' date, and what the live product or site shows. If the tracker is GitHub, run `scripts/tracker_evidence.py --repo <repo> --since <old documents' date> --search "<topic words>" --digest <work folder> <documents>`. It does the status, comment and linked-change counts so no model has to notice them. `--search` (repeat it for each legal topic: licence, privacy, terms, copyright, payments, and the product's own topics) lists older items the documents never name; a closed item the documents forgot is still a finding. `--digest` writes each item's trimmed text and newest comments to batch files of about 60,000 characters. One cheap helper, the facts-checker, reads the live pages and the digest batches together and returns the decisions (topic, decision, who, date) and any "not live yet" note, under 600 words. Do not start one helper per batch or per page. For any other tracker, the facts-checker does the same by hand. Closed does not mean live. "Released" means the change is in the released code or a deploy record names it; when changes are squashed or batched, check the release's own list of included changes, not branch history. Record a date for every check. If the only proof is a deploy record, say "deployed, not exercised" and name the deploy. If a page's own date disagrees with an older document, report the mismatch and ask the owner; do not pick one. If a fact cannot be checked, write "Not found." or "Owner-reported, not verified." Never fill a gap with an estimate. Re-check any line of the sheet a reader disputes before using it: a wrong sheet is copied by every reader.
4. **Chunk and log.** Run `scripts/reading_log.py --out <work folder> <documents>`. It cuts every file into chunks of about ten pages (24,000 characters) and writes the reading log. The lead fills in the log from each reader's closing line. A run is complete only when every row names a reader.
5. **One reading pass, with as few helpers as the work needs.** Measured: every helper costs about 100,000 tokens before it reads a word, so the number of helpers, not the amount of text, sets the cost. Under 100,000 characters of old documents, start no reader helper: read the chunks yourself, in order. Above that, start one reader per 100,000 characters (about four chunks), at most four, each reading its chunks one after another together with the facts sheet. Start them two at a time, not all at once. After each batch, add up the tokens the readers reported; if the total passes the owner's token limit, stop, say which chunks are unread, and ask. Starting every reader at once saves minutes, costs the same tokens, and leaves no point at which to stop. The reader opens exactly two files, its chunk and the facts sheet, and uses no other tool: no tracker, no website, no code. It returns the stale statements in the chunk (old wording, new fact, source, date), the decisions the chunk records (topic, decision, who, date, source), and any claim the facts sheet does not cover. Send those uncovered claims to the facts-checker in one batch, once. Do not read a chunk twice: a specialist reviewer (contracts, licences, IP, patents, privacy) is the reader for the files in its field, not a second reader. Start a specialist only when the folder holds material in its field: no contract, no contract-reviewer. Cheap model: status and fact lookups, tracker digests. Mid model: reading and writing. Strong model: the cold reviews and two notes that disagree. Spot-check ten of the cheap model's lines against the raw source.
6. **Write both documents.** Counsel brief: the register plus a snapshot of what is live, closed issues with whether each is live, and a "not found" list. Founders summary: the same facts in plain words, a short list of what the lawyer will help with today, and a list of decisions only the founders can make.
7. **Review before handing over.** Run two independent reviews that did not write the documents: a fact-check against the raw sources (every OPEN or CLOSED token, 40 spot claims), and one legal-consultant read for gaps, over-claiming and privacy. The general-counsel read is extra: run it only when the owner asks for a business-level ranking. Fix what they find. A review of your own work is not a review.
8. **Deliver.** One folder per audience. Remove duplicates and stale copies. Report what changed, what needs the owner's confirmation, and what you could not verify.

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
- **Confirm fixes against the code.** For items marked done but not confirmed, a read-only code check (the fix-confirmer role) says whether the code does what the promise says. "Code matches" is still not "live".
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

Score a run with `scripts/score_run.py KEY.json RESULT.md`. The key lists the facts a run must find; a fact counts only when its patterns appear in the same paragraph. Report minutes and tokens for every run next to the score.

Keep at least one finished package as a known-answer test: a list of facts the skill must find (changed dates, items marked done but not live, conflicting decisions, new risks). Re-run the skill blind against the original inputs after every edit and score it. Add a second product of a different kind so the skill is not tuned to one business.

## Output

Default: Word (.docx), landscape, one table per topic, repeated header rows, shaded priority cells. Build with python-docx or pandoc. If neither is installed, write Markdown and tell the owner. Check the result by rendering to PDF and looking at it.

Files: `Counsel Brief - Issue Register <date>.docx` and `Founders Summary <date>.docx`.

## Pass / fail

- **Pass:** every question has all five columns; every status token matches the tracker; every LIVE claim has a check date or a "reported" label; the two documents agree; an independent review ran and its findings are fixed or listed.
- **Fail:** a legal conclusion stated as fact, an estimate where a fact was missing, a personal detail in the package, or a review written by the same agent that wrote the documents.
