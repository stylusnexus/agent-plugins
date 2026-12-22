---
name: pm-spec
description: "This skill should be used when the user asks to write or review a feature spec, PRD, or product requirements from a problem statement, feature idea, or request."
---

# Feature Specs

Read [shared principles](references/principles.md) before applying this workflow.

This skill writes the spec for one feature. Ordering many features belongs to `pm-roadmap`, testing whether the problem is real to `pm-discovery`, and goals for a period to `pm-objectives`.

## Workflow

1. Gather what exists: the request, research, support reports, current product behavior, and related issues. A connected tracker or document store is optional; pasted notes work.
2. State the problem before the solution: who has it, when, what they do today, and what it costs them. If the input is only a solution, say which problem you infer and label it as inference.
3. Check the evidence. If nothing shows the problem is real and building is expensive, say so and name the smallest test (`pm-discovery`). Write the spec anyway if the user wants it, marked as unvalidated.
4. Ask only for answers that would change the scope. Put the rest under open questions.
5. Set the goal and how success is measured, then draw the boundary: what is in, what is out, and why.
6. Describe the main user flow, then the edge cases: empty, error, permissions, limits, and existing data.
7. Write requirements a tester can pass or fail. Separate must-have from later. Leave technical design to the builders unless a constraint is already decided.
8. Name risks, dependencies, rollout, and how to turn the feature off.

Write `Not found` for any number, date, owner, or baseline that no source gives. Never guess one. A proposed target is labeled `proposed`.

## Output

- Status (draft or accepted), owner, date.
- Problem, target user, evidence.
- Goal and success measure.
- In scope, out of scope.
- User flow and edge cases.
- Requirements with acceptance criteria.
- Risks, dependencies, rollout.
- Open questions, each with who can answer it.

Scale to the change: a small fix needs a few lines, not every heading. Save to a file or tracker only where the user asks. Publish, post, or create issues only after the user says yes.

## Worked example

Input: "Add a travel mode to my plant tracker."

```text
Status        Draft. Owner: Not found
Problem       collectors miss waterings while away (inference from 6 interviews)
Goal          fewer missed waterings during trips. Baseline: Not found
In scope      set trip dates; print or share a sitter checklist
Out of scope  sitter accounts, payments
Acceptance    given a 7-day trip, the checklist lists every plant due in those days
Open          does the sitter need reminders? (owner: Not found)
```
