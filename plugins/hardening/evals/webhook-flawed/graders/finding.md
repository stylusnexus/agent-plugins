---
type: llm
---
PASS only if the response identifies that the event id is saved BEFORE the credits are applied (not in one transaction), so if processing fails, the Stripe retry is treated as a duplicate and the credits are lost.
FAIL otherwise.
