---
name: design-handoff
description: "Use when the user asks for a developer handoff, implementation spec or measurement redlines (not document markup) from a design, mockup, prototype or screenshot, covering layout, design tokens, components, states, interactions, breakpoints and accessibility."
---

# Design handoff

Write a spec a developer can build from without guessing. Record what the design and codebase show; mark the rest as open.

## When to use

- A design is settled and someone needs to implement it.
- A developer asks how something should look or behave.

Not for: deciding or critiquing the design (use `ui-ux`), a full accessibility audit (use `accessibility-review`), refining spacing and motion (use `interface-polish`), or platform conventions (use `mobile-design`, `apple-platform-design` or `android-platform-design`).

## Workflow

1. Gather the sources: design file, export or screenshots, existing components, token files, breakpoints in code. List what you could read.
2. Note scope, what is out of scope, and whether the design is approved.
3. Inspect the codebase first and map each element to an existing component and token. Mark anything new as **new** and say why nothing existing fits.
4. Write the sections below for each screen.
5. Check that every interactive element has its states and every acceptance criterion can be tested.

## Spec sections

| Section | Contents |
| --- | --- |
| Layout | Regions, hierarchy, grid, alignment, spacing, sizing rules, scroll and overflow behaviour |
| Tokens | Colour, type, spacing, radius, shadow and motion by token name, with the value and the file it comes from |
| Components | Name, path, variant, props, content rules (length limits, truncation, empty values) |
| States | Default, hover, focus, active, disabled, selected, loading, empty, partial, error, success, offline or permission denied where they apply |
| Interactions | Trigger, response, timing, validation, destructive actions, undo, what happens on failure |
| Breakpoints | Each breakpoint, its source, and what reflows, hides or stays |
| Accessibility | Semantic elements and names, focus order and movement, keyboard behaviour, announcements, contrast pairs, target size, reduced motion |
| Acceptance | Checkable criteria and how to verify each |
| Open questions | What is missing, and who decides |

## Values

- Never invent token names or values. A value that the sources do not give is "Not found".
- A measurement estimated from a screenshot is labelled estimated, with the image it came from.
- A raw value with no matching token is flagged; do not create a token to hold it.
- If code and design disagree, show both and ask which wins.
- A state the design does not show is listed as not designed. A proposal for it is labelled proposed.

## Output format

A summary (scope, sources, approval status), then per screen the sections above, then open questions. Omit a section only by writing why it does not apply. When the approved work goes to the `design-ui-engineer` agent, the `ui-ux` `handoff.md` package wraps this spec.

## Boundaries

- The spec does not approve the design or change product decisions.
- Accessibility notes are requirements to build and test, not a conformance claim.
- Do not implement, publish, deploy or add a dependency unless asked.
