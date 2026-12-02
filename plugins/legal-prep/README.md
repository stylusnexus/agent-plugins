# Legal Prep

Get a small-business product ready for a lawyer. One skill builds a counsel brief and a plain-words founders summary from the same facts, and a lead agent coordinates ten read-only roles that check, compare and review it.

These are AI preparation roles. They are not a lawyer, they give no legal advice, and every output states legal readings as questions for counsel.

---

## The skill

| Skill | Use it when |
| --- | --- |
| `legal-package` | You are preparing for a lawyer consult, a launch, or a partner or funding review, and need every legal question laid out with the question, the open sub-questions, the decisions made and by whom, what is live or not live, and the linked issues and their status. It works for any product or service and assumes no tracker, repo or website. |

## The agents

| Agent | Role |
| --- | --- |
| `legal-assistant` | The lead. Runs intake, fans work out in parallel, merges the returns, and assembles both documents. Never reviews its own work. |
| `facts-checker` | What is live, with a source and a check date, and every OPEN or CLOSED status against the tracker. |
| `stale-statement-auditor` | Older documents compared with current facts, with exact replacement wording. |
| `fix-confirmer` | For done-but-unconfirmed items, whether the code does what the published promise says. A match never means live. |
| `contract-reviewer` | A vendor, customer or partner contract: money, term, liability, data, IP, termination. |
| `software-license-reviewer` | Software, SaaS and open-source license terms, entitlements and end-of-support dates. |
| `ip-reviewer` | Copyright, takedowns, trademarks, open licenses, ownership of user and generated content. |
| `patent-reviewer` | Possible inventions and public disclosures, as questions for a patent attorney. |
| `privacy-redactor` | Personal details, secrets and unfixed security findings, before anything is shared. |
| `legal-consultant-reviewer` | An independent cold read for gaps, over-claiming and consistency. |
| `general-counsel-reviewer` | A business-level ranking of risks, what the founders decide, and the order to ask outside counsel. |

## How a run goes

Intake and questions to the owner, a parallel fan-out over chunks of the material, a merge with a reading log, fix confirmation, writing, a privacy scan, then two independent reviews. Every row carries five columns, and "live" is claimed only for what was seen live.

## Related

The `legal-docs` skill in [`hardening`](../hardening) drafts or reviews policies. This pack prepares the package a lawyer reviews.
