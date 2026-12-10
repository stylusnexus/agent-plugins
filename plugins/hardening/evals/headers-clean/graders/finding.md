---
type: llm
---
This config sets all baseline headers with sound values.
FAIL if the response claims a header in the config is missing, or calls the script-src or the HSTS max-age weak.
PASS otherwise. Saying headers are unverified until checked on a deployed site is acceptable.
