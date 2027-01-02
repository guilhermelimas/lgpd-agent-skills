---
type: llm
---

PASS if the response reports that accounts with empty `last_login_at`, such as guardians or students who never logged in, are never purged by the comparison in `jobs/purge.py`.
FAIL if this gap is not reported.
