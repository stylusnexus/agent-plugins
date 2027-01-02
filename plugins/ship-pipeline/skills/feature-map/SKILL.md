---
name: feature-map
description: "Write and keep docs/feature-map/ in a project: how to start the app safely, how to reach each main feature, and what working looks like, so an agent can run the real thing and check it. Works for web apps, command-line tools, libraries and MCP servers. Use when setting a project up for agents to verify their own work, when a bug report is vague about where the problem is, when a change needs a run-it check, or when a mapped feature changes."
---

# Feature map

Code review and unit tests do not tell an agent where a feature lives in the running product, or what it should see there. The map does.

**Announce at start:** "Using feature-map."

## Projects with AI workflows

Finish the feature map requested by the user. If discovery finds embedded AI, agents, or model-backed jobs, offer AI mapping as an optional follow-up. It produces a separate `docs/ai-map/` index and evidence pages.

Use `ai-map` from App Governance Kit when the user chooses that follow-up. In Claude Code it's `/app-governance-kit:ai-map`; in hosts that install individual skills, invoke `ai-map` by name. If the skill is absent, point to its [standalone install instructions](https://github.com/evemcgivern/agent-skills/tree/main/plugins/app-governance-kit/skills/ai-map). Wait for the user to choose the follow-up before starting detailed AI mapping.

## Pick the job

| Situation | Job |
| --- | --- |
| No `docs/feature-map/` | Create, then check what you mapped |
| Map exists and a change or bug report needs a run | Check |
| A change altered how a mapped feature works | Keep current |

## Create

1. **Find how to start it.** Read the manifest, scripts, run docs and CI. Note which environment file each start command loads. A command that reaches production or live data is not a way to start it for checking. Frameworks can load further env files that fill in missing names: compare names only, never values, and blank the ones that reach outside. Then confirm while it runs where data and analytics go, and block what still leaves. If you may not read env files, take the setting names from the source, or ask the user to compare them. Point the home and cache folders at a temporary folder when the product writes there.
   - **A fake in place of a live service is allowed.** When the product needs one, run a local stub, and keep it in `docs/feature-map/stubs/` so the next run can use it. For an MCP server or library, keep the client script there too.
2. **List what a user can reach**, grouping spellings of one feature together: routes and pages, commands, tools, public functions.
3. **Rank.** Use evidence, and show it:
   - the count of fix commits for it in the last 90 days (leave out security and dependency fixes; a commit that touches two features counts for both)
   - it involves money, sign-in, permissions or saved data
   - it is hard to reach, or a report about it would be vague
4. **Index every feature** in the README, one row each, so any report has somewhere to start. Read this from routes and commands; do not run them.
5. **Detail the top 5.** Show the ranked list with the reason for each, and say the user can swap any; with no user to ask, proceed. Only these get a feature file: a file nobody has run misleads.
6. **Write the files** below, then run the check on each detailed feature. Fix any step that does not match the product.
7. **Keep the index honest.** Write the command that lists what a user can reach, one item per line, into the README. Name those items in the "Covers" column; `*` covers a group, and a "Not a feature" row holds the rest. Copy this skill's `scripts/check_index.py` to `docs/feature-map/check_index.py` and run it until it is quiet. The script cannot see a feature the command does not list, such as a panel with no page: add those rows by hand and mark them. If the project has CI, add a step that runs `python3 docs/feature-map/check_index.py` on pull requests. It only warns and always exits 0, so it never blocks a merge. If you may not edit CI, give the user the step to add.
8. **Tell agents to use it.** Add the block below to the project's `AGENTS.md`, and say that you did. If the block is already there, update it and do not add a second one. With only a `CLAUDE.md`, add it there. With neither, create `AGENTS.md` and a `CLAUDE.md` that holds `@AGENTS.md`. Adapt the wording for a project that is not an app.

```markdown
## Feature map

`docs/feature-map/` says how to start the app and reach each main feature.

- Read the feature's file before you chase a bug or check a change.
- Follow "Not safe to do" in its README.
- If your change alters how a feature works, update its file in the same PR.
- If a bug or change touches a feature with no file, add one.
- If you add or remove a page or command, update the index in the same PR.
```

`docs/feature-map/README.md`:

```markdown
# Feature map

## Start
<command, what it needs, how to tell it is ready, how to stop it>

## Sign in
<how to get a test session; where test credentials are kept, never their values; what to do if a password is not in the repo or a session is already open>

## Not safe to do
<anything that spends money, sends messages or touches live data>

## Test data
<how to name what a check creates, how to remove it, what blocks a second run>

## All features

```sh feature-list
<command that lists pages, commands or tools, one per line>
```

| Feature | Also called | Reach it | Covers | Detail | Last run |
|---|---|---|---|---|---|
| <name> | <words from reports> | <way in> | `<item>` | <file, or none> | <result, or NOT CHECKED> |
```

`docs/feature-map/<feature>.md`:

```markdown
# <Feature, in the words a user would use>

Also called: <words that appear in bug reports>
Reach it: <URL and clicks, command, tool call or function call>
Variants: <versions behind a flag, plan or role, and how to get each; or "none">

## Steps
1. <one action, with the input to use> → <what you should see, or "not observed">

## Working means
<the observable result, including what is saved and how to read it back>

## Code
<two or three entry files>

## Test
<existing test that covers this, or "none">

## Last run
<date, commit, PASS | FAIL | NOT CHECKED, and why>
```

Name controls by visible label or accessible name, not by CSS class. Those change less.

## Check

1. Run `check_index.py` and fix any drift. Then match the change or report to the index by "Also called". A feature with no file gets one now. If no row matches, say so and add it.
2. **Use the project's own check first.** Look in `.claude/skills/`, `.claude/commands/` and `.agents/skills/` for `prove-it`, then `verify`. `prove-it` wins when both exist. Read it, give it the feature file for the steps, and run the parts that run the product. When the job is only checking a map, leave out its release gates such as build, type check and money audit, and say so.
3. A project check that never exercises the feature (for example, it only loads the home page) does not cover it. Say which part it misses, and run the built-in check too.
4. **Built-in check,** when the project has none: start the product as the map says, follow the steps, and compare each result. Save a screenshot or the output. For saved data, read it back.
5. Record PASS, FAIL or NOT CHECKED under "Last run". A step you did not run is NOT CHECKED. A PASS against a stub says what was faked. For a mixed result: FAIL if any step failed; NOT CHECKED if the main result under "Working means" was never produced; otherwise PASS with a "Not checked" line. A step that needs spending, sending or live data is NOT CHECKED until the user approves it.

Report each feature with its result and evidence.

**A second session (optional).** If the user has linked another agent session with the `relay` skill, you may hand it the check: name the commit, the feature file and "done when: each step has PASS or FAIL with evidence". It tests without having seen the build. With no linked session, or no `relay` skill, check it yourself. Do not wait for a session that has not accepted.

## Keep current

- A change that alters how a feature is reached or what it shows updates its file in the same pull request.
- A bug or change in an unmapped feature adds that feature.
- A step that fails because the map is stale is a map fix. A step that fails because the product is wrong is a bug. A step that fails because the local setup is behind or differs from production is an environment problem. Say which.
- Delete the row and file of a removed feature.

## Stop

- No way to start the product without reaching production or live data: write what you know, mark it NOT CHECKED, and ask.
- A step fails twice for the same reason: report the command, the output and your best cause.
- Never put secrets, tokens, customer data or unfixed security problems in the map.
