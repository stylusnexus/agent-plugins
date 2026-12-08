<!-- skill-readme:begin -->
# creative-partner

Use when someone wants a creative partner to dream up wild ideas, break out of familiar design directions, push a strange seed further, combine concepts, or make a visual prototype to explain an idea during brainstorming. Works across products, services, art, physical experiences and interactions.

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Other agents: partial](https://img.shields.io/badge/Other%20agents-%E2%97%90-yellow)](../../../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT and Other agents: Visual prototypes depend on the available rendering and preview tools. In a text-only session the partner can provide a captioned storyboard.

Part of the [design-suite](../../README.md) pack.

## When and how to use it

**Use it when:** You want wild ideas or have a strange idea you want someone to explore with you.

**Try:** `What could a Quill invoice let a client experience?`

**Skip it when:** You already chose a flow and need its screens and states designed. Use ui-ux.

## What it looks like

1. Tap a line item to hear the freelancer recall the moment a stubborn problem finally gave way.
2. Unfold the invoice into an illustrated map. Each stop shows a decision the client made that changed the work.
3. The client writes the last line item themselves, naming what mattered most and assigning it a price. One client might welcome the chance to reward invisible work. Another might resent negotiating after delivery.

Which detail would you keep, combine, or push further?

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install design-suite@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install design-suite@stylus-nexus` do the same. This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, conversation-design, dashboard-design, information-architecture, interface-polish, mobile-design and ui-ux come with it.

Call it as `/design-suite:creative-partner`, or let it start on its own when your request matches.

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

This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, conversation-design, dashboard-design, information-architecture, interface-polish, mobile-design and ui-ux come with it. In Codex, type `$` and the skill name (`$design-suite:creative-partner`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI (partial)</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill creative-partner
```

Skills arrive without a pack prefix: `/creative-partner` in most agents and `@creative-partner` in Windsurf. opencode shows `/creative-partner` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Limit:** Visual prototypes depend on the available rendering and preview tools. In a text-only session the partner can provide a captioned storyboard.

</details>

<details>
<summary>Other agents, by folder (partial)</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/design-suite/skills/creative-partner .agents/skills/
```

**Limit:** Visual prototypes depend on the available rendering and preview tools. In a text-only session the partner can provide a captioned storyboard.

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `creative-partner` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/design-suite/skills
   zip -r creative-partner.zip creative-partner
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `creative-partner.zip`.

**Limit:** Visual prototypes depend on the available rendering and preview tools. In a text-only session the partner can provide a captioned storyboard.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole design-suite pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Visual prototypes depend on the available rendering and preview tools. In a text-only session the partner can provide a captioned storyboard.

</details>
<!-- skill-readme:end -->
