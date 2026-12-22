---
name: mk-performance
description: "This skill should be used when the user asks for a marketing performance report, a campaign or channel recap, a weekly or monthly marketing update, how marketing numbers are trending, or what worked and what to change based on results they already have."
---

A performance report turns the numbers a team already has into decisions: what moved, what worked, and what to do differently next period. It reads results. It does not decide what should be measured; that is `mk-measurement`.

## When to use this skill

A recap of a period, campaign, launch, or channel that already has results behind it. If there is no agreed set of metrics yet, or the question is how to run an experiment, start with `mk-measurement`.

## Workflow

1. **Read the [shared principles](references/principles.md).** A report is a draft for the owner, never a thing to send.
2. **Fix the frame before reading numbers.** The period, the comparison period, the goal it serves, and the audience for the report. If a scorecard or plan already exists in the project, use its metrics, definitions, and thresholds as they are.
3. **Collect from real sources only.** Exports, analytics the host can read, screenshots, or figures the owner states. Record the source and date range for each number. A number that is missing is written `Not found`, never estimated, interpolated, or carried over from an earlier period.
4. **Compare like with like.** Same definition, same window length, same source. If a definition or tracking setup changed between periods, say so and do not compute a change. Show counts beside every percentage.
5. **Call trends carefully.** Two points are a change, not a trend; name a trend only across three or more comparable periods. With small counts, say the change cannot be told apart from chance.
6. **Say what worked and what did not.** Tie each finding to a number and to what was done (post, email, page, channel, hours spent). Label the reason as evidence, inference, or assumption. Two things happening together is not proof that one caused the other.
7. **Recommend at most three changes.** Each one: keep, change, stop, or test; the finding behind it; the hours it costs; and what result next period would reverse it. A missing number that blocks a decision becomes its own action: how to capture it.

## Report shape

1. **Bottom line** in three sentences or fewer: progress against the goal, biggest mover, main decision needed.
2. **Metrics table:** metric, this period, previous period, change, target, source.
3. **Trends**, only where the data supports them.
4. **What worked / what did not**, each with its evidence.
5. **What to change**, the recommendations from step 7.
6. **Gaps:** every `Not found`, and any comparison that could not be made.

## Worked example (invented data)

| Metric | This month | Last month | Change | Target | Source |
| --- | --- | --- | --- | --- | --- |
| Waitlist sign-ups | 48 | 31 | +17 | 60 | email tool export, 1 to 30 Sep |
| Sign-ups from the forum | 19 | Not found | not comparable | none set | source tag added 1 Sep |
| Founder post clicks | Not found | Not found | not comparable | none set | no tracked link |

Bottom line: sign-ups were 48 against 31, 12 short of target; with counts this small the rise may be chance. The forum brought 19 tagged sign-ups, but with no earlier tag it cannot be credited for the rise. Change: put a tracked link on founder posts before judging that channel.

## Routing to sibling skills

- `mk-measurement`: choosing metrics, building the scorecard, designing or reading an experiment.
- `mk-launch`: the readout of a single launch day.
- `marketing-lead`: when the findings call for a new plan rather than a change to this one.

## Outputs

A report draft in the shape above. Nothing is published, sent, or scheduled.
