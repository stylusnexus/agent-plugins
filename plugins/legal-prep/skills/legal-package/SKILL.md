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
2. **Ask first.** Before writing, ask the owner in one batch: output format, whether to rewrite stale statements in old documents, how frank to be with each audience, and the consult date. Use the host's question tool.
3. **Verify what is live.** Closed does not mean live. For each item, check the deployed site, the release or deploy record, and the code. Record a date for every check. If the only proof is a deploy record, say "deployed, not exercised" and name the deploy. If a page's own date disagrees with an older document, report the mismatch and ask the owner; do not pick one. If a fact cannot be checked, write "Not found." or "Owner-reported, not verified." Never fill a gap with an estimate.
4. **Fan out.** Split long material into chunks and run readers in parallel (see the legal-assistant role). **Sort the facts.** Cheap model: pull facts and issue states out of many items. Mid model: write. Strong model: hard cases, such as two notes that disagree. Spot-check a sample of the cheap model's output against the raw source.
5. **Find stale statements.** Read every file in full; split a long file into chunks of about 10 pages and give each chunk to its own reader, then merge. Say which files or chunks were not read. List every claim in older documents that changed since they were written. Rewrite them, and say what changed in a short "what changed since" section.
6. **Write both documents.** Counsel brief: the register plus a snapshot of what is live, closed issues with whether each is live, and a "not found" list. Founders summary: the same facts in plain words, a short list of what the lawyer will help with today, and a list of decisions only the founders can make.
7. **Review before handing over.** Run two independent reviews that did not write the documents: a fact-check against the raw sources (every OPEN or CLOSED token, 40 spot claims), and a legal-consultant read for gaps, over-claiming and privacy. Fix what they find. A review of your own work is not a review.
8. **Deliver.** One folder per audience. Remove duplicates and stale copies. Report what changed, what needs the owner's confirmation, and what you could not verify.

## Rules that keep it honest

- **Check decisions against each other.** For each topic, list every recorded decision with date and source, and flag any two that disagree. Show both; the owner picks.
- **Read every change shipped since the old documents.** For each release or deploy after the old documents' date, read its change notes or pull request, not only the tracker issues. Changes can ship with no issue.
- **Check "done" items for evidence.** Run it over every done item the old documents name, one by one, and list the count of comments and linked changes for each. A closed task, signed-off item or checked box with no linked change, comment or proof is "no fix evidence", not done.

- **Decisions need an owner and a date.** If the source is an agent note or a proposal, label it so. When two sources disagree, show both and ask the owner to pick.
- **Confirm fixes against the code.** For items marked done but not confirmed, a read-only code check (the fix-confirmer role) says whether the code does what the promise says. "Code matches" is still not "live".
- **Say "live" only when you saw it live.** Otherwise write "reported live, not tested by us" and name the source.
- **State legal readings as questions.** AI research that cites a statute or case is unverified until counsel confirms. Mark it so at row level.
- **Look for gaps a careful consultant would raise.** Breach assessment, requests from people about their data, children's data, public claims the product does not meet, subscription and renewal rules, takedown records, accessibility claims. Only list gaps the sources support.
- **Read the whole tracker.** Page past the default list limit, and open older issues the old documents name directly. Closed issues often close at merge, before release.
- **Security findings in the new-issues list.** One line each, no detail, tagged counsel and founders only.
- **Candor is the default.** If the business made a big call without a lawyer, or a published promise does not match the product, say so plainly in both documents.
- **Past-event dates stay.** Update status dates and filenames to the consult date. Do not rewrite when something happened.

## Privacy and safety

- No home addresses, personal emails, secrets, or individual names beyond roles. Use "the owner".
- Put a confidentiality line at the top of every document.
- **Unfixed security findings.** Describe them only as far as counsel needs. Keep the package to the lawyer and the founders, and say so. Prefer fixing before sharing wider.
- Never upload or share the package. The owner decides where it goes.

## Testing the skill

Keep at least one finished package as a known-answer test: a list of facts the skill must find (changed dates, items marked done but not live, conflicting decisions, new risks). Re-run the skill blind against the original inputs after every edit and score it. Add a second product of a different kind so the skill is not tuned to one business.

## Output

Default: Word (.docx), landscape, one table per topic, repeated header rows, shaded priority cells. Build with python-docx or pandoc. If neither is installed, write Markdown and tell the owner. Check the result by rendering to PDF and looking at it.

Files: `Counsel Brief - Issue Register <date>.docx` and `Founders Summary <date>.docx`.

## Pass / fail

- **Pass:** every question has all five columns; every status token matches the tracker; every LIVE claim has a check date or a "reported" label; the two documents agree; an independent review ran and its findings are fixed or listed.
- **Fail:** a legal conclusion stated as fact, an estimate where a fact was missing, a personal detail in the package, or a review written by the same agent that wrote the documents.
