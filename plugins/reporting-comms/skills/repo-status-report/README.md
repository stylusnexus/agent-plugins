<!-- skill-readme:begin -->
# repo-status-report

Use when the user asks for a weekly, monthly or quarterly status report, progress update or "what shipped" summary based on a code repository, including what is live in production and what is blocked in the backlog. Not for a list of what is open right now, and not for a one-line status at the end of a reply.

[Compatibility](../../../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents full

> **Limits.** Claude app and ChatGPT: Writes the report from what you paste; cannot read your repo with git or gh.

Part of the [reporting-comms](../../README.md) pack.

## When and how to use it

**Use it when:** Someone wants to know what happened in a project over a week, month or quarter.

**Try:** `/repo-status-report monthly --markdown`

**Skip it when:** You only want what is open right now.

## What it looks like

Example output, invented data (fictional project). Shortened.

```text
# Plant Ledger status, monthly, 1 to 30 June

Summary. Reminders now pause while you travel. One automated check
has failed on the main branch since 27 June.

What shipped
- Pause reminders for a trip (#41)

Risks
- Main branch checks are failing (run 88)

Not checked
- Security alerts: no access.
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install reporting-comms@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install reporting-comms@stylus-nexus` do the same. This installs the whole reporting-comms pack, so handoff, html, human-writing, quick-recap, recap-table, redline, scrub-ai-tells, table and writing-clearly-and-concisely come with it.

Call it as `/reporting-comms:repo-status-report`, or let it start on its own when your request matches.

</details>

<details>
<summary>Claude Code desktop app</summary>

The desktop app's local sessions read the same plugin settings as the CLI, so a pack you installed from the terminal at user scope is already there.

To install from the app, add the marketplace once from a terminal with `claude plugin marketplace add stylusnexus/agent-plugins`. Then, in a local or SSH session on the **Code** tab, click **+** next to the prompt box, choose **Plugins**, then **Add plugin**, and pick **reporting-comms**. Plugins do not load in the app's cloud sessions.

</details>

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add stylusnexus/agent-plugins
codex plugin add reporting-comms@stylus-nexus
```

This installs the whole reporting-comms pack, so handoff, html, human-writing, quick-recap, recap-table, redline, scrub-ai-tells, table and writing-clearly-and-concisely come with it. In Codex, type `$` and the skill name (`$reporting-comms:repo-status-report`), or run `/skills` to pick it.

**Note:** Reading GitHub with `gh` needs network approval; without it, only local git history is read.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill repo-status-report
```

Skills arrive without a pack prefix: `/repo-status-report` in most agents and `@repo-status-report` in Windsurf. opencode shows `/repo-status-report` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/reporting-comms/skills/repo-status-report .agents/skills/
```

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `repo-status-report` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/reporting-comms/skills
   zip -r repo-status-report.zip repo-status-report
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `repo-status-report.zip`.

**Limit:** Writes the report from what you paste; cannot read your repo with git or gh.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole reporting-comms pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Writes the report from what you paste; cannot read your repo with git or gh.

</details>
<!-- skill-readme:end -->
