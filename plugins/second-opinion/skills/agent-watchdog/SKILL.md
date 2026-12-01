---
name: agent-watchdog
description: >
  Watch, babysit, audit, review, compare or repair another agent's work.
  Use when given a Codex session ID, a Claude Code session or transcript, a
  chat or thread link, a PR, a branch, a log, or a pasted run summary.
  Monitors the run until it is done or blocked, reconstructs what the user
  actually asked for, checks the real changes and verification, reports gaps
  with labels, and fixes only when the user authorizes it.
---

# Agent Watchdog

Another agent did, or is doing, some work. Your job is to find out what it
was asked to do, what it really did, and where the two differ. The user's
request is the yardstick. The agent's own summary of its work is a claim to
check, not evidence.

This skill is for someone else's run. To review your own current work, use a
normal review instead.

## Pick a mode

Read the user's wording and choose one:

| Mode | When the user says | Edits allowed |
| --- | --- | --- |
| Watch | "keep an eye on", "babysit", "tell me when it finishes" | None |
| Audit | "check", "review", "did it do what I asked" | None |
| Audit + fix | "check and fix", "clean up after it" | Narrow fixes for clear gaps only |
| Compare | several sessions or agents on one request | None unless also asked to fix |

If it is unclear whether you may edit, audit only and list what you would
fix.

## 1. Find the target

List every artifact you were given: session IDs, transcript paths, thread
URLs, PRs, branches, commits, CI runs, issues, chat links, pasted text.

Resolve each one with whatever the host offers: thread or history tools,
local transcript files, git logs, GitHub tooling, or the pasted content.
Prefer the primary source to someone's summary of it.

- **Still running, and the user wants it watched**: check back at a sensible
  interval until it finishes, gets blocked, goes stale, or waits on a person
  or outside system.
- **Cannot resolve an artifact**: ask the user for the missing ID or path.
- **Only pasted text available** (for example in a chat app without repo
  access): audit the text you have and mark every claim you could not check.

## 2. Reconstruct what was owed

Before judging anything, write down:

- The original request, and any scope changes the user made later.
- Stated constraints: branch rules, "do not edit" instructions, deadlines,
  versions, required checks, design, security or privacy limits.
- Unstated expectations a user would still hold, for example passing checks, working behavior,
  screenshots, review replies, status updates.
- What the agent finally claimed, and any limits it admitted.

## 3. Check the evidence

- Read the changed files and the unchanged code around them.
- Inspect `git status` and the diff. Never revert work that is not yours to
  touch.
- Compare commands the agent says it ran with their real output, where you
  can see it.
- Look at failing or skipped tests, CI logs, screenshots, review comments,
  deploy output and stack traces.
- For PR or review work, confirm open threads and CI state in the source
  system when your tools allow it.
- For UI work, prefer a screenshot or browser check over a description.

Label every finding with exactly one of:

- **Gap**: requested behavior is missing or partial.
- **Bug**: likely broken, or a regression.
- **Verification miss**: could be correct, yet nothing solid shows it.
- **Scope drift**: an unrelated change, or a constraint that was ignored.
- **No issue**: a concern you checked that is already handled, with the
  evidence.

## 4. Repair (only when authorized)

- Fix only gaps the evidence supports.
- Leave unrelated local changes alone. No branch operations unless the user
  asked for that specific one.
- Follow the repo's existing patterns and add targeted tests.
- After each meaningful fix, rerun the smallest check that proves it.
- If a fix needs a product decision, credentials, a destructive step or a
  large rewrite, stop and report it instead of guessing.

## 5. Report

Lead with the outcome. Keep it short and easy to scan, and name exact files,
commands, PRs and thread IDs. Use these labels:

- **Status**: done, blocked, stale, or still running.
- **Requested**: what the user asked for, including later changes.
- **Observed**: what the agent changed, claimed and verified.
- **Gaps**: findings, each with its label.
- **Fixes made**: files changed and how each fix was validated. Leave this
  out for an audit with no edits.
- **Remaining risk**: anything unverified, and anything waiting on CI,
  review, deploy or a person.

For Compare mode, add one line per session on how it measured against the
shared request, then the differences that matter and which result to keep.

## Example

The user writes: "Codex session 7f3c… was meant to add rate limiting to the
login endpoint. It says it's done. Check it."

```text
Status: done (session ended), but the request is not fully met.
Requested: rate-limit POST /login to 5 tries per minute per IP, with a test.
Observed: added middleware in src/auth/limit.ts and wired it in
  src/auth/routes.ts. Claimed "all tests pass".
Gaps:
  - Gap: limit applies per user name, not per IP as asked.
  - Verification miss: no new test; the run log shows `npm test` was
    never executed after the last edit.
  - Scope drift: reformatted src/auth/session.ts (unrelated).
  - No issue: 429 response body matches the API style guide.
Remaining risk: CI has not run on the branch; per-IP behavior unproven.
```
