<!-- skill-readme:begin -->
# design-handoff

Use when the user asks for a developer handoff, implementation spec or measurement redlines (not document markup) from a design, mockup, prototype or screenshot, covering layout, design tokens, components, states, interactions, breakpoints and accessibility.

[Compatibility](../../../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

Part of the [design-suite](../../README.md) pack.

## When and how to use it

**Use it when:** A design is settled and a developer needs to build it.

**Try:** `Write the developer handoff for the Quill send-invoice dialog from this mockup.`

**Skip it when:** The design is still being decided (use ui-ux).

## What it looks like

Example output, invented data (fictional product).

```text
Screen: Send invoice dialog     Sources: 1 mockup image, src/components/Dialog.tsx
Layout      single column; actions right-aligned; width estimated 480 px (mockup)
Tokens      surface: --color-surface (tokens.css)   corner radius: Not found
Components  Dialog (existing), Button primary (existing), recipient chip (new)
States      default, sending, error; offline: not designed
Keyboard    focus moves to recipient; Escape closes; focus returns to "Send"
Breakpoints below 640 px (existing code) the dialog fills the screen
Open        what happens to typed text on close? (product owner)
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install design-suite@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install design-suite@stylus-nexus` do the same. This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, conversation-design, creative-partner, dashboard-design, information-architecture, interface-polish, mobile-design, screenshot-feedback, ui-ux and user-research come with it.

Call it as `/design-suite:design-handoff`, or let it start on its own when your request matches.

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

This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, conversation-design, creative-partner, dashboard-design, information-architecture, interface-polish, mobile-design, screenshot-feedback, ui-ux and user-research come with it. In Codex, type `$` and the skill name (`$design-suite:design-handoff`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill design-handoff
```

Skills arrive without a pack prefix: `/design-handoff` in most agents and `@design-handoff` in Windsurf. opencode shows `/design-handoff` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/design-suite/skills/design-handoff .agents/skills/
```

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>Claude app</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `design-handoff` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/design-suite/skills
   zip -r design-handoff.zip design-handoff
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `design-handoff.zip`.

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>ChatGPT</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole design-suite pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

</details>
<!-- skill-readme:end -->
