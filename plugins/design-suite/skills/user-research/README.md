<!-- skill-readme:begin -->
# user-research

Use when the user asks to plan user research (an interview guide, a usability test or a survey), or to synthesize research results, transcripts, session notes, survey responses or support feedback into themes with evidence.

[Compatibility](../../../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

Part of the [design-suite](../../README.md) pack.

## When and how to use it

**Use it when:** You need an interview guide, usability test or survey, or have research material to turn into themes.

**Try:** `Synthesize these four Quill invoicing interview notes into themes with evidence.`

**Skip it when:** You want an expert review of a screen with no participants (use ui-ux).

## What it looks like

Example output, invented data (fictional product and participants).

```text
Sources: 4 interview notes (P1-P4)        Recordings: Not found
Theme                                Evidence                         Support  Confidence
Users check the total before sending P1 line 12, P3 line 4, P4 line 9 3 of 4   medium: one segment only
Due date is often left at default    P2 line 7, P4 line 15            2 of 4   low
Against                              P3 line 18: always edits the date
Does not show   how common this is among all users; why P2 keeps the default
Open question   do clients pay later when the default stays?
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install design-suite@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install design-suite@stylus-nexus` do the same. This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, conversation-design, creative-partner, dashboard-design, design-handoff, information-architecture, interface-polish, mobile-design, screenshot-feedback and ui-ux come with it.

Call it as `/design-suite:user-research`, or let it start on its own when your request matches.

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

This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, conversation-design, creative-partner, dashboard-design, design-handoff, information-architecture, interface-polish, mobile-design, screenshot-feedback and ui-ux come with it. In Codex, type `$` and the skill name (`$design-suite:user-research`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill user-research
```

Skills arrive without a pack prefix: `/user-research` in most agents and `@user-research` in Windsurf. opencode shows `/user-research` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/design-suite/skills/user-research .agents/skills/
```

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>Claude app</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `user-research` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/design-suite/skills
   zip -r user-research.zip user-research
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `user-research.zip`.

**Note:** Optional cross-references to other pack skills need the whole pack.

</details>

<details>
<summary>ChatGPT</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole design-suite pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

</details>
<!-- skill-readme:end -->
