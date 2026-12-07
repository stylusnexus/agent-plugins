<!-- skill-readme:begin -->
# patent-prep

Prepare an invention for review by patent counsel: an evidence table and a one-page counsel update built from dated records, an inventor interview, an attended prior-art search, and a U.S. provisional filing handoff. Use for "patent prep", "invention disclosure", "talk to a patent attorney", "provisional filing". Prepares you for counsel; it is not legal advice.

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Works from files you upload. The checks, the Word export and the search approval need a local machine.

Part of the [legal-prep](../../README.md) pack.

## When and how to use it

**Use it when:** You are about to talk to a patent attorney about something you built.

**Try:** `Prepare the greenhouse sample matter for patent counsel.`

**Skip it when:** You want claims drafted or a patentability opinion. Ask a patent attorney.

## What it looks like

Example output, invented data. This is AI preparation, not legal advice.

```text
COUNSEL UPDATE: Zoned irrigation controller
Priority questions
1. Which of these differences should be searched first? (Evidence: E1, E5, E6, E7)
2. Does the March demo affect filing options? Missing: demo date and content (Evidence: X3)
3. What contribution record do you need? (Evidence: E8)
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install legal-prep@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install legal-prep@stylus-nexus` do the same. This installs the whole legal-prep pack, so counsel-brief comes with it.

Call it as `/legal-prep:patent-prep`, or let it start on its own when your request matches.

</details>

<details>
<summary>Claude Code desktop app</summary>

The desktop app's local sessions read the same plugin settings as the CLI, so a pack you installed from the terminal at user scope is already there.

To install from the app, add the marketplace once from a terminal with `claude plugin marketplace add stylusnexus/agent-plugins`. Then, in a local or SSH session on the **Code** tab, click **+** next to the prompt box, choose **Plugins**, then **Add plugin**, and pick **legal-prep**. Plugins do not load in the app's cloud sessions.

</details>

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add stylusnexus/agent-plugins
codex plugin add legal-prep@stylus-nexus
```

This installs the whole legal-prep pack, so counsel-brief comes with it. In Codex, type `$` and the skill name (`$legal-prep:patent-prep`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill patent-prep
```

Skills arrive without a pack prefix: `/patent-prep` in most agents and `@patent-prep` in Windsurf. opencode shows `/patent-prep` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Note:** The scripts need Python 3.9 or later. PDF input needs pdftotext.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/legal-prep/skills/patent-prep .agents/skills/
```

**Note:** The scripts need Python 3.9 or later. PDF input needs pdftotext.

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `patent-prep` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/legal-prep/skills
   zip -r patent-prep.zip patent-prep
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `patent-prep.zip`.

**Limit:** Works from files you upload. The checks, the Word export and the search approval need a local machine.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole legal-prep pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Works from files you upload. The checks, the Word export and the search approval need a local machine.

</details>
<!-- skill-readme:end -->
