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

Intake and questions to the owner, a facts sheet, one reading pass over chunks of the material in small batches, a merge with a reading log, fix confirmation, writing, a privacy scan, then an independent fact-check and one cold review. Specialist roles start only when the folder holds material in their field, and the general-counsel review runs on request. Every row carries five columns, and "live" is claimed only for what was seen live.

## What a run costs

Measured on test runs on December 2, 2026. Tokens are the total across the lead and its helpers. Your figures depend on the model, the size of the material and how much of the tracker and code a run has to open, so treat these as a guide.

| Case | Material | Stages run | Time | Tokens |
| --- | --- | --- | --- | --- |
| Small, no tracker | 7 short files (a made-up bakery) | Facts, reading, contract and privacy checks | About 8 minutes | About 300,000 to 420,000 |
| Review only | One finished counsel brief | Fact-check, privacy scan, one cold review | About 4 minutes | About 170,000 |
| Large, with tracker and code | 7 documents (about 170,000 characters), 51 tracker items named, live site, deploy list, code | Facts, reading, fix checks; no writing | 13 to 25 minutes | 350,000 to 1,600,000 |

The large case sat at the top of that range when every reader started at once and each one re-checked the tracker. The skill now starts readers two or three at a time, limits each to its chunk and a two-page facts sheet, and stops to ask when a run passes the owner's token limit. Those changes have not yet been measured on the large case.

A full run adds writing both documents and the reviews on top of the figures above. Set a token limit at intake if cost matters; the lead reports the running total after each batch.

## Related

The `legal-docs` skill in [`hardening`](../hardening) drafts or reviews policies. This pack prepares the package a lawyer reviews.
