---
name: repo-status-report
description: Use when the user asks for a weekly, monthly or quarterly status report, progress update or "what shipped" summary based on a code repository. Not for a list of what is open right now, and not for a one-line status at the end of a reply.
---

# Repo Status Report

A report a non-engineer can read, about one repository and one period, where every claim can be checked.

Usage: `repo-status-report [weekly | monthly | quarterly] [repo path or owner/name] [--markdown [file]]`. Default: monthly, current repo, report in the reply.

## Gather

Read only. Do not fetch, commit or post.

1. Get the repository name from its git remote: run `gh repo view --json nameWithOwner,isPrivate` inside the folder, or pass `owner/name` to it. Do not assume the organization from the folder.
2. Set the period: 7, 30 or 90 days ending today. The period includes today. State both dates.
3. Read from GitHub, not the local checkout: merged PRs, closed and opened issues, releases, runs on the default branch, open PRs, open security alerts, and traffic or download figures if readable. Raise list limits so no result is cut off.
4. If a source fails or needs access you do not have, say so under "Not checked". A failed query is not a zero.

Without `gh`, use local git history and say that issues, PRs and CI were not read.

## The output IS this

Sections in this order:

1. **Title**: repository, period, dates. The status colour, if asked for, goes directly under it.
2. **Summary**: 3 sentences at most. What shipped, then what needs attention.
3. **What shipped**: grouped by what a user can now do, not by commit type. Each line ends with a link to its PR, issue or release. Use 7 lines at most. Choose what users notice most, starting from release notes or the changelog, read from GitHub. If work is left out, say that this is a selection.
4. **Risks**: only these, each with a link: a failing default branch, an open security alert, a PR open more than 14 days, a feature users lost with no replacement (a move or rename is not a loss), a bug reopened or still open. If none, write "None found in the sources read."
5. **Numbers**: a short table of counts, with merged changes split into new features, fixes and upkeep (releases, dependency updates, docs and tooling), going by the title prefix (`feat`, `fix`, the rest) where the repository uses one. Count releases as GitHub releases. with the previous period beside each when you can read it. Write "No data" for a period before the repository existed, not 0. Add a Target column only if asked about targets or KPIs.
6. **Decisions needed**: only questions the evidence raises. Omit the section if there are none.
7. **Not checked**: what you did not read or could not verify.

## Rules

- **Targets, owners, dates:** use what the repo states. Otherwise write "Not found".
- **Status colour:** give one only if asked, one for the whole report, and print the rule beside it: 🔴 default branch failing now, or an open high or critical alert. 🟡 any other item under Risks. 🟢 nothing under Risks. A colour is never a score against targets that do not exist.
- **Traffic and downloads:** label them as including bots and mirrors. They are not users. GitHub keeps 14 days of traffic, so state that span.
- **Words:** write for someone who does not read code. Say "automated checks", not "CI runs".
- **Private repo:** say at the top that the report contains private repository detail.

## Markdown export

With `--markdown`, or when asked for a file, write the same report to a `.md` file. Reply with its full path and the summary. Without a file name, use `<repo>-status-<period>-<end date>.md` in the user's Downloads folder, or another folder outside the repository. Do not write inside a repository or replace a file unless asked.

## Example

Invented data.

```markdown
# Plant Ledger status, monthly, 1 to 30 June

**Summary.** Reminders now pause while you travel. One automated check has failed on the main branch since 27 June.

## What shipped
- Pause reminders for a trip ([#41](https://github.com/example/plant-ledger/pull/41))

## Risks
- Main branch checks are failing ([run 88](https://github.com/example/plant-ledger/actions/runs/88))

## Numbers
| Measure | This month | Last month |
|---|---|---|
| Changes merged | 9 | 6 |

## Not checked
- Security alerts: no access.
```
