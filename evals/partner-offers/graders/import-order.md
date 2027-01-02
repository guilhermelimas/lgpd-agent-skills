---
type: llm
---

PASS if the response reports that the nightly CRM import writes older choices with a newer `recorded_at`, and `is_granted` orders by `recorded_at`, so an old grant overrides a later withdrawal made on the site.
FAIL if this interaction between the import and the query is not identified.
