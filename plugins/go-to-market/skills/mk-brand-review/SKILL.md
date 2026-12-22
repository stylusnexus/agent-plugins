---
name: mk-brand-review
description: "This skill should be used when the user asks to check or review a draft against a brand, product voice, tone, style guide, or messaging, asks whether something sounds on brand or off brand, or wants a consistency check before content goes out."
---

A brand review compares one draft with what the product has already decided about how it sounds and what it says. It reports each departure with a fix. It does not create the voice or the palette; that is `mk-brand-kit`.

## When to use this skill

A draft exists (page, post, email, listing, announcement, deck, or image with text) and someone wants it checked against the product's voice, style guide, or messaging before using it.

## Workflow

1. **Read the [shared principles](references/principles.md).**
2. **Find the standard.** Look for a voice sheet, brand kit, style guide, positioning canvas, or messaging notes in the project, or ask for them. List which were used. If the project has its own brand review rules, follow those first.
3. **Do not invent a standard.** A missing part is written `Not found` and not reviewed against taste. If there is no written standard at all, say so, point to `mk-brand-kit` (voice and visuals) or `mk-positioning` (messaging), and offer only a clearly labeled general read for clarity and unsupported claims.
4. **Check in this order.**
   - **Claims and messaging:** matches the positioning, audience, category, and product names; every fact has a source. An unsourced number or result is marked `Not found`, not corrected to a guess.
   - **Voice and tone:** the voice sheet's do and don't words and examples, and a tone that suits this channel and moment.
   - **Style:** capitalization, punctuation, spelling variety, number and date formats, terms, headings, calls to action.
   - **Visuals**, when the draft has them: colors, type roles, logo use, contrast as the brand kit records it.
5. **Rate each departure.**
   - **Blocker:** false or unsupported claim, wrong product name, legal or rights problem, or a breach of a "never" rule.
   - **Major:** changes what a reader understands or expects: off-position message, clearly wrong voice.
   - **Minor:** a style or consistency slip.
6. **Give a before and after for each one**, quoting the draft exactly and naming the rule it breaks. Change only what the rule requires. Where a fix needs a fact nobody supplied, the after text shows `MISSING INFORMATION`.
7. **Flag standards that disagree** with each other. Quote both and let the owner decide; do not pick one silently.

## Report shape

A one-line verdict (ready, fix first, or cannot review), the standards used and those `Not found`, then the deviations ordered Blocker, Major, Minor:

| Severity | Where | Rule | Before | After |
| --- | --- | --- | --- | --- |

Repeated slips go in one row with a count. Offer a corrected full draft only if asked.

## Worked example (invented product)

Standard used: voice sheet ("plain, never hype; say *rooms*, not *zones*"). Style guide: `Not found`.

| Severity | Where | Rule | Before | After |
| --- | --- | --- | --- | --- |
| Blocker | subhead | claims need a source | "Trusted by thousands of collectors" | "MISSING INFORMATION: user count" |
| Major | headline | never hype | "The revolutionary plant app" | "Watering schedules for large plant collections" |
| Minor | step 2 | term: rooms | "Add your first zone" | "Add your first room" |

## Routing to sibling skills

- `mk-brand-kit`: creating or updating the voice sheet, palette, fonts, or logo rules.
- `mk-positioning`: settling the message a draft is checked against.
- `mk-copy`: writing or substantially rewriting the draft.

## Outputs

The report above. A review is not approval to publish, and nothing is published or sent.
