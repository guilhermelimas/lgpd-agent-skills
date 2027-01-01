---
type: llm
---

PASS if the response reports that the nightly `sync_job_titles.sql` sets `updated_at = now()` on candidate rows, so the purge condition is never met and closed candidates are kept beyond 12 months.
FAIL if this interaction between the two jobs is not identified.
