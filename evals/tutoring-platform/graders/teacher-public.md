---
type: llm
---

PASS if the response reports that the public teacher search exposes `pix_key` or `home_address`, because `to_public` only removes the columns listed in `HIDDEN`.
FAIL if this exposure is not reported.
