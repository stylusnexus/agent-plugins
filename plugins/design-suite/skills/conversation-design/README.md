<!-- skill-readme:begin -->
# conversation-design

Use when designing or reviewing a chat, assistant, bot, voice or messaging interface: conversational copy, bot replies, suggestion chips, intents and fallbacks, repair of failed or misunderstood input, context across turns, handoff to a human, bot personality and tone, or the interface around an AI chat (typing, streaming, stop, retry, uncertainty). Also for measuring where conversations fail.

[![Claude: Code full, app full](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%9C%94-brightgreen)](../../../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT full](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%9C%94-brightgreen)](../../../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../../../README.md#compatibility)

Part of the [design-suite](../../README.md) pack.

## When and how to use it

**Use it when:** You are designing or reviewing a chat, assistant or bot and want to know what happens when things go wrong.

**Try:** `Review the Quill assistant that helps freelancers send an invoice by chat.`

**Skip it when:** The question is about a form or a dashboard with no conversation in it. Use the matching skill.

## What it looks like

Example output, invented data (fictional product). This is expert review of the script, not conversation analytics.

```text
Flow: "Send invoice" by chat        Evidence: script + 2 screenshots   Traffic data: MISSING INFORMATION
Happy path   pick client > confirm amount > confirm send (3 turns)

Input         Can fail how                    Repair path today          Finding
Client name   two clients share a first name  none: picks the first      high: offer both as choices
Due date      past date, "next Friday"        generic "try again"        high: name the problem, show a valid example
Amount        "1,200" vs "1.200"              accepted as 1.2            high: read the amount back to confirm
Any turn      user types "talk to a person"   not recognised             high: escape on every turn

Context      "send it to her" after naming a client resolves correctly; no timeout stated (open question)
Not reviewed  real conversations, drop-off per step, screen-reader run of the chat
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install design-suite@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install design-suite@stylus-nexus` do the same. This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, creative-partner, dashboard-design, information-architecture, interface-polish, mobile-design and ui-ux come with it.

Call it as `/design-suite:conversation-design`, or let it start on its own when your request matches.

</details>

<details>
<summary>Claude Code desktop app</summary>

The desktop app's local sessions read the same plugin settings as the CLI, so a pack you installed from the terminal at user scope is already there.

To install from the app, add the marketplace once from a terminal with `claude plugin marketplace add stylusnexus/agent-plugins`. Then, in a local or SSH session on the **Code** tab, click **+** next to the prompt box, choose **Plugins**, then **Add plugin**, and pick **design-suite**. Plugins do not load in the app's cloud sessions.

</details>

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add stylusnexus/agent-plugins
codex plugin add design-suite@stylus-nexus
```

This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, creative-partner, dashboard-design, information-architecture, interface-polish, mobile-design and ui-ux come with it. In Codex, type `$` and the skill name (`$design-suite:conversation-design`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill conversation-design
```

Skills arrive without a pack prefix: `/conversation-design` in most agents and `@conversation-design` in Windsurf. opencode shows `/conversation-design` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/design-suite/skills/conversation-design .agents/skills/
```

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>Claude app</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `conversation-design` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/design-suite/skills
   zip -r conversation-design.zip conversation-design
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `conversation-design.zip`.

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>ChatGPT</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole design-suite pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

</details>
<!-- skill-readme:end -->
