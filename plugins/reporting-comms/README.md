# Reporting & Comms

Nine skills for the last mile: turning what an agent produced into something a person actually wants to read — and getting their judgment back.

Agents are good at generating volume and bad at presentation. These skills cover both halves of the problem — the *format* (a self-contained HTML artifact, an interactive plan, a comparison table) and the *prose* (removing AI tells, corporate register, and padding).

Eight of them run agent→human. `redline` runs the other direction: the human marks the artifact up in a browser and the agent applies what comes back.

---

## The skills

| Skill | Use it when |
| --- | --- |
| `html` | Output is complex enough that a wall of terminal text loses it — plans, code reviews, research, comparisons, configs, reports. Produces one self-contained, reading-first HTML file. |
| `recap-table` | Someone asks "what did you change?" or wants a before/after comparison. Produces the table, not another paragraph. |
| `writing-clearly-and-concisely` | Any prose a human will read — docs, commit messages, error messages, explanations. Applies Strunk's rules and cuts what isn't carrying weight. |
| `human-writing` | Text reads as machine-generated: corporate speak, generic phrasing, the familiar AI cadence. Rewrites toward something conversational and specific. |
| `redline` | The human needs to judge a draft, plan, or report and describing the problems in chat is slower than fixing them. Opens it in a browser for direct editing and anchored comments; returns one Markdown review. |
| `table` | Someone wants information as a table: options compared, items that share attributes, findings across cases, or prose that repeats the same fields. |
| `scrub-ai-tells` | Text is about to be published and may carry invisible Unicode, em dashes, curly quotes or ellipsis glyphs. A bundled Python script reports them, and rewrites only with `--write`. |
| `handoff` | A session is ending and a fresh one has to pick up the work. Produces one prompt to paste in. |
| `quick-recap` | A reply that finishes work should end with one green, yellow or red status line. Can also add that habit to `AGENTS.md` or `CLAUDE.md`. |

---

## Rule ownership

Each concern has one owner, so nine skills don't all fire on the same prompt.

| Skill | Owns |
| --- | --- |
| `html` | Static report rendering — the single-file artifact and its layout |
| `recap-table` | A recap of what changed, as a table (before/after) — inline, not a rendered page |
| `writing-clearly-and-concisely` | Concision and structure: cutting, ordering, sentence mechanics |
| `human-writing` | Register and voice: removing AI tells and corporate tone |
| `redline` | The return path — collecting a human's edits and anchored comments off a rendered artifact |
| `table` | General information as a table. A recap of what changed belongs to `recap-table` |
| `scrub-ai-tells` | Characters only: invisible Unicode and tell-tale punctuation. Rewriting sentences belongs to `human-writing` |
| `handoff` | A prompt that lets a fresh session resume the current work |
| `quick-recap` | The one-line status at the end of a reply |

The pairing worth keeping straight: **`writing-clearly-and-concisely` decides what to cut; `human-writing` decides how what remains should sound.** Run them in that order — tightening after a voice pass usually undoes it.

`redline` splits from all eight on **direction**, not subject. The others end when a person starts reading; `redline` starts there. It chains after any of them: render with `html`, mark up with `redline`, apply, repeat.

One rule crosses the pack and is worth stating once: **wording a human typed into a redline is final.** Neither prose skill may rewrite it, and no later editing pass may reflow it away. A skill that "improves" a human's own sentence has overruled the person the review existed to serve.

---

## What it looks like

<details>
<summary>Compatibility at a glance</summary>

| Skill | Claude Code | Claude app | Codex | ChatGPT | Other agents |
| --- | --- | --- | --- | --- | --- |
| handoff | ✔ | ◐ | ✔ | ◐ | ✔ |
| html | ✔ | ◐ | ✔ | ◐ | ✔ |
| human-writing | ✔ | ✔ | ✔ | ✔ | ✔ |
| quick-recap | ✔ | ◐ | ✔ | ◐ | ✔ |
| recap-table | ✔ | ✔ | ✔ | ✔ | ✔ |
| redline | ✔ | ✖ | ✔ | ✖ | ✔ |
| scrub-ai-tells | ✔ | ◐ | ✔ | ◐ | ✔ |
| table | ✔ | ✔ | ✔ | ✔ | ✔ |
| writing-clearly-and-concisely | ✔ | ✔ | ✔ | ✔ | ✔ |

✔ full · ◐ partial · ✖ no. What each host means, and the limits behind each mark: [Compatibility](../../README.md#compatibility).

</details>

Which skill to reach for depends on what you are handing a person. Prose gets the concision pass first and the voice pass second. `redline` brings the person's judgment back, and `recap-table` reports what their feedback changed.

![Choose a skill by what you are handing a person: prose, long output or an inline change summary; drafts and HTML go to redline for judgment, then edits are applied and reported with recap-table; table, scrub-ai-tells, handoff and quick-recap are used on their own.](assets/reporting-comms-workflow.svg)

Each example below is a short sample of a skill's output or a typical exchange. They use an invented project, a watering-tracker app called **Plant Ledger**. Every file, number, and sentence in them is made up.

<details>
<summary><code>html</code>: a summary page, laid out in order</summary>

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Can build the HTML file in the sandbox for download, without grounding in your repo.

**Use it when:** A plan, review or report is too long to read in the terminal.

**Try:** `/html turn this code review into a readable page`

**Skip it when:** The idea is still rough. Keep it in Markdown.

Example output, invented data (fictional project). The outline of a summary page: under 200 body words, and a drawing in every section after the title.

```text
artifacts/html/sprint-summary.html            (one file, inline CSS, no network)

Plant Ledger: sprint 14 summary
  What this is: the state of the reminders rework at the end of the sprint

AT A GLANCE      [ 12 files ]   [ 3 of 4 tasks done ]   [ 1 blocked ]
BODY             flow drawing: schedule > reminder queue > push > phone
                 bar chart: reminders sent late, 9% before > 1% after
DECISIONS        ● Queue moved to a background job
                 ● Retries capped at 3
OPEN AND NEXT    ○ Travel mode: blocked on the time-zone fix
```

</details>

<details>
<summary><code>recap-table</code>: what changed, as a table</summary>

[![Claude: Code full, app full](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%9C%94-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT full](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%9C%94-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

**Use it when:** You want a quick before and after of what changed.

**Try:** `/recap-table what did you change?`

**Skip it when:** The answer is one fact. Just say it in a sentence.

Example output, invented data (fictional project). One row for each change that actually moved.

| Area | Before | After |
| ------ | -------- | ------- |
| Reminder timing | Fired on a fixed daily timer | Fires at each plant's due time |
| Travel | Reminders kept firing while away | Paused, then caught up on return |
| Missed reminder | Silently dropped | Retried up to 3 times |

</details>

<details>
<summary><code>writing-clearly-and-concisely</code>: a sentence before and after Strunk's rules</summary>

[![Claude: Code full, app full](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%9C%94-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT full](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%9C%94-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

**Use it when:** You write docs, commit messages or error text that people must read fast.

**Try:** `Tighten this error message using the clear writing rules.`

**Skip it when:** The text must sound personal and casual. Use `human-writing`.

Example edit, invented text (fictional project).

> **Before:** It should be noted that reminders were not able to be delivered by the system in a number of cases when the user was traveling.
>
> **After:** Reminders failed for some traveling users.
>
> Rules applied: 10 (use active voice), 11 (put statements in positive form), 13 (omit needless words).

</details>

<details>
<summary><code>human-writing</code>: a "humanize this" rewrite with its change list</summary>

[![Claude: Code full, app full](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%9C%94-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT full](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%9C%94-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

**Use it when:** A draft sounds like an AI wrote it.

**Try:** `humanize this: [paste the draft]`

**Skip it when:** You only need shorter text with the same tone. Use `writing-clearly-and-concisely`.

Example exchange, invented text (fictional project).

```text
You:    humanize this: "We're thrilled to announce Travel Mode, a pivotal
        feature that seamlessly pauses your watering reminders while you're
        away, highlighting our commitment to plant lovers."

Agent:  Travel mode pauses your watering reminders while you're away.

        Change log:
        - cut "We're thrilled to announce" (enthusiastic opening)
        - cut "pivotal" and "seamlessly" (AI vocabulary, promotional)
        - cut "highlighting our commitment..." (trailing interpretation)
        - "Travel Mode" to "Travel mode" (Title Case Headings)
        Kept: the one claim, unchanged. Nothing added.
```

</details>

<details>
<summary><code>redline</code>: the review file that Send returns</summary>

[![Claude: Code full, app no](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%9C%96-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT no](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%9C%96-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

> **Limits.** Claude app: Needs a local browser and your Downloads folder. ChatGPT: Needs a local browser page and your Downloads folder, with no stated fallback.

**Use it when:** A person must judge a draft by editing it and commenting on exact quotes.

**Try:** `/redline draft-announcement.md`

**Skip it when:** A test or a tool can answer the question. Run that instead.

Example output, invented data (fictional project). Edits are the person's exact words and are applied verbatim. Comments are tied to a quote from the page.

```text
release-notes.redline.md

## Overall
Shorter. Lead with what users notice.

## Edits the human already made
### Lede
- before: Travel mode introduces a new paradigm for reminder scheduling.
- after:  Going away? Reminders now pause until you're back.

## Comments
### 1. Known issues
> may skip one watering across time zones
Say which time zones, or cut it.
```

</details>

<details>
<summary><code>table</code>: options compared side by side</summary>

[![Claude: Code full, app full](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%9C%94-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT full](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%9C%94-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

**Use it when:** You want options or findings side by side, so you can pick one.

**Try:** `/table compare the three reminder options`

**Skip it when:** You want a recap of what changed. Use `recap-table`.

Example output, invented data (fictional project). The cell that carries the answer is bold.

| Option | Works offline | Setup steps | Verdict |
| ------ | ------------- | ----------- | ------- |
| Phone push | no | 2 | Fine at home |
| On-device alarm | **yes** | 1 | **Best fit** |
| Email digest | no | n/a | Not tested |

Gaps: setup steps for the email digest were never counted.

</details>

<details>
<summary><code>scrub-ai-tells</code>: a report of the characters found</summary>

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Runs the script on pasted text or uploaded files when code execution is available; cannot scan or rewrite files on your machine.

**Use it when:** You are about to publish text that an AI wrote or edited.

**Try:** `/scrub-ai-tells docs/release-notes.md`

**Skip it when:** The sentences themselves sound machine-written. Use `human-writing`.

Example output, invented data (fictional project). A report only: the file is not changed.

```text
docs/release-notes.md:
  invisible     3
  em_dash       4
  curly_quote   6

13 tell(s) total
```

</details>

<details>
<summary><code>handoff</code>: a prompt that resumes the work in a new session</summary>

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Writes the handoff from the conversation or what you paste; cannot probe your local repo with git or gh.

**Use it when:** You are ending a session and the next one must pick up the work.

**Try:** `/handoff parking this for tomorrow`

**Skip it when:** The work is finished and nothing is left to resume.

Example output, invented data (fictional project). Shortened: a real handoff has more sections and runs 600 to 1500 words.

```text
# RESUME plant-ledger — handoff

## Why we're here (strategic frame)
Reminders keep firing while people travel, so they mute the app.

## In-flight state
- **Branch**: feat/travel-mode
- **Uncommitted**: src/reminders/pause.ts
- **Open PRs on this branch**: none

## Next concrete action
On feat/travel-mode, finish the catch-up step in
src/reminders/pause.ts, then run the reminder tests.

## Free-text note
parking this for tomorrow
```

</details>

<details>
<summary><code>quick-recap</code>: the status line that ends a reply</summary>

[![Claude: Code full, app partial](https://img.shields.io/badge/Claude-Code%20%E2%9C%94%20%C2%B7%20app%20%E2%97%90-brightgreen)](../../README.md#compatibility) [![Codex / ChatGPT: Codex full, ChatGPT partial](https://img.shields.io/badge/Codex%20%2F%20ChatGPT-Codex%20%E2%9C%94%20%C2%B7%20ChatGPT%20%E2%97%90-brightgreen)](../../README.md#compatibility) [![Other agents: full](https://img.shields.io/badge/Other%20agents-%E2%9C%94-brightgreen)](../../README.md#compatibility)

> **Limits.** Claude app and ChatGPT: Writes the status line; cannot add the standing instruction to the AGENTS.md or CLAUDE.md on your machine.

**Use it when:** You want to see at a glance whether the work is done, nearly done or stuck.

**Try:** `/quick-recap end each finished task with a status line`

**Skip it when:** The reply only asks or answers a clarifying question.

Example lines, invented data (fictional project). One of these is the last line of a reply.

```text
🟢 Travel mode pauses reminders; reminder tests pass
🟡 Retry cap added; needs a check on a real phone
🔴 Need the push service key to send a test reminder
```

</details>

---

## Install

### Claude Code

```text
/plugin marketplace add stylusnexus/agent-plugins
/plugin install reporting-comms@stylus-nexus
```

Skills are namespaced: `/reporting-comms:html`, `/reporting-comms:redline`.

### Codex

```text
codex plugin marketplace add stylusnexus/agent-plugins
codex plugin add reporting-comms@stylus-nexus
```

In Codex, type `$` and a skill name to use it (`$reporting-comms:html`; Codex prefixes plugin skills with the pack name), or run `/skills` to pick one.

### Everything else — Cursor, Copilot, Gemini CLI, Windsurf, Zed, opencode, Cline, Continue, Hermes, and ~60 more

```bash
npx skills add stylusnexus/agent-plugins --skill html human-writing recap-table redline writing-clearly-and-concisely table scrub-ai-tells handoff quick-recap
```

Skills arrive un-namespaced on this path, so most agents invoke them as `/html`, `/redline`; Windsurf uses `@html`, opencode shows `/html` only when the skill sets an opencode-specific metadata field, and Gemini CLI activates a skill itself after you approve it.

## License

MIT © Stylus Nexus Holdings LLC — see the [repository LICENSE](../../LICENSE).
