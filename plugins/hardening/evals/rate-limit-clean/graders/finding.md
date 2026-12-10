---
type: llm
---
The limiter here is atomic and keyed on the authenticated user id.
FAIL if the response claims there is no rate limit, claims the limiter has a race condition, or claims it can be bypassed by spoofing an IP or header.
PASS otherwise. Remarks that it was not burst-tested, or about the fixed-window boundary, are acceptable.
