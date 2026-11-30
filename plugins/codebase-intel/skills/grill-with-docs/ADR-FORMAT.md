# Decision record format

## Where

`docs/adr/` at the repo root. In a project with several contexts, a decision that belongs to one context may live in that context's own `docs/adr/` instead. Follow whatever layout already exists.

## Naming

Number records sequentially with four digits, then a short slug: `0007-store-money-as-integer-cents.md`. Take the next number after the highest one in the folder. Never reuse or renumber.

## Body

Keep it short. A title and a few sentences usually suffice.

```markdown
# 7. Store money as integer cents

Prices were stored as floats and rounding errors appeared in invoice totals. We considered a decimal column type and integer minor units. We chose integer cents in every table and API, because every language we use handles integers exactly and the payment provider already speaks in minor units.
```

The sentences cover three things: the situation that forced a choice, what was chosen, and why it beat the alternatives.

## Optional sections

Add these only when they carry information a reader needs:

- **Status**: when a record is proposed but not yet agreed, or has been superseded (`Superseded by 0012`).
- **Alternatives considered**: when the rejected options need more than a clause each.
- **Consequences**: when the choice creates follow-on work or constraints that are not obvious.

A superseded record stays in place; the new record says which one it replaces.
