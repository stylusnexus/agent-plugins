<!-- skill-readme:begin -->
# handoff

Writes a copy-pasteable handoff prompt that lets a fresh session of your agent (Claude Code, Codex, Gemini CLI and others) resume the current work cold. Use when ending a session and the next one has to pick up without re-investigating. Triggers on /handoff and on phrases like 'hand this off', 'write up where we are for a new session', 'I'm going to /clear, catch the next session up', 'park this for tomorrow'.

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Writes the handoff from the conversation or what you paste; cannot probe your local repo with git or gh.

Part of the [reporting-comms](../../README.md) pack.

## When and how to use it

**Use it when:** You are ending a session and the next one must pick up the work.

**Try:** `/handoff parking this for tomorrow`

**Skip it when:** The work is finished and nothing is left to resume.

## What it looks like

Example output, invented data (fictional project). Shortened: a real handoff has more sections and runs 600 to 1500 words.

```text
# RESUME plant-ledger — handoff

## Why we're here (strategic frame)
Reminders keep firing while people travel, so they mute the app.

## In-flight state
- **Branch**: feat/travel-mode
- **Uncommitted**: src/reminders/pause.ts
- **Open PRs on this branch**: none

## Next concrete action
On feat/travel-mode, finish the catch-up step in
src/reminders/pause.ts, then run the reminder tests.

## Free-text note
parking this for tomorrow
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install reporting-comms@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install reporting-comms@stylus-nexus` do the same. This installs the whole reporting-comms pack, so html, human-writing, quick-recap, recap-table, redline, scrub-ai-tells, table and writing-clearly-and-concisely come with it.

Call it as `/reporting-comms:handoff`, or let it start on its own when your request matches.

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

This installs the whole reporting-comms pack, so html, human-writing, quick-recap, recap-table, redline, scrub-ai-tells, table and writing-clearly-and-concisely come with it. In Codex, type `$` and the skill name (`$reporting-comms:handoff`), or run `/skills` to pick it.

**Note:** The `gh pr status` probe needs network approval; if it fails, the open-PR line is left out.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill handoff
```

Skills arrive without a pack prefix: `/handoff` in most agents and `@handoff` in Windsurf. opencode shows `/handoff` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/reporting-comms/skills/handoff .agents/skills/
```

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `handoff` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/reporting-comms/skills
   zip -r handoff.zip handoff
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `handoff.zip`.

**Limit:** Writes the handoff from the conversation or what you paste; cannot probe your local repo with git or gh.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole reporting-comms pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Writes the handoff from the conversation or what you paste; cannot probe your local repo with git or gh.

</details>
<!-- skill-readme:end -->
