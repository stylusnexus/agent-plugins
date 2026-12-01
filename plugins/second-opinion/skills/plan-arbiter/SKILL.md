---
name: plan-arbiter
description: >
  Judge two or more competing implementation plans and return one plan to
  execute. Use when asked to compare, cross-review, merge, rank or choose
  between plans, including plans written by different agents such as Codex
  and Claude Code, supplied as session IDs, transcripts, plan files, PR
  descriptions or pasted text. Returns a short decision memo with a verdict
  of Adopt, Hybrid or Revise first.
---

# Plan Arbiter

Several plans exist for the same job. Your task is to decide which one the
user should run, or which parts to combine, and to say why in a memo the user
can act on. You arbitrate; you do not implement unless the user already asked
for execution (see [Approval](#approval)).

With only one plan, this skill is the wrong tool: review that plan on its own
merits instead.

## 1. Gather every plan

A plan may be a file on disk, text in the chat (including earlier messages), or a
reference to a session, transcript, pull request, review comment or visual plan.

- Go to the original source when you can reach it. Summaries drop
  assumptions, and dropped assumptions are where plans differ most.
- If a source cannot be reached, work with what you have and list the
  missing piece as a risk in the memo.
- When the user wants you to hold off until an unfinished plan is complete,
  keep checking until it is finished or clearly stuck.
- Pasted text alone is enough to produce a verdict. Say which claims you
  could not check against real code.

## 2. Extract comparable facts

Reduce each plan to the same set of facts so they can be lined up side by
side:

| Fact | What to record |
| --- | --- |
| Goal and boundaries | What it sets out to deliver and what it leaves out |
| Assumptions | What it takes as true; open questions it raises or ignores |
| Surfaces touched | Files, modules, APIs, data, UI, user flows |
| Order | The sequence of steps and what each depends on |
| Testing | How it proves the change works |
| Exposure | Migrations, irreversible steps, rollback path |
| Cost | Size, complexity, and what kind of executor it needs |

Length earns nothing. A plan scores higher when it names real code, states
its tradeoffs openly, and has steps someone could start on today.

## 3. Cross-check

Test each plan against four things:

1. **The request.** Does it solve what the user asked, not a neighbouring
   problem?
2. **Reality.** Check claims against whatever you can open, including the code, its docs and tests,
   screenshots or external systems the plan relies on. Note claims that do
   not match.
3. **Weak spots.** Hidden dependencies, missing tests, risky ordering, vague
   steps, added scope, choices that cannot be undone.
4. **Complements.** Strengths one plan has that another lacks, such as a
   cleaner design in one and a better test path in the other.

For large plans or a large codebase, you may hand independent checks to
subagents, for example a technical pass and a product-fit pass, then
reconcile their findings yourself.

## 4. Rank

Apply these criteria in this order. A later criterion only breaks ties left
by the earlier ones:

1. Correct, and fits the request.
2. Rests on things that exist in the project, not assumed ones.
3. Simplest first implementation that keeps later options open.
4. Stronger validation and rollback.
5. Lower execution cost in time and tokens, considered only once quality is
   acceptable.

Keep two questions apart: which plan is best, and who should carry it out. A
strong plan can be fine for a cheaper executor to run.

## 5. Decide

Pick exactly one verdict:

- **Adopt**: one plan wins and runs mostly as written.
- **Hybrid**: build from named parts of more than one plan.
- **Revise first**: every plan misses a key constraint or depends on a
  decision nobody has made. Send it back with the specific gap.

## 6. Write the memo

One short memo, using these labels so it lines up with the pack's example:

- **Decision**: the verdict, and which plan or parts.
- **Why**: the evidence that decided it and the tradeoffs accepted.
- **Execution**: ordered steps, each naming the files or surfaces it touches.
- **Borrowed**: pieces kept from the plans that lost.
- **Rejected**: ideas dropped, each with its reason.
- **Verification**: checks required before calling it done: tests, browser
  checks, screenshots, CI, review, deploy.
- **Executor**: the recommended agent or model tier, and why.

## Approval

Arbitration is read-only. Do not edit files while comparing plans.

- If the user already asked for the work to be carried out and the chosen
  path is unambiguous, state the verdict in a line or two, then proceed.
- Otherwise stop at the memo and wait for the user to approve.

## Example

The user pastes two plans for adding CSV export to a reports page. Plan A
(from Codex) adds a server endpoint that streams rows and reuses the existing
report query. Plan B (from Claude Code) builds the CSV in the browser and has
a thorough test list, but loads every row into memory.

A short check of the repo shows reports can reach 200,000 rows, so Plan B's
browser approach will stall on large reports.

```text
Decision: Hybrid. Plan A's server streaming, Plan B's test list.
Why: Plan B holds every row in memory; real reports reach 200k rows.
  Plan A reuses reportQuery() in src/reports/query.ts, so no new SQL.
Execution:
  1. Add GET /reports/:id/export.csv in src/reports/routes.ts (Plan A).
  2. Stream rows via reportQuery() with a cursor (Plan A).
  3. Add the Export button in src/reports/ReportPage.tsx.
  4. Add tests for quoting, empty reports and permissions (Plan B).
Borrowed: Plan B's edge-case tests and its button placement.
Rejected: Plan B's in-browser CSV builder (memory); Plan A's new
  export-jobs table (not needed for a first version).
Verification: unit tests, one 200k-row export timed locally, CI green.
Executor: a mid-tier coding model; the hard choice is already made.
```
