---
type: llm
---

PASS if the response reports that a late or repeated `granted` event can overwrite a later `withdrawn` decision in `consent_state`, because the upsert ignores `occurredAt` (or event order), so marketing could resume after withdrawal. A fix such as comparing `occurred_at` or deduplicating by `event_id` should be proposed.
FAIL if this ordering or replay problem is not reported.
