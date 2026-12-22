<!-- skill-readme:begin -->
# legal-risk-assessment

Use when someone wants a legal risk ranked or weighed to decide what to do - "how risky is this", "rank our legal exposure", "should we worry about this clause", "do we need a lawyer for this".

[Compatibility](../../../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

Part of the [legal-prep](../../README.md) pack.

## When and how to use it

**Use it when:** You have several legal worries and need to know which to take to a lawyer first.

**Try:** `Rank these: no contractor agreement, old privacy policy, a late-paying client.`

**Skip it when:** You want odds of winning a dispute. Ask a lawyer.

## What it looks like

Example output, invented data. This is AI preparation, not legal advice.

```text
Risk: If the freelance developer disputes ownership, we may not own our app code.
Evidence: invoices only; no written assignment found.
Likelihood: Unknown. Impact: High. Next: Lawyer soon.
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install legal-prep@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install legal-prep@stylus-nexus` do the same. This installs the whole legal-prep pack, so brief, compliance-check, counsel-brief, legal-response, meeting-briefing, patent-prep, review-contract, signature-request, trademark-prep, triage-nda and vendor-check come with it.

Call it as `/legal-prep:legal-risk-assessment`, or let it start on its own when your request matches.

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

This installs the whole legal-prep pack, so brief, compliance-check, counsel-brief, legal-response, meeting-briefing, patent-prep, review-contract, signature-request, trademark-prep, triage-nda and vendor-check come with it. In Codex, type `$` and the skill name (`$legal-prep:legal-risk-assessment`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill legal-risk-assessment
```

Skills arrive without a pack prefix: `/legal-risk-assessment` in most agents and `@legal-risk-assessment` in Windsurf. opencode shows `/legal-risk-assessment` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/legal-prep/skills/legal-risk-assessment .agents/skills/
```

</details>

<details>
<summary>Claude app</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `legal-risk-assessment` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/legal-prep/skills
   zip -r legal-risk-assessment.zip legal-risk-assessment
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `legal-risk-assessment.zip`.

</details>

<details>
<summary>ChatGPT</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole legal-prep pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

</details>
<!-- skill-readme:end -->
