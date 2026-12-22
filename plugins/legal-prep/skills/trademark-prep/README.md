<!-- skill-readme:begin -->
# trademark-prep

Prepare a mark for review by trademark counsel: an evidence table of first use, specimens, domains and handles, a clearance search the owner approves first, a conflict table written as questions, a one-page counsel update and a U.S. filing checklist. Use for "trademark prep", "is this name taken", "clearance search", "talk to a trademark attorney", "register my brand name". Prepares you for counsel; it is not legal advice and cannot show a mark is clear.

[Compatibility](../../../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents full

> **Limits.** Claude app and ChatGPT: Works from files you upload. The checks, the Word export and the search approval need a local machine, and the search needs web access.

Part of the [legal-prep](../../README.md) pack.

## When and how to use it

**Use it when:** You have a name or logo and are about to talk to a trademark attorney.

**Try:** `Prepare the Larkspur sample matter for trademark counsel.`

**Skip it when:** You want to know whether a name is safe to use or will register. Ask a trademark attorney.

## What it looks like

Example output, invented data. This is AI preparation, not legal advice.

```text
COUNSEL UPDATE: BRINDLEWICK
Search so far: 3 similar marks recorded, 1 of them UNVERIFIED. This search cannot show that the mark is clear.
Priority questions
1. Does the 3 June 2025 shipped order count as first use in commerce for class 21? (Evidence: E2, E3)
2. The app is only planned. Should class 9 be filed on an intent-to-use basis, or left out? (Evidence: E7)
Closest marks to read first
C1 BRINDLE WICK: Candles and mugs are often sold together as gifts. Does counsel see the goods as related?
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install legal-prep@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install legal-prep@stylus-nexus` do the same. This installs the whole legal-prep pack, so brief, compliance-check, counsel-brief, legal-response, legal-risk-assessment, meeting-briefing, patent-prep, review-contract, signature-request, triage-nda and vendor-check come with it.

Call it as `/legal-prep:trademark-prep`, or let it start on its own when your request matches.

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

This installs the whole legal-prep pack, so brief, compliance-check, counsel-brief, legal-response, legal-risk-assessment, meeting-briefing, patent-prep, review-contract, signature-request, triage-nda and vendor-check come with it. In Codex, type `$` and the skill name (`$legal-prep:trademark-prep`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill trademark-prep
```

Skills arrive without a pack prefix: `/trademark-prep` in most agents and `@trademark-prep` in Windsurf. opencode shows `/trademark-prep` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Note:** The scripts need Python 3.9 or later. PDF input needs pdftotext.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/legal-prep/skills/trademark-prep .agents/skills/
```

**Note:** The scripts need Python 3.9 or later. PDF input needs pdftotext.

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `trademark-prep` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/legal-prep/skills
   zip -r trademark-prep.zip trademark-prep
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `trademark-prep.zip`.

**Limit:** Works from files you upload. The checks, the Word export and the search approval need a local machine, and the search needs web access.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole legal-prep pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Works from files you upload. The checks, the Word export and the search approval need a local machine, and the search needs web access.

</details>
<!-- skill-readme:end -->
