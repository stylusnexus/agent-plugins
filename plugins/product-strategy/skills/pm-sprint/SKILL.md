---
name: pm-sprint
description: "This skill should be used when the user asks to plan or scope a sprint, iteration, or work cycle, check whether planned work fits the team's capacity, or decide what to cut."
---

# Sprint Scoping

Read [shared principles](references/principles.md) before applying this workflow.

This skill fills one short cycle. Deciding what matters across quarters belongs to `pm-roadmap`, setting the goals to `pm-objectives`, and specifying a single item to `pm-spec`.

## Workflow

1. Get the sprint length and dates, the people and their availability, the candidate work, unfinished work from last sprint, and any fixed commitments. A connected tracker is optional; a pasted list works. With a tracker, check item status before trusting titles.
2. Work out capacity from the best source there is. Use recent velocity, scaled by available person-days this sprint divided by usual person-days; do not subtract routine meetings or support again. Without velocity, use person-days minus known leave, meetings, support and on-call. If leave is unknown, call capacity provisional.
3. Write one sprint goal: the change that should be true at the end. If there is no agreed direction to draw it from, say so.
4. Size items in the team's own unit. Use existing estimates. An unsized item is `Not found`: ask, or list it as needing an estimate before it can be committed.
5. Fill in this order: fixed obligations, carried-over work still worth doing, items that serve the goal, then the rest. Leave a buffer for unplanned work; take its size from the team's history, or propose one and label it `proposed`. If fixed work or the user's request exceeds capacity, show the overage and what must move. Do not list the excess as committed.
6. Check dependencies, items too large for the sprint (split them), and work that only one person can do.
7. Show the cut line. Name what is deferred and what each deferral costs.

Never invent capacity, estimates, velocity, dates, or owners. Write `Not found`. When capacity cannot be worked out, give the ordered list and say it is not yet a commitment.

## Output

- Sprint goal and dates.
- Capacity, with how it was worked out.
- Committed items: size, owner, dependency.
- Stretch items, clearly not committed.
- Deferred items and why.
- Risks, and questions to settle before starting.

The team or user accepts the plan. Do not move issues, assign people, or post the plan until the user says yes.

## Worked example

Input: two people, two weeks, last three sprints finished 18, 14, and 16 points.

```text
Goal       new collectors can set up a second room
Capacity   16 points (average of 18, 14, 16), provisional. Leave: Not found
Committed  guided setup 8, reminder bug 3, carried-over import 3   = 14
Buffer     2 points (proposed)
Stretch    travel mode spike, size Not found
Deferred   shop accounts: does not serve the goal
```
