<!-- skill-readme:begin -->
# feature-map

Write and keep docs/feature-map/ in a project: how to start the app safely, how to reach each main feature, and what working looks like, so an agent can run the real thing and check it. Works for web apps, command-line tools, libraries and MCP servers. Use when setting a project up for agents to verify their own work, when a bug report is vague about where the problem is, when a change needs a run-it check, or when a mapped feature changes.

[Compatibility](../../../../README.md#compatibility) · Claude Code full · Claude app no · Codex full · ChatGPT no · Other agents full

> **Limits.** Claude app: Runs in a remote sandbox without your local repo or a running copy of your app. ChatGPT: No access to your local repo or a running copy of your app.

Part of the [ship-pipeline](../../README.md) pack.

## When and how to use it

**Use it when:** An agent should run your app to check its work, or a bug report does not say where the problem is.

**Try:** `/feature-map`

**Skip it when:** The project has nothing to run, such as a folder of documents.

## What it looks like

Example output, invented data.

```text
Using feature-map.

Ranked by fixes in 90 days, then money, sign-in and saved data:
| # | Feature        | Why                  | Result      |
| 1 | Export to PDF  | 7 fixes              | FAIL step 3 |
| 2 | Sign in        | sign-in              | PASS        |
| 3 | Invite a member| saved data, 2 fixes  | NOT CHECKED |

1: the Export button stays disabled after a title change (screenshot saved).
3: sending the invite emails a real address; needs your yes.
Wrote docs/feature-map/ (README and 3 feature files).
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install ship-pipeline@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install ship-pipeline@stylus-nexus` do the same. This installs the whole ship-pipeline pack, so analytics-instrumentation, api-design, backup-verify, build-ready, cdf, db-migration-safety, db-truth, deploy, deploy-state, feature-flags, prove-it, review-merge-pipeline, review-slop, ship-issues, start-issue, stripe-billing and ux-review come with it.

Call it as `/ship-pipeline:feature-map`, or let it start on its own when your request matches.

</details>

<details>
<summary>Claude Code desktop app</summary>

The desktop app's local sessions read the same plugin settings as the CLI, so a pack you installed from the terminal at user scope is already there.

To install from the app, add the marketplace once from a terminal with `claude plugin marketplace add stylusnexus/agent-plugins`. Then, in a local or SSH session on the **Code** tab, click **+** next to the prompt box, choose **Plugins**, then **Add plugin**, and pick **ship-pipeline**. Plugins do not load in the app's cloud sessions.

</details>

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add stylusnexus/agent-plugins
codex plugin add ship-pipeline@stylus-nexus
```

This installs the whole ship-pipeline pack, so analytics-instrumentation, api-design, backup-verify, build-ready, cdf, db-migration-safety, db-truth, deploy, deploy-state, feature-flags, prove-it, review-merge-pipeline, review-slop, ship-issues, start-issue, stripe-billing and ux-review come with it. In Codex, type `$` and the skill name (`$ship-pipeline:feature-map`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill feature-map
```

Skills arrive without a pack prefix: `/feature-map` in most agents and `@feature-map` in Windsurf. opencode shows `/feature-map` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/ship-pipeline/skills/feature-map .agents/skills/
```

</details>

<details>
<summary>Claude app: not supported</summary>

**Why:** Runs in a remote sandbox without your local repo or a running copy of your app.

</details>

<details>
<summary>ChatGPT: not supported</summary>

**Why:** No access to your local repo or a running copy of your app.

</details>
<!-- skill-readme:end -->

## Why it exists

An agent can read your code and run your tests and still not know where a feature is in the running product, or what it should see there. Given "saving is broken", it guesses. A feature map answers that once, so every agent and every session starts from the same place.

## What it does

1. Indexes every feature, one line each, then picks the top 5 for detail from evidence: recent fixes, money, sign-in, saved data and how hard they are to reach.
2. Writes `docs/feature-map/`: how to start the app safely, what not to do, and for each detailed feature the way in, the steps and what "working" means.
3. Runs each detailed feature and records pass, fail or not checked. It uses your project's own `prove-it` or `verify` when there is one.
4. Adds a drift check that warns when a page or command is added or removed.
5. Adds a short block to `AGENTS.md`, so agents read the map and keep it current.

It does not fix what it finds, and it does not replace your tests.

## Keeping the index current

The map records one command that lists your pages, commands or tools. `check_index.py` compares that list with the index and names what is new or gone.

- It runs when the skill runs, and in CI on pull requests if you have CI.
- It warns. It never blocks a merge.
- It sees features added or removed. It cannot tell whether a description is still right; running the feature does that.

## Use cases

| You have | What the map gives you |
| --- | --- |
| A vague bug report, such as "my map is blank" | The page to open and what should be there |
| A change an agent says is done | Steps to run in the real app, with a result for each |
| A new agent, session or teammate | How to start and sign in, without rediscovering it |
| A local setup that borrows live settings | A written safe start command and a list of what not to click |
| A command-line tool, library or MCP server | The same, with commands or calls in place of pages |

## A feature file

Invented example.

```markdown
# Export to PDF

Also called: download, print, save as PDF
Reach it: /documents/<id>, then Export
Variants: none

## Steps
1. Change the title and save → the new title shows
2. Click Export → a PDF downloads within 10 seconds

## Working means
The PDF holds every page and the new title.

## Last run
2026-01-15, a1b2c3d: FAIL at step 2, the button stays disabled
```

## Credit

The idea of a feature map for agents comes from Lauren Tan's pstack plugin. This skill was written from scratch and copies no text or code from it.
