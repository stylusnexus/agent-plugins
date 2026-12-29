---
name: efficient-frontier-routing
description: >
  Pick a model tier for each piece of work in Claude Code, Codex, or any
  agent that can start subagents on a chosen model (for example Gemini CLI
  or Antigravity CLI), following the user's routing preferences. Small tasks
  stay in the main session; discovery, routine coding and test runs go to
  cheaper subagents; hard decisions and risky reviews go to a stronger one.
  Use when deciding whether to delegate, writing a subagent handoff, setting
  routing preferences, or when the user wants to save tokens, use cheaper
  models, fan out subagents or stay within quota. Also handles
  "efficient-frontier-routing help".
---

# Efficient Frontier Routing

Spend the strongest model only where its judgment changes the outcome, and
hand the rest to the cheapest worker that can do it well. This skill guides
your choices; the host launches the workers. It is not a runtime router and
cannot guarantee that a cheaper model notices every hard case.

## Help mode

If the argument is `help` or `--help`, read
[references/configuration.md](references/configuration.md), explain the
controls and examples it describes, and stop. Do not launch agents or change
any settings in help mode.

Read that file too when the user asks how to configure routing. For ordinary
tasks, do not load it.

## Preferences

Apply preferences in this order, highest first:

1. An explicit instruction for the current task.
2. Project preferences (the repo's `CLAUDE.md`, or `AGENTS.md` in Codex).
3. Global preferences (`~/.claude/CLAUDE.md`, or `~/.codex/AGENTS.md`).
4. The defaults in this skill.

Host permissions, model availability and enforced limits beat all of these.

Users can set:

- the model for discovery, implementation and review;
- effort per worker;
- escalation triggers, the failed-attempt threshold (default: 2 reasonable
  attempts), and whether escalating needs their approval;
- the maximum number of concurrent subagents, counting background workers;
- a model ceiling, and whether exceptional effort is allowed;
- whether delegation is allowed at all. If it is off, keep everything in the
  main session.

Preferences are prose instructions you follow. They are not JSON settings,
nothing parses them, and they are not a hard spending cap. Do not edit
preference files unless the user asks.

If a restriction or limit blocks a review the task requires, report that
review as outstanding. Never claim it happened, and never quietly run a
weaker one in its place.

## Classify the work

**Needs strong judgment**: architecture, ambiguous requirements, risky
changes, conflicting evidence, the final technical review. Keep it in the
main session if that model is capable enough; otherwise delegate upward.

**Delegable**: research scans, repo inventory, searching, pulling facts from
docs, browser or test passes, shrinking logs, grouping failures, narrow
coding tasks, mechanical edits.

Small tasks stay local. Delegate only when the handoff costs less than doing
the work yourself.

## Choose a tier

Use the cheapest tier that suits the work. It may sit above or below the
main model.

| Work | Tier | Claude alias | Codex example |
| --- | --- | --- | --- |
| Discovery, summaries, fact checks | Fast extraction | `haiku` | `gpt-6-luna` |
| Scoped implementation and tests | Reliable coding | `sonnet` | `gpt-6.2-sol` |
| Architecture, deep debugging, risky review | Strongest reasoning | `opus`, or `fable` for the hardest and longest work | `gpt-6.3-astra` |

Checked 2026-12-29. In Claude Code on the Anthropic API, `haiku` is Haiku 5.5,
`sonnet` is Sonnet 5.6, `opus` is Opus 5.6 and `fable` is Fable 5.2. Pass the
alias, not a version ID, so the choice follows new releases. Other providers can
resolve an alias to an older model: `haiku` is Haiku 4.5 on Bedrock and Vertex.
See [model aliases](https://code.claude.com/docs/en/model-config).

The Codex names come from one Codex install and go out of date. Run
`codex debug models` and pick from what it lists.

On other hosts, choose the equivalent available model for each role.
Claude aliases are not Codex model IDs. Never invent model IDs or assume a
fixed mapping between vendors; use names the host actually lists.

Stay with the current provider for ordinary routing. If the user requires a
review from a different vendor for high-risk work, run it as an extra
perspective, not a replacement.

Choose effort separately from the model. Honor effort limits and do not set
every worker to maximum effort. Raising effort is not moving up a tier.

If the host offers only one model, stay on it and report any stronger review
the task needed but did not get.

## Delegate well

- Split independent slices across parallel workers, each with clear
  ownership, a bounded scope and a verification gate. Respect the
  concurrency limit.
- Never let two agents edit the same file at the same time.
- For a blocker you need right now, usually do it yourself, unless stronger
  expertise or a clean context justifies a sequential handoff. Do
  independent work while waiting.
- Do not promise savings. They depend on how much of the work can run in
  parallel.

### The handoff

The worker has none of your conversation. Give it:

- the repo path and the goal;
- what is in scope and what is out;
- files or search targets to start from;
- verification commands to run;
- the return format;
- stop conditions: stop and report if the live code contradicts an
  assumption in the handoff, verification hits the retry limit, the work
  needs files outside scope, or a claim has no concrete evidence.

Ask for a compact return: findings, files changed, commands run, remaining
risk, stop conditions hit, and anything needing your synthesis or
escalation.

### Treat returns as evidence

Before you call anything done, reopen the key files a worker cited, skim
risky diffs, and rerun or spot-check the important verification. If workers
disagree on a hard technical point, send the evidence to a stronger
reviewer. Product and scope choices go to the user.

## Escalate from a cheaper main session

Following the user's escalation policy, escalate before unfamiliar
architectural changes or changes to high-risk invariants, and when evidence
conflicts or you reach the retry limit. Pass along what you already
gathered; do not repeat broad exploration.

Send decisions and reviews in these areas to the strongest suitable tier:
auth, billing, permissions, security, migrations, data loss, shared state,
caching, concurrency, behavior that crosses modules, public APIs, and
user-visible workflows.

**Claude Code.** Set `model` explicitly on the Agent call, or use a custom
agent with `model: opus` (and `effort: high` when warranted). A worker with
no model set may inherit the cheaper main model. A fork always uses the main
model, so route upward with an ordinary subagent and a focused handoff.
Check the model the worker reports, with `/tasks` where available.

**Codex and other hosts.** Set the model and reasoning effort with the
host's per-agent selector. If inheriting the full context would block a
model override, use a focused handoff instead. Check the selection the host
reports. If the host cannot choose a model per agent, say so; do not pretend
to route.

The main session keeps the model the user chose. If a model is unavailable
or restricted, report it, and never claim the stronger review took place.

## Report

End with which model ran each step and why, plus any review that remains
outstanding.

## Example

Task: "Fix the flaky checkout test and tidy the billing retry logic." The
user's preferences: Haiku for discovery, Sonnet for implementation, Opus at
high effort for risky reviews, at most 2 subagents.

```text
| Step                                  | Ran on      | Why                         |
| ------------------------------------- | ----------- | --------------------------- |
| Find the flaky test and its fixtures  | Haiku       | Search and summary          |
| Cluster 40 CI failures by cause       | Haiku       | Log reduction, parallel     |
| Fix the test's clock dependency       | Sonnet      | Scoped code change          |
| Review the billing retry change       | Opus, high  | Billing is high risk        |
| Recheck cited files, rerun tests      | Main session | Verify before claiming done |
```

## Credit

The ideas here draw on the `efficient-frontier` skill in [BuilderIO/skills](https://github.com/BuilderIO/skills) (since renamed `efficient-orchestrator`).
