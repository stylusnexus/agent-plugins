<!-- skill-readme:begin -->
# signature-request

Use when a document is ready to go out for signature, or came in to be signed - "send this for signature", "get this signed", "set up the e-signature", "is this ready to sign", "who still needs to sign".

[Compatibility](../../../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

Part of the [legal-prep](../../README.md) pack.

## When and how to use it

**Use it when:** A document is ready to send for signature, or one arrived for you to sign.

**Try:** `Is this statement of work ready to send for signature?`

**Skip it when:** The terms are still being negotiated.

## What it looks like

Example output, invented data. This is AI preparation, not legal advice.

```text
Not ready to send
- Exhibit B is named in section 1 but Not found.
- Client is "Bright Co"; legal name Not found.
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install legal-prep@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install legal-prep@stylus-nexus` do the same. This installs the whole legal-prep pack, so brief, compliance-check, counsel-brief, legal-response, legal-risk-assessment, meeting-briefing, patent-prep, review-contract, trademark-prep, triage-nda and vendor-check come with it.

Call it as `/legal-prep:signature-request`, or let it start on its own when your request matches.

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

This installs the whole legal-prep pack, so brief, compliance-check, counsel-brief, legal-response, legal-risk-assessment, meeting-briefing, patent-prep, review-contract, trademark-prep, triage-nda and vendor-check come with it. In Codex, type `$` and the skill name (`$legal-prep:signature-request`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill signature-request
```

Skills arrive without a pack prefix: `/signature-request` in most agents and `@signature-request` in Windsurf. opencode shows `/signature-request` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/legal-prep/skills/signature-request .agents/skills/
```

</details>

<details>
<summary>Claude app</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `signature-request` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/legal-prep/skills
   zip -r signature-request.zip signature-request
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `signature-request.zip`.

</details>

<details>
<summary>ChatGPT</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole legal-prep pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

</details>
<!-- skill-readme:end -->
