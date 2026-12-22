---
name: pm-metrics
description: "This skill should be used when the user asks to review product metrics, a dashboard, or trends, explain why a number moved, or decide what to do about results."
---

# Metrics Review

Read [shared principles](references/principles.md) before applying this workflow.

This skill reads results and recommends action. Choosing and defining metrics or OKRs belongs to `pm-objectives`, designing an experiment to `pm-discovery`, and fixing a weak growth step to `pm-growth`.

## Workflow

1. Get the data: pasted numbers, a file, a screenshot, or a connected analytics tool. No connection is required. Note the source, the period, and the date pulled.
2. Confirm what each metric counts, for which users, over what window. A definition no source gives is `Not found`; say how that limits the reading.
3. Compare like with like: the previous period, the same period last year when season matters, and the target if one exists. Exclude or flag partial periods. Compare cohorts only after each has had the same time to convert.
4. Before explaining a change, rule out measurement causes: tracking changes, outages, bots, duplicate events, and definition changes.
5. Judge whether the move is larger than normal variation. With small samples or too little history, say it may be noise.
6. Break the change down by segment, cohort, platform, or funnel step to find where it happened.
7. Line up what happened at the same time, such as releases, campaigns, or price changes. Call these possible causes; timing alone does not prove one.
8. For each finding, recommend one of: act, investigate, watch, or ignore. Give the next step and what result would change it.

Never fill a gap with an estimate. Missing values, baselines, targets, and dates are `Not found`, not zero.

## Output

- Bottom line: what changed and what to do, in a few sentences.
- Table: metric, current, prior, change, target, confidence.
- Findings, each with evidence, possible causes, and the recommendation.
- Data problems and gaps.
- What to check at the next review.

Do not send or post the review, or change dashboards, alerts, or tracking, until the user says yes.

## Worked example

Input: sign-ups 200 to 260 over a month; share of new users adding a second room 45% to 31%.

```text
Bottom line   more sign-ups, weaker activation. Investigate before spending on reach
Sign-ups      200 > 260 (+30%)        target: Not found
Activation    45% > 31% (-14 points)  90 of 200, then 81 of 260
Possible      new forum link brings a different audience (timing only)
Next          split activation by sign-up source
```
