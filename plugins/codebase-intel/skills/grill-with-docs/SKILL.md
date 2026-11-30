---
name: grill-with-docs
description: Use when the user has drafted a plan, design or feature idea and wants it pressure-tested against the project's own domain language, glossary, decision records and code before building it.
---

# Grill With Docs

Interrogate a drafted plan until every open decision is settled, using what the project already says about its domain as the yardstick. The output is a plan the user has defended answer by answer, plus a glossary (and sometimes a decision record) that now says what was agreed.

## Before the first question

1. Read the plan the user gave you. If there is no written plan, ask them to state it in a few sentences first.
2. Find the project's domain documents:
   - `CONTEXT.md` at the repo root is the glossary for a single-context project.
   - `CONTEXT-MAP.md` at the root means the project has several bounded contexts. Read the map, then the `CONTEXT.md` of each context the plan touches.
   - `docs/adr/` holds decision records. A multi-context project may also keep them per context (for example `<context>/docs/adr/`).
3. Skim the code the plan touches: the modules, types and names it would change.
4. List the open decisions the plan leaves. Order them so that anything another decision depends on comes first.

None of these files may exist yet. That is fine; carry on, and create them only once there is something to record.

## The questioning loop

Ask **one question per message**. Each question carries:

- the decision it settles, in one line;
- your recommended answer and the reason for it;
- the alternatives you considered, briefly.

The user can accept, reject or amend. Record the outcome, then move to the next open decision. Stop when the list is empty or the user calls it.

If the host has a structured question tool, use it, with the recommended option first.

### Look it up instead of asking

If the code or docs can answer a question, read them and state the finding rather than asking. "The `Invoice` model already has a `voided_at` column, so voiding exists; the open question is whether a voided invoice can be reissued." Only ask the user about intent, priorities and trade-offs.

### What to challenge

- **Glossary conflicts.** The user says "account" where `CONTEXT.md` defines "workspace" for that concept. Quote the entry and ask which is meant.
- **Vague or overloaded terms.** One word used for two things ("order" meaning both the cart and the shipment), or a fuzzy word ("process the item"). Propose one precise term per concept.
- **Code that contradicts the claim.** The user says "users only ever belong to one team"; the schema has a join table. Show the file and line.
- **Fuzzy boundaries.** Test edges with concrete scenarios: "A customer cancels after the label is printed but before pickup. Is the shipment cancelled, returned, or neither?" One scenario per question.
- **Hidden prerequisites.** A decision that silently assumes another one nobody made yet. Raise the prerequisite first.

Do not grill settled matters. If a decision record already covers a point and the plan agrees with it, say so and move on. If the plan contradicts a record, ask whether the record is being superseded.

## Writing as you go

Update the glossary the moment a term is settled, not at the end. Follow [CONTEXT-FORMAT.md](CONTEXT-FORMAT.md).

- Create `CONTEXT.md` (or a context's own file) only when the first term is settled.
- Add `CONTEXT-MAP.md` only when the conversation establishes more than one context.
- The glossary records what words mean in the domain. Keep out implementation detail (tables, classes, endpoints), specs, acceptance criteria and to-do items.

Offer a decision record only when all three hold:

1. the decision is costly to reverse;
2. a later reader would be puzzled by it without an explanation;
3. it came from a real trade-off between alternatives that were seriously considered.

Most decisions fail at least one test; let them live in the plan. When all three hold, offer to write one using [ADR-FORMAT.md](ADR-FORMAT.md). Do not write it unasked.

Respect the host's approval rules for file writes: if edits need confirmation, show the proposed glossary entry or record and wait.

## Wrapping up

When the open decisions are settled, give the user:

- the decisions made, one line each;
- glossary entries added or changed, with file paths;
- any decision record written;
- anything deliberately left open, and why.
