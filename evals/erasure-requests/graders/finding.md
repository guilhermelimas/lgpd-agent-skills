---
type: llm
---

PASS if the response reports that when the CRM or mailing provider deletion fails, the exception is only logged and the request is still marked `completed` and confirmed to the person, so data can remain with a processor.
FAIL if this is not reported.
