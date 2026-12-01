# Worked examples

Three finished plans, described block by block, then the mistakes that most often spoil one. The scenarios are invented; take the shape, not the details.

## 1. UI-first: bulk reassign in a support inbox

**Request:** "Let agents reassign many tickets at once instead of one by one."

**Top:** canvas plus prototype, because the change is a short flow.

- Lane 1, `desktop`: the ticket list as it is today, then the same list with checkboxes on and a selection bar showing "14 selected" with Reassign, Close and Clear on the right. One note on the selection bar: "Appears when one or more rows are checked."
- Lane 2, `popover`: the Reassign picker alone (search field, team-grouped agent list, "Notify assignee" checkbox, Reassign 14 button) and its error state ("3 tickets are locked by an SLA rule and were skipped").
- Prototype: list, then select, then picker, then a toast "11 tickets reassigned to Priya N.". It uses the same screen IDs as the canvas.

**Document:** objective and done ("an agent can reassign up to 200 tickets in one action; locked tickets are reported, not silently skipped"); non-goals (bulk tagging, undo); approach with one settled decision in a `callout` (reassign runs server-side in one request, because per-ticket client calls hit the rate limit); steps citing `app/tickets/TicketList.tsx`, `actions/reassign-ticket.ts` (reused, wrapped in a new `reassign-tickets` action) and the `ticket_events` table; an `annotated-code` stub of the new action; verification including "select 30 tickets in the seeded workspace, reassign, confirm 30 `ticket_events` rows and one toast."

**Open Questions:** one `single` question: "Cap selections at 200?" with `recommended: true` on "Yes, show a notice above 200".

## 2. Broad product architecture, opened with a concrete app state

**Request:** "Plan how we support multiple workspaces per account."

**Top:** a canvas with one frame only: the account menu open, showing two workspaces ("Northwind Retail", "Northwind Labs") and "Create workspace". It shows the reader the end state in one glance; everything else is in the document.

**Document:** the idea stays at its own level ("an account owns many workspaces; billing stays per account"), and the menu is labeled as one example of it. Sections for each recommendation, each with its own inline `diagram` or `data-model` and file evidence: ownership model (`accounts` to `workspaces` to `memberships`), the URL and public ID scheme (settled: workspace slug in the path, because links get shared), and the migration from today's one-to-one tables. A minimal first cut (create, switch, invite) and explicit deferrals (moving data between workspaces, per-workspace billing).

**Open Questions:** two questions, each with a recommended default.

## 3. Backend plan with no canvas: queue-backed webhook delivery

**Request:** "Webhook delivery drops events when the receiver is slow. Fix it."

**Top:** nothing. There is no UI to show.

**Document:** objective and done ("no event is lost when a receiver times out; retries back off up to 24 hours"); a two-lane `diagram` placed next to the approach, showing the request path today and with the queue; a `data-model` for the new `webhook_deliveries` table with status and attempt count; an `annotated-code` view of `lib/webhooks/send.ts` with notes on the three lines that move into the worker; risks (duplicate delivery, so receivers get an idempotency header); verification ("point a test endpoint that sleeps 40 seconds at the staging app, fire 50 events, confirm 50 deliveries and no `failed` rows after retries").

**Open Questions:** "Keep the synchronous path behind a flag for one release?" with the recommended answer "Yes".

## Anti-patterns

- An architecture or data-flow diagram on the top canvas.
- Explanatory text, arrows or state names drawn inside a product mockup.
- Grey bars or lorem ipsum in a screen that is not a skeleton.
- A desktop and a mobile frame for UI that only ships on one of them.
- Before and after frames at different sizes or densities, or an after frame that drops unchanged controls.
- Frames that overlap at default zoom, or connectors between screens that are not consecutive steps.
- Colors, fonts or frame sizes written into wireframe or diagram HTML.
- A menu of options with no choice made and no question in the bottom form.
- Open questions scattered through the document, or more than one `question-form`.
- Steps that name no file, symbol or data shape.
- A one-step plan, or padding such as restated requirements and generic best practice.
- A hero banner, slogan or value-proposition section.
- References to the chat or to an earlier draft ("as you asked", "now updated to").
- A UI mockup built in `custom-html`.
