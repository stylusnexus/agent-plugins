<!-- skill-readme:begin -->
# scrub-ai-tells

Report and remove characters in prose: zero-width and other invisible characters, narrow no-break spaces, em dashes, curly quotes, ellipsis glyphs. Use before publishing a blog post, doc, or README written or edited with AI help, and when someone asks about invisible characters or AI watermarks, or wants invisible Unicode stripped. It removes characters only; it does not detect or remove watermarks.

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Runs the script on pasted text or uploaded files when code execution is available; cannot scan or rewrite files on your machine.

Part of the [reporting-comms](../../README.md) pack.

## When and how to use it

**Use it when:** You are about to publish text that an AI wrote or edited.

**Try:** `/scrub-ai-tells docs/release-notes.md`

**Skip it when:** The sentences themselves sound machine-written. Use `human-writing`.

## What it looks like

Example output, invented data (fictional project). A report only: the file is not changed.

```text
docs/release-notes.md:
  invisible     3
  em_dash       4
  curly_quote   6

13 tell(s) total
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install reporting-comms@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install reporting-comms@stylus-nexus` do the same. This installs the whole reporting-comms pack, so handoff, html, human-writing, quick-recap, recap-table, redline, table and writing-clearly-and-concisely come with it.

Call it as `/reporting-comms:scrub-ai-tells`, or let it start on its own when your request matches.

**Note:** The script needs Python 3.

</details>

<details>
<summary>Claude Code desktop app</summary>

The desktop app's local sessions read the same plugin settings as the CLI, so a pack you installed from the terminal at user scope is already there.

To install from the app, add the marketplace once from a terminal with `claude plugin marketplace add stylusnexus/agent-plugins`. Then, in a local or SSH session on the **Code** tab, click **+** next to the prompt box, choose **Plugins**, then **Add plugin**, and pick **reporting-comms**. Plugins do not load in the app's cloud sessions.

**Note:** The script needs Python 3.

</details>

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add stylusnexus/agent-plugins
codex plugin add reporting-comms@stylus-nexus
```

This installs the whole reporting-comms pack, so handoff, html, human-writing, quick-recap, recap-table, redline, table and writing-clearly-and-concisely come with it. In Codex, type `$` and the skill name (`$reporting-comms:scrub-ai-tells`), or run `/skills` to pick it.

**Note:** The script needs Python 3.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill scrub-ai-tells
```

Skills arrive without a pack prefix: `/scrub-ai-tells` in most agents and `@scrub-ai-tells` in Windsurf. opencode shows `/scrub-ai-tells` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Note:** The script needs Python 3.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/reporting-comms/skills/scrub-ai-tells .agents/skills/
```

**Note:** The script needs Python 3.

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `scrub-ai-tells` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/reporting-comms/skills
   zip -r scrub-ai-tells.zip scrub-ai-tells
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `scrub-ai-tells.zip`.

**Limit:** Runs the script on pasted text or uploaded files when code execution is available; cannot scan or rewrite files on your machine.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole reporting-comms pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Runs the script on pasted text or uploaded files when code execution is available; cannot scan or rewrite files on your machine.

</details>
<!-- skill-readme:end -->
