<!-- skill-readme:begin -->
# quick-recap

Close a finished piece of work with one short traffic-light line that tells the reader where things stand, and optionally add that habit to AGENTS.md or CLAUDE.md as a standing instruction. Use when the user says "add a status line", "end with a status line", "green yellow red status", "traffic light at the end", "tell me if you're done or blocked", "quick recap status line", or asks to make this a permanent rule.

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Writes the status line; cannot add the standing instruction to the AGENTS.md or CLAUDE.md on your machine.

Part of the [reporting-comms](../../README.md) pack.

## When and how to use it

**Use it when:** You want to see at a glance whether the work is done, nearly done or stuck.

**Try:** `/quick-recap end each finished task with a status line`

**Skip it when:** The reply only asks or answers a clarifying question.

## What it looks like

Example lines, invented data (fictional project). One of these is the last line of a reply.

```text
🟢 Travel mode pauses reminders; reminder tests pass
🟡 Retry cap added; needs a check on a real phone
🔴 Need the push service key to send a test reminder
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install reporting-comms@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install reporting-comms@stylus-nexus` do the same. This installs the whole reporting-comms pack, so handoff, html, human-writing, recap-table, redline, scrub-ai-tells, table and writing-clearly-and-concisely come with it.

Call it as `/reporting-comms:quick-recap`, or let it start on its own when your request matches.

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

This installs the whole reporting-comms pack, so handoff, html, human-writing, recap-table, redline, scrub-ai-tells, table and writing-clearly-and-concisely come with it. In Codex, type `$` and the skill name (`$reporting-comms:quick-recap`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill quick-recap
```

Skills arrive without a pack prefix: `/quick-recap` in most agents and `@quick-recap` in Windsurf. opencode shows `/quick-recap` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/reporting-comms/skills/quick-recap .agents/skills/
```

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `quick-recap` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/reporting-comms/skills
   zip -r quick-recap.zip quick-recap
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `quick-recap.zip`.

**Limit:** Writes the status line; cannot add the standing instruction to the AGENTS.md or CLAUDE.md on your machine.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole reporting-comms pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Writes the status line; cannot add the standing instruction to the AGENTS.md or CLAUDE.md on your machine.

</details>
<!-- skill-readme:end -->
