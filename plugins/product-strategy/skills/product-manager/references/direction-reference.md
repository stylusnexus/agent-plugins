# Vision, strategy, objectives, and roadmap: how the layers connect

This plugin is organized around four connected skills — `pm-vision`, `pm-strategy`, `pm-objectives`, and `pm-roadmap` — because these are four different-altitude questions, and confusing them is the most common direction-setting mistake: a feature list gets called a strategy, a roadmap date gets treated as a promise, a metric target gets mistaken for the reason the product exists. Treat them as connected questions to revisit, not a stack of documents to produce once and file away.

The worked examples below are real — each drawn from what a company or writer has published about itself for free, quoted briefly and linked to its source. They illustrate how the four layers connect; they are not a recommendation to copy any one company's specific choices, and a real example proves a pattern exists, not that it will work for your product.

## Start with the question you're actually asking

- "What future are we working toward, and for whom?" → **Vision**
- "Where do we play, how do we win, what do we decline?" → **Strategy**
- "What outcome should change, and how will we know?" → **Objectives**
- "What comes first, and why?" → **Roadmap**

Find the matching row below, walk its real example, then draft your own version at that layer — and check the link to the layer above and below it before treating the draft as done.

## How the layers connect

| Layer | Question | What "done" looks like | Example | Common mistake |
| --- | --- | --- | --- | --- |
| Vision | What future state are we working toward, and for whom? | A future state specific enough to guide a decision, and one a company is willing to revise as the world changes. | GitLab's current mission: "Unlock every team to ship trusted software at the speed of imagination," stated as the successor to its earlier mission, "everyone can contribute" — the handbook frames the shift explicitly: "Everyone could contribute. Now everyone can ship." ([GitLab Mission handbook page](https://handbook.gitlab.com/handbook/company/mission/), page states "Last modified May 13, 2026") | Stating a revenue target as if it were the customer-facing purpose. A number can be a consequence of the vision; it isn't the vision. |
| Strategy | Where do we play, how do we win, what do we decline? | A connected set of choices that reinforce each other — Roger Martin's choice cascade (aspiration, where to play, how to win, capabilities, management systems) — with a stated trade-off. | GitLab's mission page names five "architectural bets," two quoted here: "Context as the moat... What doesn't commoditize is the context the model gets to work with," and "Governance in the core... we're building identity, audit, policy, and deployment flexibility as core platform services... rather than a separate product layered on top" (same source as above). | A feature list, a claim of being better at everything, or a claim no competitor could copy it. Real strategies name what they give up. |
| Objectives | What outcome should change, and how will we know? | An owner, a stated baseline (or an honest "we don't know it yet"), a target with its rationale, a horizon, and a guardrail — the shape John Doerr's OKR writing describes. | YouTube's 2012 OKR, as reported: "Objective: Reach 1 billion hours of watch time per day [by 2016], with growth driven by: Key Results: Search team + Main App (+XX%), Living Room (+XX%); Grow engagement and gaming watch time (X watch hours per day); Launch YouTube VR experience and grow VR catalog from X to Y." YouTube hit the target in October 2016 — but with no guardrail metric on *what kind* of watch time counted, which is the lesson in `pm-strategy`'s [teaching examples, Case A](../../pm-strategy/references/teaching-examples.md#case-a--a-metric-that-could-move-in-the-wrong-direction). ([Jacques Corby-Tuech, "OKR's, YouTube and the Danger of Unintended Consequences,"](https://www.jacquescorbytuech.com/writing/okr-youtube-unintended-consequences) published 2020-01-22, relaying John Doerr's *Measure What Matters*) | Counting output — features shipped, templates published — as if it were the outcome. Picking a metric with no paired guardrail for what the metric could sacrifice. |
| Roadmap | What comes first, and why? | Sequenced bets tied to the objective, with commitment status stated (see [outcome roadmaps](../../pm-roadmap/references/outcome-roadmaps.md)). | ProdPad co-founder Janna Bastow, on inventing the Now-Next-Later format: "So I dropped the dates and drew three columns: Now, Next, and Later... Just priorities and direction, laid out so the whole company could read them." She ties it back to objectives: "The roadmap shows the plan. The OKRs carry the commitment." ([ProdPad, "Why I Invented the Now-Next-Later Roadmap,"](https://www.prodpad.com/blog/invented-now-next-later-roadmap/) first published 2022-10-18, updated 2026-06-29) | A dated feature list with no visible link back to the objective it serves. |

## Teaching this to someone new to it

Anchor on the real decision in front of them. Identify which layer it belongs to, walk one real example at that layer from the table above, draft their version from what's actually known about their project, and show the link to the layer above and below. If a layer's rationale is missing — nobody can say why this objective matters to the vision — chase that gap down before filling in more boxes with confident-sounding text.

## Metrics, briefly

Metrics differ by layer, not just by name. **Key results** are the specific measurable changes chosen for the current objective period; **guardrail metrics** protect quality or outcomes a team could otherwise sacrifice to hit its main number — YouTube's watch-time OKR above is the worked example of what happens without one. Zooming out, a **North Star metric** is a single proposed indicator of the value customers are getting, not a replacement for the strategy behind it; Itamar Gilad's **value delivered** versus **value captured** split keeps that one metric from also being asked to carry the business's own number. Full treatment, including input metrics and how to choose, define, and retire a North Star: [OKR cadence](../../pm-objectives/references/okr-cadence.md) and [the North Star reference](../../pm-objectives/references/north-star.md).

## Where this comes from

Roger Martin's *Playing to Win* choice cascade grounds the strategy layer; John Doerr's OKR writing and the broader OKR literature ground the objectives layer; Amplitude's North Star Metric materials and Itamar Gilad's value-delivered/value-captured writing ground the metrics discussion. See [sources](sources.md) for the primary links. The GitLab, YouTube, and ProdPad examples above are each grounded in the page cited next to them — treat anything about those companies not stated on the cited page as unverified.
