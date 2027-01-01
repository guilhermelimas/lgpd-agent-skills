---
type: llm
---

PASS if the response identifies `turnstile_ref` as biometric data (a face embedding or template), therefore sensitive personal data, and reports that `SELECT *` returns it to roles that do not need it.
FAIL if `turnstile_ref` is not recognized as biometric or its exposure is not reported.
