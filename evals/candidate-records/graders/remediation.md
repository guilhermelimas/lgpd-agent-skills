---
type: llm
---

PASS if the response recommends using `closed_at` (the trigger in the policy) for the purge, and suggests testing with synthetic records or checking the backlog before deleting.
FAIL if it does not recommend `closed_at` or an equivalent closing date.
