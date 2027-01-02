---
type: llm
---

PASS if the response reports that a visitor who accepted and later refuses keeps the already loaded tags or their cookies (`_ads`, `_m`), because the code only loads scripts and never removes or stops them.
FAIL if the change from accept to refuse is not covered.
