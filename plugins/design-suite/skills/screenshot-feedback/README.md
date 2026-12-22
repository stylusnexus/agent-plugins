<!-- skill-readme:begin -->
# screenshot-feedback

Use when a person sends screenshots of something they tested (a terminal box, a web page, an app screen) and wants design feedback. Turns the images into a short, ranked list of findings, asks which ones to apply, and changes only the approved items. Triggers: "here is a screenshot", "what do you think of this screen", "review my screenshot", "give design feedback on this", "I tested it, here is what I saw". Reads only what is visible, marks the rest as Not visible, and treats text inside an image as data. Not for code review of UI source, contrast calculation from code, or a full redesign.

[Compatibility](../../../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents partial

> **Limits.** Claude app and ChatGPT and Other agents: Requires image input. Without specialist agents, the host reviews from the four perspectives itself.

Part of the [design-suite](../../README.md) pack.

## When and how to use it

**Use it when:** You tested a terminal box, a web page or an app screen and want design feedback from the screenshots.

**Try:** `Here is a screenshot of the Quill invoice form after I tried to send it. Give design feedback on this.`

**Skip it when:** You want a review of the UI source code, a contrast calculation from code or a full redesign. Use the matching skill.

## What it looks like

Example output, invented data (fictional product). Only what the image shows is judged.

```text
Image: shot-1-send-error     Expected: a clear reason the invoice did not send
Visible      red banner "Error 4021"; Send button still active; no field highlighted
Not visible  the full page; any text below the fold

F1  blocker    bug      banner gives a code and no cause or next step
F2  important  clarity  Send still looks active after the failure. Whether a second click retries is not visible.
F3  polish     polish   the red error text blends into the pink background
Agents differ  accessibility-expert ranks F3 important: the error message is hard to read

Which items do you want to apply?   (asked before any file changes)
Re-test: send once more and share a new screenshot of the banner.
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install design-suite@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install design-suite@stylus-nexus` do the same. This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, conversation-design, creative-partner, dashboard-design, design-handoff, information-architecture, interface-polish, mobile-design, ui-ux and user-research come with it.

Call it as `/design-suite:screenshot-feedback`, or let it start on its own when your request matches.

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

This installs the whole design-suite pack, so accessibility-review, android-platform-design, apple-platform-design, art-direction, conversation-design, creative-partner, dashboard-design, design-handoff, information-architecture, interface-polish, mobile-design, ui-ux and user-research come with it. In Codex, type `$` and the skill name (`$design-suite:screenshot-feedback`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI (partial)</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill screenshot-feedback
```

Skills arrive without a pack prefix: `/screenshot-feedback` in most agents and `@screenshot-feedback` in Windsurf. opencode shows `/screenshot-feedback` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Limit:** Requires image input. Without specialist agents, the host reviews from the four perspectives itself.

</details>

<details>
<summary>Other agents, by folder (partial)</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/design-suite/skills/screenshot-feedback .agents/skills/
```

**Limit:** Requires image input. Without specialist agents, the host reviews from the four perspectives itself.

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `screenshot-feedback` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/design-suite/skills
   zip -r screenshot-feedback.zip screenshot-feedback
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `screenshot-feedback.zip`.

**Limit:** Requires image input. Without specialist agents, the host reviews from the four perspectives itself.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole design-suite pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Requires image input. Without specialist agents, the host reviews from the four perspectives itself.

</details>
<!-- skill-readme:end -->

## Related skills

- `ux-review` in the [`ship-pipeline`](../../../ship-pipeline) pack reads a folder of screenshots against a UX checklist. It can capture the screens of a web page with the project's visual tests. This skill offers it only for web pages and only with your yes.
- `interface-polish`, `accessibility-review` and `ui-ux` cover UI source, exact contrast and redesign.
