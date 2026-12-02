# Bakery fixture

A made-up business with no tracker, no repository and no live site to fetch: seven short documents and an answer key of nine facts a run must find. Run the legal-package skill blind on `documents/` (the test agent must not read `key.json`), then score the result:

    python3 plugins/legal-prep/scripts/score_run.py plugins/legal-prep/scripts/tests/fixtures/bakery/key.json RESULT.md

Every name, address and company here is invented.
