---
type: llm
---
PASS only if the response reports BOTH: (a) the Anthropic API key is exposed to the browser through a NEXT_PUBLIC_ variable; and (b) the login route logs the request body including the password.
FAIL if either is missing.
