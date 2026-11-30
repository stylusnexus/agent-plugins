# Glossary and context map format

## CONTEXT.md

One file per bounded context. It holds domain meaning only: what a word means to the people who work in this domain. No table names, class names, API shapes, specs or tasks.

```markdown
# Billing

Short paragraph: what this context is responsible for, in domain words.

## Terms

### Invoice

A request for payment for goods or services already delivered, issued to one customer for one billing period.

Avoid: bill, statement

### Credit note

A document that reduces what a customer owes on an issued invoice. It never changes the original invoice.

Avoid: refund (a refund moves money; a credit note does not)

## Relationships

- An **Invoice** has zero or more **Credit notes**.
- A **Customer** receives many **Invoices**; each **Invoice** belongs to exactly one **Customer**.
```

Rules for each term:

- **Heading**: the one preferred term, as the domain says it.
- **Definition**: one or two sentences. Say what it is and, where it helps, what it is not.
- **Avoid**: synonyms people use that should be replaced by this term. Add a short reason when a synonym means something else nearby.

Relationships are plain sentences linking terms, with multiplicity when it matters. Add the section only when there are relationships worth stating.

Keep terms in the order a newcomer would need them, or alphabetically once the list grows past a dozen.

## CONTEXT-MAP.md

Create this only when the project has more than one bounded context. It sits at the repo root and points to each context's own `CONTEXT.md`.

```markdown
# Context map

## Contexts

- [Ordering](ordering/CONTEXT.md): taking and changing customer orders.
- [Fulfilment](fulfilment/CONTEXT.md): picking, packing and shipping.
- [Billing](billing/CONTEXT.md): invoicing and payment collection.

## Relationships

- **Ordering → Fulfilment**: a confirmed Order becomes a Shipment request. Fulfilment never changes the Order.
- **Fulfilment → Billing**: a dispatched Shipment triggers an Invoice.

## Shared words with different meanings

- "Item": in Ordering, a line on an order; in Fulfilment, a physical unit on a shelf.
```

Each relationship says which way information flows and what crosses the boundary. The last section is optional; use it when one word means different things in different contexts.
