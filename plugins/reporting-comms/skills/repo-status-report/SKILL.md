---
name: repo-status-report
description: Use when the user asks for a weekly, monthly or quarterly status report, progress update or "what shipped" summary based on a code repository, including what is live in production and what is blocked in the backlog. Not for a list of what is open right now, and not for a one-line status at the end of a reply.
---

# Repo Status Report

A report a non-engineer can read, about one repository and one period, where every claim can be checked.

Usage: `repo-status-report [weekly | monthly | quarterly] [repo path or owner/name] [--markdown [file]]`. Default: monthly, current repo, report in the reply.

## Gather

Read only. Do not run `git fetch` or `git pull`, commit or post.

1. Get the repository name from its git remote: run `gh repo view --json nameWithOwner,isPrivate` inside the folder, or pass `owner/name` to it. Do not assume the organization from the folder.
2. Set the period: 7, 30 or 90 days ending today. The period includes today. State both dates, in UTC. "Merged" means merged into the default branch.
3. Read from GitHub, not the local checkout: merged PRs, closed and opened issues, releases, runs on the default branch, open PRs, open security alerts, and traffic or download figures if readable. Raise list limits so no result is cut off.
   Take each count from a query that returns the total (the search API's `total_count`), and reread the number before you write it.
4. Find what is deployed: GitHub deployments and their statuses (`gh api repos/OWNER/NAME/deployments`), the hosting tool if the repo uses one, a deploy record in the repo, or for a package the version in its registry. A merge or a release alone does not prove a deployment. If users install straight from the repository, the latest commit on the default branch is what they get: say so.
5. Find dependencies in both places: GitHub's fields (`blockedBy`, `blocking` in the GraphQL API) and text such as "blocked by #N" in issue bodies and comments. Check whether each blocker is still open. Read launch checklists and the release plan for order.
6. If a source fails or needs access you do not have, say so under "Not checked". A failed query is not a zero.

On another host, such as GitLab or Bitbucket, use its command-line tool or API. Without one, use local git history and say that issues, PRs and automated checks were not read.

## The output IS this

Sections in this order:

1. **Title**: repository, period, dates. The status colour, if asked for, goes directly under it.
2. **Summary**: 3 sentences at most. What shipped, then what needs attention, starting with anything that blocks access.
3. **Live in production**: the version or commit, when it was deployed, and the source that says so. Then, only where the evidence shows them: built but switched off, and merged but not live. Use 7 lines at most. If nothing shows what is deployed, write "Not found". Omit the section only if the repo deploys and publishes nothing.
4. **What shipped**: grouped by what a user can now do, not by commit type. Each line ends with a link to its PR, issue or release. Use 7 lines at most. Choose what users notice most, starting from release notes or the changelog, read from GitHub. If work is left out, say that this is a selection.
5. **Risks**: only these, each with a link: a failing default branch, an open security alert, a PR open more than 14 days, a feature users lost with no replacement (a move or rename is not a loss), a bug reopened or still open. If none, write "None found in the sources read."
6. **Blockers and backlog**: one line per dependency, written "Fix #A because it blocks ...", with links and a few plain words on what A and B are, never numbers alone. Order: what stops people signing up, signing in, paying, installing, building, upgrading or using it; then what blocks the next release or a stated date; then other chains. Use 10 lines at most. Then one line with the count of open issues and, if the repo labels priority, the count at each level. Say that this is a selection.
7. **Numbers**: a short table of counts, with merged changes split into new features, fixes and upkeep (releases, dependency updates, docs and tooling), going by the title prefix (`feat`, `fix`, the rest) where the repository uses one. Count releases as GitHub releases, with the previous period beside each when you can read it. Write "No data" for a period before the repository existed, not 0. Add a Target column only if asked about targets or KPIs.
8. **Decisions needed**: only questions the evidence raises, including two sources that disagree. Omit the section if there are none.
9. **Not checked**: what you did not read or could not verify.

## Rules

- **Targets, owners, dates:** use what the repo states. Otherwise write "Not found".
- **Status colour:** give one only if asked, one for the whole report, and print the rule beside it: 🔴 default branch failing now, or an open high or critical alert. 🟡 any other item under Risks. 🟢 nothing under Risks. A colour is never a score against targets that do not exist.
- **Traffic and downloads:** label them as including bots and mirrors. They are not users. GitHub keeps 14 days of traffic, so state that span.
- **Dependencies:** report only what someone recorded. A closed blocker no longer blocks: leave it out, or say the work can now start.
- **Security:** never describe an advisory, an unfixed weakness, or a security-labelled issue, or any PR, issue or commit whose title or body describes an unfixed weakness, in any section. For alerts, give the count by severity and link the alerts page. If the report may reach people who cannot see that page, give only the total. Say that security items are left out, and if one of them blocks access, say how many do.
- **Line limits:** they count items. A note such as "this is a selection" does not count.
- **Words:** write for someone who does not read code. Say "automated checks", not "CI runs".
- **Private repo:** say at the top that the report contains private repository detail.

## Markdown export

With `--markdown`, or when asked for a file, write the same report to a `.md` file. Reply with its full path and the summary. Without a file name, use `<repo>-status-<period>-<end date>.md` in the user's Downloads folder, or another folder outside the repository. Do not write inside a repository or replace a file unless asked.

## Example

Invented data.

```markdown
# Plant Ledger status, monthly, 1 to 30 June

**Summary.** Reminders now pause while you travel. One automated check has failed on the main branch since 27 June.

## Live in production
- Version 2.3.0, deployed 28 June ([deployment record](https://github.com/example/plant-ledger/deployments))

## What shipped
- Pause reminders for a trip ([#41](https://github.com/example/plant-ledger/pull/41))

## Risks
- Main branch checks are failing ([run 88](https://github.com/example/plant-ledger/actions/runs/88))

## Blockers and backlog
- Fix the expired login link ([#52](https://github.com/example/plant-ledger/issues/52)) because it blocks new people from signing in.
- 31 issues open, 4 high priority. This is a selection.

## Numbers
| Measure | This month | Last month |
|---|---|---|
| Changes merged | 9 | 6 |

## Not checked
- Security alerts: no access.
```
