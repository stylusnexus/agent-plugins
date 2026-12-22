# Legal Prep

Get a small-business product ready for a lawyer. One skill builds a counsel brief and a plain-words founders summary from the same facts, and a lead agent coordinates ten read-only roles that check, compare and review it. That is `counsel-brief`.

A second skill, `patent-prep`, does the same kind of homework for an invention before you see patent counsel. A third, `trademark-prep`, does it for a name or logo before you see trademark counsel.

Nine shorter skills handle everyday legal moments, such as reading a contract, sorting an NDA or drafting a reply. They work from what you give them and prepare questions; they give no legal advice and send or sign nothing.

> [!IMPORTANT]
> **What this is, and what it is not.**
>
> **It is** preparation for a lawyer: it gathers what is live, what changed and what your old documents now get wrong, flags where your documents, your product and your tracker disagree, then writes a brief for counsel and a plain-words summary for founders, with every legal question laid out, its evidence and its status. It also checks a standard list of topics (privacy and GDPR, VAT, the EU AI Act, licenses, takedowns and more) and tells you which ones your own documents never raise.
>
> **It is not** legal advice or a replacement for a lawyer. It is not a compliance check, a certification, or a guarantee that nothing was missed (our best test run still missed 3 of 17 known facts). It flags a disagreement but never says whether it is unlawful. It never decides, files, sends or publishes anything. Every legal reading comes out as a question for counsel.

> [!WARNING]
> **`counsel-brief` uses a lot of tokens.** A run on a large pack (about 65 documents' worth of text and a tracker with hundreds of items) cost about 800,000 tokens at the Middle setting and 1.3 to 1.6 million at Full. Each helper agent costs about 100,000 tokens before it reads anything. A small pack (under about 100,000 characters) costs about 170,000 to 300,000. On a metered plan that is real money; on a subscription it can use up a large share of your usage limit. The skill asks for your token limit first and stops at it, and it asks before it starts the optional checks. See [What a run costs](#what-a-run-costs).

These are AI preparation roles. They are not a lawyer, they give no legal advice, and every output states legal readings as questions for counsel.

---

## Why would I use this?

A lawyer's hour is expensive, and most of it goes on finding out what is true. This skill does that first part, so the hour goes on advice.

| Use case | What you get |
| --- | --- |
| **You built something you may want to patent** | `patent-prep`: a dated evidence table, a one-page update for patent counsel, a prior-art search you approve, and a filing checklist. |
| **You want to use or register a name or logo** | `trademark-prep`: a dated evidence table of first use and specimens, a clearance search you approve, a table of similar marks written as questions, a one-page update for trademark counsel, and a filing checklist. |
| **A lawyer consult is coming** | Every open legal question in one register: what is asked, what you decided, what is live, and the evidence. Counsel starts at the questions, not at "what is the situation?" |
| **You changed the product since you last wrote it down** | A list of statements in your Terms, Privacy page, notes and emails that are now out of date, with the old wording, the new fact and the source. |
| **A launch, a funding round or a partner review is coming** | A brief you can hand over, and a founders summary in plain words, built from the same facts. |
| **"Done" does not mean live** | Items closed on the tracker that are not released, not confirmed in production, or closed with no sign of a fix. |
| **Nobody has asked about GDPR, VAT, AI rules or licenses yet** | A standard list of topics checked against your repo and site, with the ones your documents never raise called out. |
| **You want to adopt or host open-source software** | The license, contribution terms, security policy and dependency licenses laid out as questions for counsel. |
| **A founder is leaving, or a new one joins** | One record of what was decided, by whom, and what is still open. |

It will not tell you what the law is or whether you are compliant. It makes sure your lawyer is working from the facts.

## The skills

**Install.** The scripts live inside the skill folder (`skills/counsel-brief/scripts/`), so they install with the skill, whether you install the whole pack as a plugin or copy only the `counsel-brief` skill into an agent's skills folder. They need Python 3 and nothing else, and the evidence script also needs the [`gh` CLI](https://cli.github.com/) signed in if your tracker is on GitHub. The agents (`agents/`) come only with the full plugin install; without them the roles are not predefined, so the skill's helpers run as general-purpose agents given the role rules in their prompts (our test runs worked this way). See [SECURITY.md](SECURITY.md) for what the scripts read and write.

| Skill | Use it when |
| --- | --- |
| `counsel-brief` | You are preparing for a lawyer consult, a launch, or a partner or funding review, and need every legal question laid out with the question, the open sub-questions, the decisions made and by whom, what is live or not live, and the linked issues and their status. It works for any product or service and assumes no tracker, repo or website. |
| `patent-prep` | You have an invention and want patent counsel's time spent on judgment: dated evidence, open questions, a safe prior-art search and a filing checklist. |
| `trademark-prep` | You have a name or logo and want trademark counsel's time spent on judgment: dated first use, specimens, a search you approve, similar marks as questions and a filing checklist. |
| `brief` | You want to know what needs legal attention today, where you stand on one subject, or what to do after an incident. |
| `compliance-check` | You are planning a campaign, feature or process and want to know what to check first. |
| `legal-response` | You got a data request, complaint, demand, takedown or vendor notice and need a reply drafted. |
| `legal-risk-assessment` | You have several legal worries and need to know which to take to a lawyer first. |
| `meeting-briefing` | You have a negotiation, dispute or other meeting with legal stakes coming up, or just had one. |
| `review-contract` | You are about to sign, renew or end a contract. |
| `signature-request` | A document is ready to send for signature, or one arrived for you to sign. |
| `triage-nda` | An NDA arrived and you want to know if it needs attention. |
| `vendor-check` | You are about to renew, leave or share data with a vendor. |

The nine everyday skills, `brief` through `vendor-check` in the table, ship no scripts.

`patent-prep` runs by itself. It uses none of the agents below, and its scripts are in `skills/patent-prep/scripts/`.

`trademark-prep` uses three of the agents below (`trademark-searcher`, `trademark-conflict-analyst` and `specimen-checker`), and its scripts are in `skills/trademark-prep/scripts/`. Without helper agents it still works: you run the approved queries by hand.

## The agents

| Agent | Role | When it runs |
| --- | --- | --- |
| `legal-assistant` | The lead. Runs intake, the scripts and the scan, starts the helpers, merges the returns, assembles both documents and asks you about the checks it thinks are needed. Never reviews its own work. | Always |
| `facts-checker` | What is live, with a source and a check date, and every OPEN or CLOSED status against the tracker. | Always (one helper) |
| `stale-statement-auditor` | Older documents compared with current facts, with exact replacement wording. | Middle and Full: the readers |
| `fix-confirmer` | For done-but-unconfirmed items, whether the code does what the published promise says. A match never means live. | Optional, recommended |
| `contract-reviewer` | A vendor, customer or partner contract: money, term, liability, data, IP, termination. | Optional, if the folder has contracts |
| `software-license-reviewer` | Software, SaaS and open-source license terms, entitlements and end-of-support dates. | Optional, if the folder has licenses |
| `ip-reviewer` | Copyright, takedowns, trademarks, open licenses, ownership of user and generated content. | Optional, if the folder has IP material |
| `patent-reviewer` | Possible inventions and public disclosures, as questions for a patent attorney. | Optional, if there are possible inventions |
| `trademark-searcher` | Runs the clearance queries the owner approved and returns hits with a URL and a fetch date. Anything from memory is UNVERIFIED. | `trademark-prep`, after you approve the queries |
| `trademark-conflict-analyst` | Ranks similar marks by sound, look, meaning and closeness of goods, each with an open question for counsel. | `trademark-prep` |
| `specimen-checker` | Checks that each claimed use of the mark has a dated, sourced specimen. | `trademark-prep`, before the filing checklist |
| `privacy-redactor` | Personal details, secrets and unfixed security findings, before anything is shared. | Optional second look after the free privacy scan |
| `legal-consultant-reviewer` | An independent cold read for gaps, over-claiming and consistency. | Optional cold review, recommended |
| `general-counsel-reviewer` | A business-level ranking of risks, what the founders decide, and the order to ask outside counsel. | Optional, on request |

## The flow

![counsel-brief checks your documents and product, writes a brief and a founders summary, and hands them to your lawyer; patent-prep records dated evidence and your answers, writes a counsel update for patent counsel, runs a prior-art search only when you approve it, then checks the filing files that you submit yourself; trademark-prep records labelled evidence and your answers, writes a counsel update and conflict table for trademark counsel, runs a clearance search only when you approve it, then lists the filing steps that you do yourself.](assets/legal-prep-workflow.svg)

## What you get

**From `patent-prep`:** a one-page counsel update and an evidence table as numbered Word files, plus a prior-art leads file or filing checklist when you ask. A finished example is in [`samples/greenhouse/drafts/`](skills/patent-prep/samples/greenhouse/drafts).

**From `trademark-prep`:** a one-page counsel update, an evidence table and a conflict table as numbered Word files, plus a search report and a filing checklist when you ask. A finished example, built from an invented studio and mark, is in [`samples/larkspur/drafts/`](skills/trademark-prep/samples/larkspur/drafts).

**From `counsel-brief`:**

One folder of Word files, built in two tiers. Nothing in it is a PDF.

```text
Counsel Package <business> <date>/
  00 Cover and Index.docx          tier 1   one page: counsel details, what is attached, read times
  01 Counsel Brief.docx            tier 1   for the lawyer: the questions, in order
  02 Founders Summary.docx         tier 1   for the owners: one page, plain words
  03 Full Questions.docx           tier 2   every question in full
  04 Suggested Drafts.docx         tier 2   wording for counsel to mark up
  05 Status Update.docx            tier 2   tracker status and what is live
  06 Partner Summary.docx          tier 2   plain guide by topic for a second reader
  07 Sources and Checks Log.docx   tier 2   checks that ran and did not run
  08 Research - <topic>.docx       tier 2   one sourced note per topic (09, 10, ... for more)
  manifest.json                    word counts, read times, labels (do not send)
```

**Tier 1 is built first, tier 2 after.** The briefs are built, then the checks gate runs, then the full-detail files, and the cover last because it reads the other files' sizes. If the gate fails, the briefs exist but nothing else is built. Read 00, 01 and 02 first (about half an hour). Everything else is reference.

### Expected output

The excerpts below come from a real build with invented data (the fictional Hartwell Bakery). Your files will carry your business's facts; the layout is the same. Each one is AI preparation, not legal advice.

**Try the sample.** The whole built package ships with the skill: [`samples/hartwell-bakery/package/`](skills/counsel-brief/samples/hartwell-bakery/package) holds the nine Word files to open, and [`hartwell-bakery.json`](skills/counsel-brief/samples/hartwell-bakery/hartwell-bakery.json) is the one data file they were built from. The tests rebuild it, so it always matches the scripts.

**00 Cover and Index.** One page for counsel.

```text
HARTWELL BAKERY: COUNSEL PACKAGE, prepared 2026-12-02
CONFIDENTIAL: for the company's lawyer and the owners only. Preparation, not legal advice.

Conflict check  Parties: Hartwell Bakery; supplier Plains Mill Co.; delivery service Quick Route
Lawyer          Alex Smith, Smith & Jones LLP
Contact         asmith@example.com, 555-0134
Meeting         Thu 2026-12-10, 10:00 CT, video call
Matter          Supplier contract and allergen wording
Scope           One-hour consult
Budget          [OWNER SAYS] Up to one hour, then decide
Owners want     [OWNER SAYS] Know if the flour contract auto-renews; Fix the allergen wording; A cost range
Owners bring    Signed flour contract; Delivery agreement; Last three label proofs

Privilege marking
[AI DRAFT] Wording for counsel to accept or reject: "Confidential. Prepared by the company to
get legal advice from its lawyer. Whether any privilege applies is for counsel to decide."

What is attached, in reading order
File                          Tier  Read   Label             Job
00 Cover and Index.docx       1     5 min  FACT              This page
01 Counsel Brief.docx         1     5 min  FACT, OWNER SAYS  Questions by topic; ASK TODAY rows first
02 Founders Summary.docx      1     5 min  OWNER SAYS        Plain-words page: what the owners were told
03 Full Questions.docx        2     5 min  FACT, OWNER SAYS  Full wording and background
...
```

**01 Counsel Brief.** Page 1 is the front sheet:

```text
Hartwell Bakery   Consult: Thu 2026-12-10, 10:00 CT, video call   Prepared: 2026-12-02
Lawyer: Alex Smith, Smith & Jones LLP
Matter: Supplier contract and allergen wording
Owners want: Know if the flour contract auto-renews; Fix the allergen wording; A cost range

READ FIRST
1. Top questions (ASK TODAY: 1)
   Q3  Does the flour supply contract renew itself, and by when must we give notice?
2. Changed since the old documents (2; see Stale statements)
   R1  Online ordering is live (launched Oct 12)
   R2  Delivery service agreement signed Oct 20
3. Could not verify
   NOT FOUND: 2 cell(s)    REPORTED only (not tested by us): 1 cell(s)    Checks not run: 1

Consult agenda: ASK TODAY 1 | IF TIME 1 | BY EMAIL 1.
```

After the front sheet, each question is a row in the five-column register:

```text
Question                      Open sub-questions   Decisions we made   Live or not live        Issues and status
Q3 | URGENT | ASK TODAY |      Is written notice     None recorded.      SEEN LIVE               #9 OPEN
[FACT]                         by email valid?                          2026-12-02 | signed     (review flour contract)
Does the flour supply          Can we renegotiate                       contract, clause 4
contract renew itself...?      price first?                             Renews for 2 years unless
                                                                        notice is given 60 days
                                                                        before the term ends.
```

**02 Founders Summary.** One portrait page in plain words:

```text
FOUNDERS SUMMARY - Hartwell Bakery
Prepared 2026-12-02. Private, for the owners only. This helps you get ready for your lawyer.
It is not legal advice.

What this is
The same facts your lawyer gets, in plain words. Meeting: Thu 2026-12-10, 10:00 CT, video call.
To ask on the call: 1. If time allows: 1. To send by email: 1.

Do this next
1. Find the signed flour contract and bring it (Owner, by Dec 9)
2. Send counsel the signed delivery agreement (Co-owner, by Dec 8)

Decisions only you can make
- Which allergen wording do we use until the lawyer replies?

What looks off
- Task 14 is ticked done, but the website has no allergen notice

Bring to the meeting
- Signed flour contract  - Delivery agreement  - Last three label proofs
```

**03 to 08 and up.** Every full-detail file opens with the same three lines: its dominant label and what it means, one line with the business, matter, date and lawyer, and the not-legal-advice line.

```text
[FACT] checked by a person or script, with date and method
Hartwell Bakery | Supplier contract and allergen wording | 2026-12-02 | Alex Smith
Preparation, not legal advice. Every legal reading is a question for counsel.
```

### What each document contains

| File | Reader | Sections, in order |
| --- | --- | --- |
| 00 Cover and Index | Counsel | Title and confidentiality line. Counsel details table (conflict check first, because a firm needs it earliest). Draft privilege legend for counsel to accept or reject. Index of every file with tier, read time, label and job. Start line ("read 00, 01, 02 first"). The four labels explained. Whether the checks gate passed. |
| 01 Counsel Brief | Counsel | Front sheet: counsel strip, top ASK TODAY questions (at most seven), what changed since the old documents, what could not be verified, consult agenda counts. Then: checks that ran and did not run (pasted from `run_state.py report`), the register (one table per topic, five columns, ASK TODAY rows first), coverage of the standard topics (raised, checked free, not raised), stale statements as a redline table, live snapshot, not found or not verified. |
| 02 Founders Summary | Owners, and counsel | What this is, do this next (at most five), decisions only the owners can make, what looks off, bring to the meeting, and the plain-word labels explained once. Same Q numbers as the brief. |
| 03 Full Questions | Counsel | One section per question: question and label, priority and plan, background, open sub-questions, decisions made, update notes, live or not live (label, date, source), linked issues. |
| 04 Suggested Drafts | Counsel | Each draft with its question, status (DRAFT, APPROVED or PUBLISHED), the wording and its source. Then the same redline table as the brief. Every draft is `[AI DRAFT]` until counsel marks it approved. |
| 05 Status Update | Counsel | One table: question, live label, check date, linked issues and their state. Generated, so it cannot disagree with the brief. |
| 06 Partner Summary | A second reader at the firm | One section per topic: question count, one plain paragraph (written by an agent), and the questions in that topic with their plan. |
| 07 Sources and Checks Log | Counsel | Checks that ran and did not run, counts of what could not be verified, the standard-topics table, the not-found list, the reading log. Generated. |
| 08 and up, Research | Counsel | One file per topic: topic, linked questions, verdict, check date, the agent's note, and a source list. The note text is written by an agent; the banner and sources are added by the script. |

**Every row is labeled with where it came from.** Four words, in brackets: `[FACT]` (checked, with date and method), `[OWNER SAYS]` (told to us, not checked), `[AI RESEARCH]` (a sourced reading by an AI, not a lawyer's), `[AI DRAFT]` (suggested wording, not approved until marked APPROVED). The six live labels map into them: SEEN LIVE, DEPLOYED, CODE SHOWS and NOT LIVE count as FACT; REPORTED counts as OWNER SAYS; NOT FOUND stays its own word. A tint sits behind the word, but the word carries the meaning, so black-and-white prints still read.

**The redline is a table.** Each stale statement gets a row: where it appears, the old wording struck through, the new wording underlined, the source and date, and an Accept or Reject column for counsel. The skill does not edit your old documents and does not write Word tracked changes.

**How it is built.** The lead agent writes the rows once as one JSON file, then runs `build_package.py DATA.json OUTDIR --work WORKFOLDER`. Both briefs and every full-detail file read that one file, so a number never differs between them. A missing field is written as "None." or "Not found." and printed as a warning; the lead fixes every warning before handing over. `build_docs.py` builds only the two briefs when that is all you need, and `--html` adds an HTML copy of the founders page if owners want to read it on a phone. The Word files are written directly by the scripts, with nothing to install.

**Before you send it.**

1. Open the Word files in Microsoft Word and check they open without a repair message.
2. Run `privacy_scan.py --counsel DATA.json` on the folder. Counsel's contact details are allowed on the cover and brief page 1 and flagged anywhere else. A person reads every hit.
3. Fill in the counsel details yourself: the skill never invents a lawyer, a budget, or privilege wording. The cover's privilege legend is a draft for counsel, not a claim that anything is privileged.
4. Keep owner-only notes in the work folder. The build warns about any file in the package folder that is not part of the layout.
5. Send counsel a zip of the folder without `manifest.json`.

**License.** MIT, the same as this repository. The license text ships inside the skill folder ([`LICENSE`](skills/counsel-brief/LICENSE)), so it travels with a skill-only install. The sample business, Hartwell Bakery, is invented.

**Limits.** No lawyer has tested this layout yet. The read-time rate (200 words a minute) is a guess. The conflict-check line holds the owners' names, so the skill asks for the owner's yes before filling it.

## How it works

### counsel-brief

Two kinds of work, kept apart because they cost very differently. **Scripts are free** (standard-library Python, no model). **Helper agents cost about 100,000 tokens each** before they read a word. So scripts do every check that is mechanical, and a helper is started only for reading and judgment.

```text
 YOUR DOCUMENTS + tracker + live site + code
        |
  1 intake (ask the owner once: format, frankness, consult date, token limit)
        |
  2 evidence ............... tracker_evidence.py (free): status and evidence for
        |                     every named item; items the documents never name
        |                     (--label, --related, --search, --since); what each
        |                     merged change says shipped; the last comment on each
        |                     closed item; stated statuses the tracker contradicts
        |
  3 facts sheet ............ facts-checker (1 helper): reads the evidence file's
        |                     change notes and last comments first, then the live
        |                     pages and deploy list; every row cites an item or
        |                     change number
        |
  4 scan ................... scan_pack.py (free) picks the setting:
        |                     LEAN   lead reads, no readers (under 100,000 chars)
        |                     MIDDLE three readers, whole documents (the start)
        |                     FULL   a reader per chunk; OFFERED, and recommended,
        |                            when any scan signal trips
        |
  5 chunk and log .......... reading_log.py (free)
  6 reading pass ........... stale-statement-auditor readers: stale statements,
        |                     decisions, claims the facts sheet does not cover
        |                     (upgrade to Full: thin_chunks.py lists the chunks
        |                     to re-read; nothing else is read twice)
        |
  7 write both documents ... counsel brief (five columns) + founders summary
        |
  8 check, decide, ask ..... privacy_scan.py (free); the lead records the optional
        |                     checks it thinks are needed (run_state.py need) and
        |                     MUST ask you about each; run_state.py gate blocks
        |                     delivery until you answer
        |                     OPTIONAL: fix-confirmer, cold review, specialists,
        |                                general-counsel ranking
  9 review ................. carry_check.py fails while a scripted finding is
        |                     missing from the written result; privacy re-scan;
        |                     your picked independent reads
 10 deliver ................ both documents list which checks ran and which did not
```

**What each script does**

| Script | Free check |
| --- | --- |
| `tracker_evidence.py` | Status and evidence for every `#N` the documents name; the last comment on each closed item; what each merged change says shipped (change notes); items the documents never name (`--label`, `--related`, `--search`, `--since`); statuses a document states that the tracker contradicts; digests of item text |
| `scan_pack.py` | Sizes the pack and picks Lean, Middle or an offer of Full |
| `coverage_check.py` | The standard topics (policies, GDPR, transfers, VAT, EU AI Act, licenses, notices, security contact, unsubscribe links, absolute claims, trial-day mismatches) checked from a checkout and a site; a word found is a lead, a word missing is a finding |
| `thin_chunks.py` | After a Middle run, lists the chunks the readers found little in, so an upgrade to Full reads only those |
| `reading_log.py` | Cuts documents into about ten-page chunks and keeps the log; same-named files stay separate |
| `privacy_scan.py` | Emails, phone numbers, street addresses, keys and tokens, masked in its output; reads Word files; lets counsel's contact details appear only on the cover and brief page 1 |
| `run_state.py` | The run record: setting used, tokens, which checks ran, which the legal assistant thinks are needed, the gate, and the "checks that did not run" block both documents carry |
| `carry_check.py` | Fails when a finding the scripts printed is missing from the written result |
| `build_docs.py` | Builds the counsel brief and the founders summary from one JSON file, so counts and labels match in both |
| `build_package.py` | Builds the whole package: the two briefs first, then the checks gate, the full-detail files, and a one-page cover with counsel details and read times |
| `score_run.py` | Scores a run against a known-answer key (for testing the skill itself) |

**Where the files go.** A run keeps its work in one folder: the facts sheet, the reading log, the evidence output, each reader's tables (one file per chunk), the drafts and `manifest.json`. Because nothing is held only in a chat, a check you skipped can be run later against the saved files, and `run_state.py stale` shows whether the inputs changed since.

**Known limits.** The status check can flag a status word that sits near an item number but belongs to another item (it flagged #4185 once in error). An item that nobody labeled, no document names, nothing has touched since, and whose title shares no search word is not found. Whether a change merged into dev has reached production cannot be proved from the tracker when changes reach main as squashed batches; the facts checker uses the release notes' list of included changes. `run_state.py level --tokens N` adds N to the running total.

**What the lead must do.** It decides which optional checks the package needs and records each with the evidence. It must ask you about every one it thinks is needed, and it cannot deliver until you have answered. It never reviews its own documents.

### patent-prep

1. Hashes the files you select. It reads nothing else in the matter.
2. Builds evidence rows labeled documented, reported, inferred, conflicting or missing.
3. Asks you five questions about the invention, one at a time.
4. Writes the counsel update and evidence table.
5. On request, opens a prior-art search after you type `yes` in your own terminal.
6. On request, checks a U.S. provisional filing package. You sign, pay and submit.

It starts no helper agents. The cost figures below are for `counsel-brief` only.

### trademark-prep

1. Hashes the files you select. It reads nothing else in the matter.
2. Builds evidence rows labeled fact, owner's word, AI research or AI draft, for first use, specimens, domains, handles and state filings.
3. Asks you five questions about the mark, one at a time.
4. On request, a helper agent runs the search queries you approved, one by one, and records each hit with its URL and fetch date.
5. Ranks similar marks as questions for counsel. It never says whether they would be confused.
6. Writes the counsel update, evidence table and conflict table, and checks a U.S. filing checklist. You or counsel sign, pay and submit. Fees and dates print as [VERIFY] unless fetched from the official site in the run.

## What a run costs

Measured on test runs on December 2, 2026. Tokens are the total across the lead and its helpers. Your figures depend on the model, the size of the material and how much of the tracker and code a run opens, so treat these as a guide.

**The main fact: every helper agent costs about 100,000 tokens before it reads anything.** Cost follows the number of helpers, not the amount of text. Even the lead alone, reading a few documents, used about 170,000 tokens. A token limit below about 300,000 is not reachable with this skill; plan on 100,000 tokens per helper you allow, plus the lead.

| Case | Helpers | Time | Tokens | Found (of 17 known facts) |
| --- | --- | --- | --- | --- |
| Small, no tracker: 7 short files (a made-up bakery) | 3 | About 8 minutes | About 300,000 | 9 of 9 |
| Review of one finished brief (planted errors) | 0 | About 4 minutes | About 170,000 | 5 of 5 |
| Large, with tracker and code: 7 documents (about 170,000 characters), 51 tracker items named, live site, deploy list, code. Many helpers | 11 to 14 | 13 to 25 minutes | 1,300,000 to 1,600,000 | 14 to 15 |
| Same large case, **Middle** (the default): three readers by whole document, one facts helper, no optional checks | 4 | About 18 minutes | About 880,000 | 13 (and 1 partial) |
| Same large case, **Middle** with the carry check | 4 | About 10 minutes | About 795,000 | 10 (and 1 partial) |
| Same large case, **Middle then upgrade to Full** (3 thin chunks re-read, code check on 12 items); upgrade step only | 4 | About 7 minutes | About 570,000 (total with Middle about 1.37 million) | 10 (and 1 partial): no gain |
| Same large case, **Middle** with change notes and last comments on the facts sheet | 4 (plus 1 started by mistake) | About 18 minutes | About 856,000 | 14 (and 1 partial) |
| Same large case, few helpers: the lead reads all 11 chunks itself, one helper for the site and tracker | 1 | About 9 minutes | About 470,000 | 9 |
| A 33-file software repository (open-source tool), 400 tracker items, with reviews | 14 | About 14 minutes | About 2,000,000 | Not scored (no answer key) |

**Three settings.** A free scan (`scan_pack.py`) picks the starting point from the size of your documents and tracker. **Lean**: the lead reads everything, no reader helpers (documents under about 100,000 characters). **Middle** (the default): three readers, one facts helper. **Full**: a reader per chunk, plus a code check and an independent review. When the scan trips any signal (a large pack, many tracker items named, many done items with no linked change, or stated statuses that differ from the tracker) the skill asks you once whether to run Full, lists it first and recommends it. Middle is for packs under every limit. Middle was measured four times before the change-notes fix: 13, 13, 13 and 10 of 17 known facts, at 790,000 to 880,000 tokens a run. After the fix it scored 14 in one run at about 856,000 tokens, level with Full (14 or 15). One run is not an average; expect 10 to 14 until more runs are in.

**The trade-off.** On the large case, Middle cost about 40 percent less than the many-helper runs and found 1 or 2 fewer facts (13 against 14 or 15). With one helper the cost fell by about two thirds and the time by about half, but the facts found dropped to 9. The lead, reading everything itself, skipped the items the old documents did not name and missed several status changes. A cheap run is a shallow run. The skill therefore offers the extra checks to you with their cost, and the package lists every check that did not run.

Writing both documents and any optional check (fix-confirmer, cold review, specialists, general-counsel ranking) add about 100,000 tokens each on top of these figures. Set a token limit at intake; the lead reports the running total after each batch of helpers.

## What it looks like

<details>
<summary>Compatibility at a glance</summary>

| Skill | Claude Code | Claude app | Codex | ChatGPT | Other agents |
| --- | --- | --- | --- | --- | --- |
| brief | ✔ | ✔ | ✔ | ✔ | ✔ |
| compliance-check | ✔ | ✔ | ✔ | ✔ | ✔ |
| counsel-brief | ✔ | ◐ | ✔ | ◐ | ✔ |
| legal-response | ✔ | ✔ | ✔ | ✔ | ✔ |
| legal-risk-assessment | ✔ | ✔ | ✔ | ✔ | ✔ |
| meeting-briefing | ✔ | ✔ | ✔ | ✔ | ✔ |
| patent-prep | ✔ | ◐ | ✔ | ◐ | ✔ |
| review-contract | ✔ | ✔ | ✔ | ✔ | ✔ |
| signature-request | ✔ | ✔ | ✔ | ✔ | ✔ |
| trademark-prep | ✔ | ◐ | ✔ | ◐ | ✔ |
| triage-nda | ✔ | ✔ | ✔ | ✔ | ✔ |
| vendor-check | ✔ | ✔ | ✔ | ✔ | ✔ |

</details>

The examples below are short samples of each skill's output, with invented data. The `counsel-brief` example uses one invented business, **Hartwell Bakery**. No skill here sends, posts, signs or shares anything on its own; every output is a draft for you and your lawyer.

<details>
<summary><code>counsel-brief</code>: a five-column register a lawyer can read in one pass</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents full

> **Limits.** Claude app and ChatGPT: Works from files you upload and runs the stages in order, with no helper agents. It cannot open your tracker, code or live site, so those facts are labeled reported, and the helper scripts need a local machine.

**Use it when:** You have a lawyer consult, a launch, or a partner or funding review coming, and your legal questions are spread over old notes, contracts and a task list.

**Try:** `Build a legal package from the Hartwell Bakery folder for Thursday's lawyer consult.`

**Skip it when:** You need a policy drafted or reviewed. Use `legal-docs` in the hardening pack.

Example output, invented data (fictional business). This is AI preparation, not legal advice.

```text
COUNSEL BRIEF: Hartwell Bakery            Status as of 2026-12-02 · confidential

Q3  URGENT  Flour supply contract renews itself
Open sub-questions   Is written notice by email valid? Can we renegotiate price first?
Decisions we made    None recorded. (NOT FOUND)
Live or not live     Contract in force; renews for 2 years unless notice is given
                     60 days before the term ends, about December 30, 2026.
                     (SEEN in the signed contract, checked 2026-12-02)
Issues and status    Task 9 "review flour contract": open

Q5  SOON    Allergen wording on labels and website
Open sub-questions   Which wording does the law require for our kitchen?
Decisions we made    Two decisions disagree. Owner, Sept 2: "May contain nuts".
                     Co-owner, Nov 18: "Made in a kitchen that handles nuts".
                     The owners pick.
Live or not live     NOT LIVE: the website has no allergen notice. Task 14 is
                     ticked done with no proof.
Issues and status    Task 14: marked done, no evidence

Stale in the September summary
- "Online ordering is not live yet" -> launched October 12 (page text seen)
- "Nothing signed with the delivery service" -> agreement signed October 20
Removed before sharing: the owner's home address (1 place)
```

</details>

<details>
<summary><code>patent-prep</code>: dated evidence and open questions for patent counsel</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents full

> **Limits.** Claude app and ChatGPT: Works from files you upload. The checks, the Word export and the search approval need a local machine.

**Use it when:** You are about to talk to a patent attorney about something you built.

**Try:** `Prepare the greenhouse sample matter for patent counsel.`

**Skip it when:** You want claims drafted or a patentability opinion. Ask a patent attorney.

Example output, invented data. This is AI preparation, not legal advice.

```text
COUNSEL UPDATE: Zoned irrigation controller
Priority questions
1. Which of these differences should be searched first? (Evidence: E1, E5, E6, E7)
2. Does the March demo affect filing options? Missing: demo date and content (Evidence: X3)
3. What contribution record do you need? (Evidence: E8)
```

</details>

<details>
<summary><code>trademark-prep</code>: dated first use, a search you approve and open questions for trademark counsel</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents full

> **Limits.** Claude app and ChatGPT: Works from files you upload. The checks, the Word export and the search approval need a local machine, and the search needs web access.

**Use it when:** You have a name or logo and are about to talk to a trademark attorney.

**Try:** `Prepare the Larkspur sample matter for trademark counsel.`

**Skip it when:** You want to know whether a name is safe to use or will register. Ask a trademark attorney.

Example output, invented data. This is AI preparation, not legal advice.

```text
COUNSEL UPDATE: BRINDLEWICK
Search so far: 3 similar marks recorded, 1 of them UNVERIFIED. This search cannot show that the mark is clear.
Priority questions
1. Does the 3 June 2025 shipped order count as first use in commerce for class 21? (Evidence: E2, E3)
2. The app is only planned. Should class 9 be filed on an intent-to-use basis, or left out? (Evidence: E7)
Closest marks to read first
C1 BRINDLE WICK: Candles and mugs are often sold together as gifts. Does counsel see the goods as related?
```

</details>

<details>
<summary><code>brief</code>: today's, one topic's or one incident's legal picture on a page</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You want to know what needs legal attention today, where you stand on one subject, or what to do after an incident.

**Try:** `Brief me: anything legal due in the next 30 days in my contracts folder?`

**Skip it when:** You need the full package for a lawyer consult. Use `counsel-brief`.

Example output, invented data. This is AI preparation, not legal advice.

```text
Act now
- Hosting agreement: notice needed by 2027-01-30 (section 9.2).
For a lawyer
- A customer wrote "my attorney will be in touch". What should we keep and not say?
Not found
- Signed copy of the design contractor agreement.
```

</details>

<details>
<summary><code>compliance-check</code>: spot the issues in a plan before you act</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You are planning a campaign, feature or process and want to know what to check first.

**Try:** `Compliance check: we want to text past customers a holiday discount.`

**Skip it when:** You need a ruling that something is legal. Ask a lawyer.

Example output, invented data. This is AI preparation, not legal advice.

```text
Lawyer before you start
- Did these customers agree to texts? The signup form asks for email only.
Fix or confirm first
- Add opt-out wording to the message.
Not found
- Where the customers live.
```

</details>

<details>
<summary><code>legal-response</code>: a draft reply to a message with legal weight</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You got a data request, complaint, demand, takedown or vendor notice and need a reply drafted.

**Try:** `A customer emailed asking us to delete their data. Draft the reply.`

**Skip it when:** You were served court papers. Call a lawyer and your insurer.

Example output, invented data. This is AI preparation, not legal advice.

```text
DRAFT - not sent
Hi [NAME], we received your request on 2026-12-18. To protect your account,
please reply from the email address on your orders.
Before you send: confirm which vendors hold this person's data (Not found).
```

</details>

<details>
<summary><code>legal-risk-assessment</code>: rank legal worries and pick what to handle first</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You have several legal worries and need to know which to take to a lawyer first.

**Try:** `Rank these: no contractor agreement, old privacy policy, a late-paying client.`

**Skip it when:** You want odds of winning a dispute. Ask a lawyer.

Example output, invented data. This is AI preparation, not legal advice.

```text
Risk: If the freelance developer disputes ownership, we may not own our app code.
Evidence: invoices only; no written assignment found.
Likelihood: Unknown. Impact: High. Next: Lawyer soon.
```

</details>

<details>
<summary><code>meeting-briefing</code>: walk into a meeting with legal stakes prepared</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You have a negotiation, dispute or other meeting with legal stakes coming up, or just had one.

**Try:** `Brief me for Wednesday's lease call with our landlord.`

**Skip it when:** A lawyer is running the meeting and has prepared you.

Example output, invented data. This is AI preparation, not legal advice.

```text
Call with landlord, 2027-01-06
Where things stand: renewal notice due 2027-01-31 (lease s.3).
They want: Not found.
Do not agree to: any change to the personal guarantee without a lawyer.
```

</details>

<details>
<summary><code>review-contract</code>: flagged clauses and questions before you sign</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You are about to sign, renew or end a contract.

**Try:** `Review this vendor agreement. We are the customer.`

**Skip it when:** You want the contract redlined or negotiated for you. Ask a lawyer.

Example output, invented data. This is AI preparation, not legal advice.

```text
s.7 "Customer's liability shall be unlimited" - Ask a lawyer.
You have no cap; s.8 caps theirs at one month's fees.
s.2 Renews yearly unless notice 60 days before 2027-12-31: send by 2027-11-01.
```

</details>

<details>
<summary><code>signature-request</code>: check a document, then ask before it goes out</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** A document is ready to send for signature, or one arrived for you to sign.

**Try:** `Is this statement of work ready to send for signature?`

**Skip it when:** The terms are still being negotiated.

Example output, invented data. This is AI preparation, not legal advice.

```text
Not ready to send
- Exhibit B is named in section 1 but Not found.
- Client is "Bright Co"; legal name Not found.
```

</details>

<details>
<summary><code>triage-nda</code>: a fast sort of an NDA, never an approval</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** An NDA arrived and you want to know if it needs attention.

**Try:** `Triage this NDA. We are sharing our product plans.`

**Skip it when:** You want a clause-by-clause read of a larger agreement. Use `review-contract`.

Example output, invented data. This is AI preparation, not legal advice.

```text
Get a lawyer before signing
s.6 liability: "Recipient shall be liable for all damages" binds only you.
s.4 renews yearly unless notice 30 days before the anniversary. Start date Not found.
```

</details>

<details>
<summary><code>vendor-check</code>: what you signed with a vendor and what is missing</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You are about to renew, leave or share data with a vendor.

**Try:** `Vendor check: our payroll provider.`

**Skip it when:** You want a security audit of the vendor.

Example output, invented data. This is AI preparation, not legal advice.

```text
Lawyer needed
- Payroll vendor holds employee bank details. Data processing terms: Not found.
- Renews 2027-06-01; notice 90 days: send by 2027-03-03.
```

</details>

## Related

The `legal-docs` skill in [`hardening`](../hardening) drafts or reviews policies. This pack prepares the package a lawyer reviews.
