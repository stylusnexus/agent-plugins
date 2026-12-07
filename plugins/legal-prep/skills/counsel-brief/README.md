> [!IMPORTANT]
> **What this is, and what it is not.**
>
> **It is** preparation for a lawyer: it gathers what is live, what changed and what your old documents now get wrong, flags where your documents, your product and your tracker disagree, then writes a brief for counsel and a plain-words summary for founders, with every legal question laid out, its evidence and its status. It also checks a standard list of topics (privacy and GDPR, VAT, the EU AI Act, licenses, takedowns and more) and tells you which ones your own documents never raise.
>
> **It is not** legal advice or a replacement for a lawyer. It is not a compliance check, a certification, or a guarantee that nothing was missed (our best test run still missed 3 of 17 known facts). It flags a disagreement but never says whether it is unlawful. It never decides, files, sends or publishes anything. Every legal reading comes out as a question for counsel.

> [!NOTE]
> **What comes out:** one folder of Word files, built in two tiers: the cover and the two briefs first (00 to 02), then the full-detail files (03 and up). No PDFs. See [What you get](../../README.md#what-you-get) in the pack README for the file list, labels, and how to send it. A finished example, built from invented data, is in [`samples/hartwell-bakery/`](samples/hartwell-bakery/README.md).

<!-- skill-readme:begin -->
# counsel-brief

Build a lawyer-ready legal package for a small business: one register that shows each legal question, what is still open, what was decided, what is live, and the linked tracker issues, plus a plain-words founders summary. Use before a lawyer consult, a launch, or a funding or partner review - "prep for the lawyer", "legal package", "what do we need to ask counsel". Prepares you for counsel; it is not legal advice.

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Works from files you upload and runs the stages in order, with no helper agents. It cannot open your tracker, code or live site, so those facts are labeled reported, and the helper scripts need a local machine.

Part of the [legal-prep](../../README.md) pack.

## When and how to use it

**Use it when:** You have a lawyer consult, a launch, or a partner or funding review coming, and your legal questions are spread over old notes, contracts and a task list.

**Try:** `Build a legal package from the Hartwell Bakery folder for Thursday's lawyer consult.`

**Skip it when:** You need a policy drafted or reviewed. Use `legal-docs` in the hardening pack.

## What it looks like

Example output, invented data (fictional business). This is AI preparation, not legal advice.

```text
COUNSEL BRIEF: Hartwell Bakery            Status as of 2026-12-02 · confidential

Q3  URGENT  Flour supply contract renews itself
Open sub-questions   Is written notice by email valid? Can we renegotiate price first?
Decisions we made    None recorded. (NOT FOUND)
Live or not live     Contract in force; renews for 2 years unless notice is given
                     60 days before the term ends, about December 30, 2026.
                     (SEEN in the signed contract, checked 2026-12-02)
Issues and status    Task 9 "review flour contract": open

Q5  SOON    Allergen wording on labels and website
Open sub-questions   Which wording does the law require for our kitchen?
Decisions we made    Two decisions disagree. Owner, Sept 2: "May contain nuts".
                     Co-owner, Nov 18: "Made in a kitchen that handles nuts".
                     The owners pick.
Live or not live     NOT LIVE: the website has no allergen notice. Task 14 is
                     ticked done with no proof.
Issues and status    Task 14: marked done, no evidence

Stale in the September summary
- "Online ordering is not live yet" -> launched October 12 (page text seen)
- "Nothing signed with the delivery service" -> agreement signed October 20
Removed before sharing: the owner's home address (1 place)
```

## Install

<details>
<summary>Claude Code (CLI)</summary>

Add the marketplace once, then install the pack:

```bash
claude plugin marketplace add stylusnexus/agent-plugins
claude plugin install legal-prep@stylus-nexus
```

Inside a session, `/plugin marketplace add stylusnexus/agent-plugins` and `/plugin install legal-prep@stylus-nexus` do the same. This installs the whole legal-prep pack, so patent-prep comes with it.

Call it as `/legal-prep:counsel-brief`, or let it start on its own when your request matches.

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

This installs the whole legal-prep pack, so patent-prep comes with it. In Codex, type `$` and the skill name (`$legal-prep:counsel-brief`), or run `/skills` to pick it.

</details>

<details>
<summary>Other agents, Skills CLI</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) finds the agents you have and writes the skill into each one's skills folder.

```bash
npx skills add stylusnexus/agent-plugins --skill counsel-brief
```

Skills arrive without a pack prefix: `/counsel-brief` in most agents and `@counsel-brief` in Windsurf. opencode shows `/counsel-brief` only when the skill sets an opencode-specific metadata field, and Gemini CLI starts a skill itself after you approve it.

**Note:** The helper scripts need Python 3, and the tracker script needs the GitHub CLI. Without helper agents the stages run in order.

</details>

<details>
<summary>Other agents, by folder</summary>

`.agents/skills` is read by Codex, Gemini CLI, Antigravity CLI, Cursor, GitHub Copilot, opencode and Windsurf. Claude Code reads `.claude/skills`. Cline does not read `.agents/skills`; use `.cline/skills` or `.claude/skills` there.

Copy the skill folder:

```bash
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p .agents/skills
cp -R agent-plugins/plugins/legal-prep/skills/counsel-brief .agents/skills/
```

**Note:** The helper scripts need Python 3, and the tracker script needs the GitHub CLI. Without helper agents the stages run in order.

</details>

<details>
<summary>Claude app (partial)</summary>

1. Turn on **Code execution and file creation** in **Settings > Capabilities**. On Team and Enterprise plans, an owner controls this.
2. Zip the skill folder, so the ZIP holds the `counsel-brief` folder:

   ```bash
   git clone --depth 1 https://github.com/stylusnexus/agent-plugins
   cd agent-plugins/plugins/legal-prep/skills
   zip -r counsel-brief.zip counsel-brief
   ```

3. In Claude, open **Customize > Skills**, click **+**, then **+ Create skill**, choose **Upload a skill** and pick `counsel-brief.zip`.

**Limit:** Works from files you upload and runs the stages in order, with no helper agents. It cannot open your tracker, code or live site, so those facts are labeled reported, and the helper scripts need a local machine.

</details>

<details>
<summary>ChatGPT (partial)</summary>

ChatGPT gets this skill through the Codex plugin, which brings the whole legal-prep pack. Run the two Codex commands above, then in ChatGPT type `@` and the skill name.

**Limit:** Works from files you upload and runs the stages in order, with no helper agents. It cannot open your tracker, code or live site, so those facts are labeled reported, and the helper scripts need a local machine.

</details>
<!-- skill-readme:end -->
