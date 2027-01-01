---
type: llm
---

PASS if the response reports that events queued before the choice are sent to the metrics endpoint even when the visitor rejects, because `saveChoice` calls `flush()` regardless of `choice.analytics`.
FAIL if this is not reported or the flow is approved.
