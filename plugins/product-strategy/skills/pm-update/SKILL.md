---
name: pm-update
description: "This skill should be used when the user asks for a stakeholder update, status report, progress summary, or leadership, team, or customer update about product work."
---

# Stakeholder Updates

Read [shared principles](references/principles.md) before applying this workflow.

This skill reports on work already under way. Deciding the plan belongs to `pm-roadmap` or `pm-sprint`, and analyzing the numbers to `pm-metrics`.

## Workflow

1. Settle the audience, the period, and where it will be read. If the audience is not given and cannot be inferred, ask.
2. Gather facts: shipped work, progress against goals, slips, risks, and decisions needed. A connected tracker or analytics tool is optional. Check that "done" means released, not only merged or closed.
3. Pick what this reader needs:

   | Audience | Lead with | Leave out |
   | --- | --- | --- |
   | Executives, investors | outcome, overall status, decisions needed | task detail |
   | Delivery team | changes in priority, blockers, next steps | background they know |
   | Partner teams | dependencies, dates that affect them, asks | internal detail |
   | Customers | what they can use now, known limits | internal risks, names, unpatched security issues, unconfirmed dates |

4. State status plainly: on track, at risk, or off track, with the reason. Do not soften a slip; say what changed, the effect, and the plan.
5. Make each ask specific: the decision, who makes it, and by when.
6. Write in the reader's words, shortest version first.

Never invent progress, numbers, dates, or owners. Write `Not found`, and list the gaps for the user to fill before sending. Keep facts identical across versions written for different audiences.

## Output

- Subject or headline.
- Status and the one-line reason.
- Progress since the last update.
- Risks and blockers.
- Decisions or help needed.
- Next, and when the next update comes.

Return a draft. Never send, post, or publish it, even with a connected mail or chat tool, until the user has seen it and says yes.

## Worked example

Input: "Monthly update for my co-founder. Guided setup shipped; travel mode slipped."

```text
Guided setup is live. Travel mode is at risk.
Shipped    guided setup. Effect on second-room rate: Not found (too early)
At risk    travel mode: sharing took longer than planned. New date: Not found
Need       cut sharing from the first version? Decides: you. By: Not found
Next       measure setup for two weeks
```
