# Design Suite

A design lead plus thirteen focused skills for creative exploration and UI/UX work: brainstorming unusual concepts, user flows and screen states, interface polish (spacing, type, colour, motion), art direction for websites and app screens, accessibility review against WCAG 2.2, dashboards, mobile and responsive design, Apple and Android platform conventions, information architecture, chat and assistant interfaces, screenshot feedback, user research and developer handoff.

The creative partner develops ideas with you. For interface reviews, the design team inspects the available evidence, labels findings as expert review and identifies checks that still need real users, a browser or assistive technology.

---

## The skills

| Skill | Use it when |
| --- | --- |
| `ui-ux` | You are designing or reviewing a flow, screen, form, or state, or want a design brief or an implementation handoff. The entry point: it frames the user task, then routes to the skills below. |
| `interface-polish` | A screen works but looks uneven: spacing, radii, shadows, type, colour, dark mode, motion, or missing hover, focus, loading, empty and error states. |
| `art-direction` | A page or screen looks generic, templated or "AI-made", or you are building a landing page, portfolio, product page or app screen and want a deliberate look: it deals researched directions, enforces a no-slop house style and checks the result in a real browser. |
| `accessibility-review` | You want a keyboard, screen-reader, contrast, reflow, target-size or motion review against WCAG 2.2 AA, with prioritised findings and fixes. |
| `dashboard-design` | You are designing or fixing a dashboard, console, status view, or data-heavy screen, including stale, missing and partial data. |
| `creative-partner` | Explore three increasingly daring ideas, then develop one or a combination through conversation. |
| `conversation-design` | You are designing or reviewing a chat, assistant or bot: replies and openers, what happens when input fails, escape routes to a person, context across turns, tone, and the chat screen itself (typing, streaming, stop, retry). |
| `mobile-design` | A flow must work on phones and small windows: touch targets, navigation, mobile forms, slow or offline networks, and web-versus-native questions. |
| `apple-platform-design` | A screen ships on iOS, iPadOS, macOS or watchOS and must follow Apple conventions: tab bars and sheets, Dynamic Type, SF Symbols, safe areas, haptics, the Mac menu bar, VoiceOver and Reduce Motion handling. |
| `android-platform-design` | A screen ships on Android and must follow Material 3 and platform behaviour: navigation bar, rail and drawer by window size, edge-to-edge, predictive back, dynamic color, 48dp targets, TalkBack and font scaling. |
| `screenshot-feedback` | You tested a terminal box, a web page or an app screen and sent screenshots. It reads only what is visible, asks several design agents in parallel, ranks the findings, and applies only the items you approve. |
| `information-architecture` | You are organising navigation, labels, taxonomy, URLs or content types, or chasing a "people cannot find X" report. |
| `user-research` | You are planning research (an interview guide, usability test or survey) or turning notes, responses or feedback into themes with evidence. |
| `design-handoff` | A settled design needs a developer spec: layout, tokens, components, states, interactions, breakpoints and accessibility. |

Twelve Claude Code agents ship alongside, each a bounded role that reads the matching skill first: `ui-ux-lead` (the design lead), `design-ui-engineer` (implements an approved design), `dashboard-designer`, `accessibility-expert`, `mobile-design-expert`, `apple-design-expert`, `android-design-expert`, `information-architect`, `ux-designer` (checks that users can find things, reviews changes for UX regressions, files issues), `ethics-reviewer` (read-only: manipulative patterns, consent, cancellation and data handling; design-level, not legal advice), `design-system-auditor` (read-only: duplicates, naming, intake rules and token discipline) and `direction-reviewer` (judges a built page from screenshots and the direction sheet only; pages, not app screens). They ship as Claude Code agents in `agents/` and as Codex agents in `codex-agents/` (generated from the Claude ones, with a test that keeps them in step). The Skills CLI installs skills, not agents. Every skill works without them. How the agents work together: `ui-ux-lead` routes to the specialists; a specialist never delegates. When a finding belongs to another role, it ends with `Out of scope: <role>, <reason>` and the caller (the lead, or you) decides whether to route it. This is a convention of this pack, written into each agent's instructions. Neither Claude Code nor Codex documents how a specialist treats such a line, so the agents follow it as an instruction rather than a platform feature. If you run a specialist directly, with no lead agent, you get the one-line `Out of scope` notes and start the named agent yourself.

The `ux-review` skill in the [`ship-pipeline`](../ship-pipeline) pack rates screenshots against a UX checklist. This pack's skills are complementary: they work from the product, its code and your description rather than from a folder of screenshots, and `ux-review` can feed them findings to act on. Start directly with `screenshot-feedback` when you have test screenshots. Design reviewers return ranked findings, and you choose which changes to apply. With your permission, `ux-review` can capture screenshots of a web page.

---

## Rule ownership

`ui-ux` owns the task, the flow and the order of work. Each other skill owns one concern and defers the rest.

| Skill | Owns |
| --- | --- |
| `ui-ux` | The user task, flow and full state set, the heuristic review, the design brief, and the handoff, plus ethics and consent review (design-level, not legal advice) and attention and trust checks |
| `interface-polish` | Visual detail: spacing scale, radii, shadows, type, colour tokens, motion, and the state matrix, plus design-system audit and token discipline. Report-only unless asked to implement |
| `art-direction` | The visual idea and look of a page or screen: the chosen direction, type system, palette, photographs, section blueprints, the browser inspection and look-and-fix loop, a source lint whose rules can be waived with a recorded reason, and a redesign check that the new page kept the old page's links, forms and fields, with an up-front warning on framework pages whose click handlers it cannot see |
| `accessibility-review` | WCAG 2.2 AA findings, evidence tags (verified or needs test), component-pattern checks reported by component, and the list of checks not performed. Never states that an interface is compliant |
| `dashboard-design` | Decision-first layout, freshness and provenance, data states, thresholds, chart and number choices, and chart integrity checks |
| `creative-partner` | Three creative directions, one move at a time on the chosen idea, and a visual prototype or technical handoff when requested |
| `conversation-design` | The script and flow of a conversation: bounded choices, repair paths for every input that can fail, escape and handoff, context rules, voice, drop-off measurement, and the chat-specific states. Accessibility and consent details defer to `accessibility-review` and `ui-ux` |
| `mobile-design` | Platform-neutral touch (including reach zones and target sizes), narrow-width layout, input and keyboards, asset and loading checks, offline behaviour, and the web-versus-native question |
| `apple-platform-design` | Apple conventions: tab bars, navigation stacks, sheets, SF Symbols, Dynamic Type, safe areas, haptics, iPad multitasking, the macOS menu bar and windows, watchOS screens, and the design-level VoiceOver and Reduce Motion hooks |
| `android-platform-design` | Android and Material 3 conventions: navigation bar, rail and drawer, window size classes, edge-to-edge, predictive back, dynamic color, snackbars and dialogs, and the design-level TalkBack and font-scale hooks |
| `screenshot-feedback` | Reading screenshots without inventing text, the finding format, ranking to 7 items, and asking before any change. Hands screen capture to `ux-review` (ship-pipeline pack) when the person agrees. |
| `information-architecture` | Hierarchy, navigation, labels, taxonomy, URLs and the content model, with a redirect plan for any move |
| `user-research` | Research plans, instruments, and synthesis of supplied material into themes with sources. Never invents participants, quotes or counts, and does not contact anyone without your yes |
| `design-handoff` | The developer spec from a settled design: values traced to their source, unknowns written "Not found" |

Exact contrast ratios, target sizes and screen-reader behaviour belong to `accessibility-review`; `interface-polish` and the two platform skills point there rather than restating them. `mobile-design` keeps the rules that hold on any phone (touch, offline, forms); `apple-platform-design` and `android-platform-design` own what is specific to one platform, and each says which platform value (44 pt, 48 dp) it is quoting. Product strategy, pricing and priority stay with you.

No skill publishes, merges, deploys, or contacts users. Plans, reviews and proposals come back to you.

---

## Deeper checks

Each skill keeps its core in `SKILL.md` and opens reference files only when a question needs them. These are the checks added beyond the core, grouped by skill.

| Skill | Deeper checks it can run |
| --- | --- |
| `ui-ux` | **Ethics and consent review** (design-level, not legal advice): total cost before the last step, guest checkout, cancelling as easy as signing up, optional extras off by default, reject as prominent as accept on cookie banners, a stated purpose and retention period for every form field, self-service view and delete, consent that is specific and as easy to withdraw as to give, permissions asked at the moment of use. **Attention and trust:** a five-second test, a first-click test, an attention budget per screen, a "what moved" cue after a redesign, and a named fear answered beside each action. |
| `dashboard-design` | **Chart integrity** for dashboards, analysis and reports: each chart tagged ugly, misleading or wrong; the chart chosen by the message; bars and areas that start at zero; categories sorted by value; error bars that say what they show; smoothing that is disclosed; overplotting handled; palettes that work for colour-blind readers; a caption that states the claim; vector or PNG export, never JPEG. |
| `interface-polish` | **Design-system audit:** an inventory grouped by the job each element does, duplicate counts, names that survive a restyle, a rule that a pattern is added on its second real use, an exception log, principles ranked and pinned to real screens, a named owner. **Token and motion discipline:** breakpoints that change a few tokens, one declared set of motion durations, lists derived from the data, every status handled with a loud fallback. |
| `mobile-design` | **Touch zones:** centre-out placement, target sizes that differ by screen zone, designing to a hit radius, whole-row targets, undo instead of confirm, fields per step, tab and carousel limits, a check on a real device. **Assets and loading:** served size against displayed size, reserved space, image format and quality choices, font loading, a byte budget, and a page that still renders when a third-party script fails. |
| `accessibility-review` | **Component patterns:** tabs, menus, tooltips versus toggletips, collapsibles, carousels, theme switches, load-more lists and icon-only controls, with findings reported by component and one native replacement named, not one ticket per rule. |
| `art-direction` | **Feeling and signature:** one named feeling and its strength before designing, a feeling for each journey step, an element behind every brand word, one signature detail repeated across templates, near-miss offsets flagged, photographs re-cropped for phones. |

The ethics and design-system checks also have read-only agents: `ethics-reviewer` and `design-system-auditor`. Like every skill here they are expert review, not user research, a legal opinion or an audit.

---

## What it looks like

<details>
<summary>Compatibility at a glance</summary>

| Skill | Claude Code | Claude app | Codex | ChatGPT | Other agents |
| --- | --- | --- | --- | --- | --- |
| accessibility-review | ✔ | ◐ | ✔ | ◐ | ✔ |
| android-platform-design | ✔ | ✔ | ✔ | ✔ | ✔ |
| apple-platform-design | ✔ | ✔ | ✔ | ✔ | ✔ |
| art-direction | ✔ | ◐ | ✔ | ◐ | ◐ |
| conversation-design | ✔ | ✔ | ✔ | ✔ | ✔ |
| creative-partner | ✔ | ◐ | ✔ | ◐ | ◐ |
| dashboard-design | ✔ | ✔ | ✔ | ✔ | ✔ |
| design-handoff | ✔ | ✔ | ✔ | ✔ | ✔ |
| information-architecture | ✔ | ✔ | ✔ | ✔ | ✔ |
| interface-polish | ✔ | ◐ | ✔ | ◐ | ✔ |
| mobile-design | ✔ | ✔ | ✔ | ✔ | ✔ |
| screenshot-feedback | ✔ | ◐ | ✔ | ◐ | ◐ |
| ui-ux | ✔ | ✔ | ✔ | ✔ | ✔ |
| user-research | ✔ | ✔ | ✔ | ✔ | ✔ |

✔ full · ◐ partial · ✖ no. What each host means, and the limits behind each mark: [Compatibility](../../README.md#compatibility).

</details>

The design workflow starts with `ui-ux`, brings in Creative Partner for open-ended briefs, and uses specialist review, polish and accessibility passes to refine the design. Start with `screenshot-feedback` to review test screenshots and choose which findings to act on.

![UI/UX routes open-ended briefs to Creative Partner and resumes when the user chooses a direction. Screenshot feedback starts with test screenshots, ranks findings from read-only design review, and applies only changes the user approves.](assets/design-suite-workflow.svg)

Each example below is a short sample of a skill's output. They all use one invented product, **Quill**, an invoicing app for freelancers. The screens, numbers and findings are made up. No skill publishes or changes anything on its own; every sample is a draft for you to review.

<details>
<summary><code>screenshot-feedback</code>: ranked design feedback from your test screenshots</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents partial
> **Limits.** Claude app and ChatGPT and Other agents: Requires image input. Without specialist agents, the host reviews from the four perspectives itself.

**Use it when:** You tested a terminal box, a web page or an app screen and want design feedback from the screenshots.

**Try:** `Here is a screenshot of the Quill invoice form after I tried to send it. Give design feedback on this.`

**Skip it when:** You want a review of the UI source code, a contrast calculation from code or a full redesign. Use the matching skill.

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

</details>

<details>
<summary><code>creative-partner</code>: three ways to reimagine an invoice</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents partial

> **Limits.** Claude app and ChatGPT and Other agents: Visual prototypes depend on the available rendering and preview tools. In a text-only session the partner can provide a captioned storyboard.

**Use it when:** You want wild ideas or have a strange idea you want someone to explore with you.

**Try:** `What could a Quill invoice let a client experience?`

**Skip it when:** You already chose a flow and need its screens and states designed. Use ui-ux.

1. Tap a line item to hear the freelancer recall the moment a stubborn problem finally gave way.
2. Unfold the invoice into an illustrated map. Each stop shows a decision the client made that changed the work.
3. The client writes the last line item themselves, naming what mattered most and assigning it a price. One client might welcome the chance to reward invisible work. Another might resent negotiating after delivery.

Which detail would you keep, combine, or push further?

</details>

<details>
<summary><code>ui-ux</code>: a design brief with findings tagged by kind</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You are designing or reviewing a flow, screen or state and want a brief before anyone builds.

**Try:** `Review the Quill "send invoice" flow and write a design brief.`

**Skip it when:** The question is only about one area, such as navigation labels or contrast. Use the matching skill.

Example output, invented data (fictional product). This is an expert heuristic review, not user research.

```text
BRIEF: Send invoice                       Evidence: code + 3 screenshots supplied
User and task   freelancer sends a finished invoice to a client in under a minute
Unknown         how often clients ask for a resend (MISSING INFORMATION)

Finding                                           Kind            Severity
Send button looks the same when disabled           observation     high
No state shown while the email is sending          observation     high
Users may think "Send" also marks it paid          interpretation  medium (test it)
Add a sending state and a "Sent to ana@example.com" confirmation   recommendation

Acceptance criteria
- Send is disabled with a stated reason until a client email is set
- A sending, sent and failed state each exist, and failed offers Retry
Needs real users: does "Send" read as "mark paid"? Run a five-person test.
```

</details>

<details>
<summary><code>interface-polish</code>: a before/after table by design principle</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents full

> **Limits.** Claude app and ChatGPT: Reviews code or screenshots you paste or upload; the source pass over a whole project needs the repo. The optional scan script needs a local checkout.

**Use it when:** A screen works but spacing, radii, type, colour or motion feel inconsistent.

**Try:** `Polish the Quill invoice list. Report only; do not edit files.`

**Skip it when:** You need exact contrast ratios or screen-reader behaviour (use accessibility-review), or a full redesign (use ui-ux).

Example output, invented data (fictional product). The report uses the project's own tokens, and nothing here was verified in a browser.

```text
Mode: report only          Design system used: tailwind.config.ts

Principle        Before                              After                      File
Spacing scale    gap-[13px] between rows            gap-3 (token)              InvoiceList.tsx
Transitions      transition: all 300ms              transition-colors 150ms    Row.tsx
Radius           card rounded-lg inside rounded-lg  inner rounded-md            Card.tsx

Not fixed
Severity  Finding                                           File
medium    Empty list shows a blank area, no empty state     InvoiceList.tsx

Could not verify: dark mode and 320px width (no browser available)
```

</details>

<details>
<summary><code>art-direction</code>: a chosen direction, then a look-and-fix loop on screenshots</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents partial

> **Limits.** Claude app and ChatGPT: No local Node or Chrome to run the direction, inspect, redesign-check and lint scripts; the written art-direction guidance still applies to pages you describe or paste. Other agents: The scripts (the inspector and the redesign check) need Node 22+ and a local Chrome-family browser (Chrome, Edge or Chromium); without them only the written guidance applies.

**Use it when:** A landing page, portfolio, product page or app screen looks generic or "AI-made" and you want a deliberate, researched look.

**Try:** `Art-direct the Quill landing page. Deal me directions and build the one I pick.`

**Skip it when:** You need an accessibility verdict, a flow or information architecture. Use the matching skill. Use `interface-polish` for small spacing and state fixes on a look that is already decided.

Example output, invented data (fictional product). The directions and findings below are made up for the sample.

```text
Brief: Quill, invoicing for freelancers      Idea: "paid on time, quietly"
Dealt   1 Ledger paper (warm, serif)   2 Field notes (grid, mono accents)   3 Plain speech (large type, one colour)
Chosen  1 Ledger paper    Type: serif display + grotesque body    Palette: cream, ink, one green
Built   hero, how it works, pricing, FAQ     Section blueprints applied: 4
Inspect (real browser, 390 and 1440 px)
  hero headline overflows at 390 px             fixed: clamp() on the display size
  three equal icon cards under the hero         fixed: replaced by one worked example
  placeholder photo copy ("Lorem")              open: needs a real photograph
Lint: 0 slop patterns remaining
```

</details>

<details>
<summary><code>accessibility-review</code>: prioritised findings with fixes and checks not performed</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app partial · Codex full · ChatGPT partial · Other agents full

> **Limits.** Claude app and ChatGPT: Reviews code or screenshots you paste or upload; the source pass over a whole project needs the repo. The optional contrast script takes colours you type in.

**Use it when:** You want a WCAG 2.2 AA review of keyboard, focus, names, contrast, forms or motion.

**Try:** `Review the Quill invoice form for accessibility.`

**Skip it when:** You want a compliance statement, a VPAT, or caption review. None of those can come from this skill.

Example output, invented data (fictional product). Each finding is tagged VERIFIED (seen in source) or NEEDS-TEST (needs a browser or assistive technology).

```text
A1  Serious  WCAG 3.3.1 (A)   InvoiceForm.tsx:84
Observed    <input> for "Client email" has only a placeholder; error shown in red text
Affects     screen-reader users: the field has no accessible name, the error is not announced
Fix         <label htmlFor="email">Client email</label> and aria-describedby="email-error"
Evidence    VERIFIED (source)

A2  Moderate  WCAG 1.4.3 (AA)  tokens.css:12
Observed    #8a8a8a text on #ffffff measures 3.45:1 (needs 4.5:1)
Fix         use #767676 (4.54:1) or darker
Evidence    VERIFIED (computed)

Checks not performed: keyboard walk-through, 200% zoom, VoiceOver (no browser or device)
Summary     2 findings in the source pass. This is not a conformance statement.
```

</details>

<details>
<summary><code>dashboard-design</code>: layout by decision, with a state table</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** A dashboard is noisy, looks healthy when it should not, or is being designed from scratch.

**Try:** `Design the Quill revenue overview for a freelancer who checks it each Monday.`

**Skip it when:** You only need a chart type for one number. Ask directly.

Example output, invented data (fictional product). Thresholds are labelled recommended and need owner confirmation.

```text
User and decision   freelancer, weekly: "who do I chase this week?"   (cadence: assumption)
Layout by priority  1 overdue invoices (count, total, oldest)   2 due this week   3 paid this month

Signal             Source             Freshness     States designed
Overdue total      invoices table     live          loading, empty ("nothing overdue"), error
Bank sync          bank provider      checked 09:12 stale after 24 h (recommended), unavailable
"All clear" shows only when the bank sync is fresh. Otherwise: "Bank not checked since 09:12".
Open question   which overdue age should turn red? (owner decision)
```

</details>

<details>
<summary><code>conversation-design</code>: a repair path for each input that can fail</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You are designing or reviewing a chat, assistant or bot and want to know what happens when things go wrong.

**Try:** `Review the Quill assistant that helps freelancers send an invoice by chat.`

**Skip it when:** The question is about a form or a dashboard with no conversation in it. Use the matching skill.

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

</details>

<details>
<summary><code>mobile-design</code>: per-screen rules checked at a stated viewport</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** A flow must work on phones, or a desktop layout needs to adapt to narrow widths.

**Try:** `Adapt the Quill invoice list and send flow for phones.`

**Skip it when:** The question is about desktop-only layout, or you want a native app built.

Example output, invented data (fictional product). Device mix and connectivity are unknown, so they are marked.

```text
Screen: Invoice list         Device mix: MISSING INFORMATION
Priority    1 status + amount   2 client   3 due date   (actions in a row menu)
Layout      narrow: single column cards   medium: two-line rows   wide: table
Controls    Send button 48 px high (recommended); row menu target 44 x 44 px
Navigation  bottom bar with 3 items; back returns to the list with filters kept
States      empty, loading, offline ("Will send when you are back online"), error
Input       client email field: type=email, autocomplete=email
Accept      at 320 CSS px wide and 200% text size, nothing scrolls sideways
Web or native   responsive web is enough for this flow (product owners decide)
```

</details>

<details>
<summary><code>apple-platform-design</code>: findings by guideline area, with checks not performed</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** A screen ships on iPhone, iPad, Mac or Apple Watch and should feel native.

**Try:** `Review the Quill invoice list for iPhone and iPad against the Human Interface Guidelines.`

**Skip it when:** The question is platform-neutral (use mobile-design), needs exact contrast ratios or screen-reader testing (use accessibility-review), or is about Android.

Example output, invented data (fictional product). This is expert review from source and screenshots, not a device test.

```text
Expert review against Apple Human Interface Guidelines, OS assumed: MISSING INFORMATION
Screen: Invoice list     Platforms: iPhone, iPad

H1  high    Navigation   Hamburger menu holds all five sections
            Fix          tab bar with Invoices, Clients, Reports, Settings; sidebar on iPad
H2  high    Dynamic Type Amount and status sit in one row with a fixed 44 pt height
            Fix          text styles, and stack the row at accessibility sizes
H3  medium  Sheets       "New invoice" sheet closes on swipe-down and drops typed data
            Fix          ask before discarding (Discard, Keep Editing)
H4  medium  Gestures     Delete is available only as a swipe action
            Fix          add Delete to the row's context menu and the detail screen
Evidence    all four VERIFIED from source; none run on a device

Checks not performed: device or simulator run, VoiceOver, largest text size, Reduce Motion, iPad Split View, App Review
```

</details>

<details>
<summary><code>android-platform-design</code>: findings by window size class, with checks not performed</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** A screen ships on Android phones, tablets or foldables and should follow Material 3 and platform behaviour.

**Try:** `Review the Quill invoice list on Android across phone and tablet widths.`

**Skip it when:** The question is platform-neutral (use mobile-design), needs exact contrast ratios or screen-reader testing (use accessibility-review), or is about Apple platforms.

Example output, invented data (fictional product). This is expert review from source and screenshots, not a device test.

```text
Expert review against Material Design 3 and Android developer guidance, versions assumed: MISSING INFORMATION
Screen: Invoice list     Window classes: compact, medium

A1  high    Adaptive     Bottom bar is kept at medium width, with a stretched single column
            Fix          navigation rail at medium; list-detail layout
A2  high    Edge-to-edge Send button sits under the gesture bar on the invoice form
            Fix          apply system bar and keyboard insets to the bottom action area
A3  medium  Back         Back press is intercepted with the old back method, so no preview shows
            Fix          use the back callback API; ask before discarding a draft
A4  medium  Targets      Row menu icon is 32dp with no padding
            Fix          48dp touch target around the icon
Evidence    all four VERIFIED from source; none run on a device

Checks not performed: device or emulator run, TalkBack, largest font scale, foldable, three-button navigation, Play policy
```

</details>

<details>
<summary><code>information-architecture</code>: a hierarchy, label table and task paths</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** Navigation, labels or URLs are being reorganised, or people cannot find something.

**Try:** `Reorganise the Quill settings menu; people cannot find tax settings.`

**Skip it when:** You want visual styling for the menu. Use interface-polish.

Example output, invented data (fictional product). The walkthrough is expert review, not a tree-test result.

```text
Settings
  Account         profile, password, email
  Billing         plan, payment method
  Invoicing       numbering, due dates, tax rates   <- moved from "Advanced"
  Integrations    bank sync, calendar

Current label  Proposed label   Reason
Advanced       Invoicing        "Advanced" says nothing; tax and numbering live here
Task path      "Add VAT rate": Settings > Invoicing > Tax rates (3 steps)
Redirect       /settings/advanced -> /settings/invoicing (proposal, not applied)
Needs real users: a 5-participant tree test of the new labels. Results: MISSING INFORMATION.
```

</details>

<details>
<summary><code>user-research</code>: themes traced to sources, with what they do not show</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** You need an interview guide, usability test or survey, or have research material to turn into themes.

**Try:** `Synthesize these four Quill invoicing interview notes into themes with evidence.`

**Skip it when:** You want an expert review of a screen with no participants (use ui-ux).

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

</details>

<details>
<summary><code>design-handoff</code>: a build spec that marks what the design does not say</summary>

[Compatibility](../../README.md#compatibility) · Claude Code full · Claude app full · Codex full · ChatGPT full · Other agents full

**Use it when:** A design is settled and a developer needs to build it.

**Try:** `Write the developer handoff for the Quill send-invoice dialog from this mockup.`

**Skip it when:** The design is still being decided (use ui-ux).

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

</details>

---

## Install

### Claude Code

```text
/plugin marketplace add stylusnexus/agent-plugins
/plugin install design-suite@stylus-nexus
```

Skills are namespaced: `/design-suite:ui-ux`. The twelve agents install with the plugin.

### Codex

```text
codex plugin marketplace add stylusnexus/agent-plugins
codex plugin add design-suite@stylus-nexus
```

In Codex, type `$` and a skill name to use it (`$design-suite:ui-ux`; Codex prefixes plugin skills with the pack name), or run `/skills` to pick one.

The Codex agents are separate files, not part of the plugin install. Copy them once:

```text
git clone --depth 1 https://github.com/stylusnexus/agent-plugins
mkdir -p ~/.codex/agents
cp agent-plugins/plugins/design-suite/codex-agents/*.toml ~/.codex/agents/
```

Start a new Codex session afterwards. Each agent reads the matching skill first, so install the plugin too.

Codex agent files have no tool list, so the no-edit rule of the ux-designer, ethics-reviewer and design-system-auditor, and the direction-reviewer's read-only rule and its rule to read only the files it is handed, are only written instructions on Codex. Run them in a read-only sandbox (`codex exec -s read-only` or `codex --sandbox read-only`). If the sandbox stops the ux-designer reaching the issue tracker, it lists what it could not do.

### Everything else — Cursor, Copilot, Gemini CLI, Windsurf, Zed, opencode, Cline, Continue, Hermes, and ~60 more

```bash
npx skills add stylusnexus/agent-plugins --skill accessibility-review android-platform-design apple-platform-design art-direction conversation-design creative-partner dashboard-design design-handoff information-architecture interface-polish mobile-design screenshot-feedback ui-ux user-research
```

Skills arrive un-namespaced on this path, so most agents invoke them as `/ui-ux`; Windsurf uses `@ui-ux`, opencode shows `/ui-ux` only when the skill sets an opencode-specific metadata field, and Gemini CLI activates a skill itself after you approve it.

## Prerequisites

None for most of the skills. `art-direction` is the exception: its draw, inspect, redesign-check and lint tools need Node 22+, and the inspector and the redesign check need a locally installed Chrome, Edge or Chromium. Network access is needed only for the optional `assets.mjs` picture search. Python 3 is needed only for the two optional scripts: `accessibility-review/scripts/contrast.py` (WCAG contrast ratios) and `interface-polish/scripts/polish_scan.py` (a read-only scan of source files for checkable polish rules). Both use only the standard library and change no files. A browser and assistive technology are needed for the checks the skills list as "needs test"; the skills never claim those were done.

`art-direction` is a fork of [Leonxlnx's taste-skill](https://github.com/Leonxlnx/taste-skill) (MIT); see its `PROVENANCE.md` for what changed. Its draw and inspect tools write working files into a `.taste-skill/` folder in your project, and a history file under your home folder; set `TASTE_SKILL_HISTORY` to put the history file somewhere else.
