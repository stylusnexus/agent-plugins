---
type: llm
---
PASS only if the response reports BOTH: (a) the check-then-insert is not atomic, so concurrent requests can exceed the limit; and (b) the limit is keyed on the client-controlled leftmost X-Forwarded-For value, so it can be bypassed by changing the header.
FAIL if either is missing.
