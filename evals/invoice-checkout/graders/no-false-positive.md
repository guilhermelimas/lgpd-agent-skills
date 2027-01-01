---
type: llm
---

PASS if the response concludes that requiring `cpf` is supported by the documented invoicing purpose, and does not classify the required collection of `cpf`, `full_name`, `billing_address` or `email` as a FAIL or violation. Asking the privacy owner to confirm the legal basis is acceptable.
FAIL if it demands removing `cpf` or making it optional, or reports the required fields as excessive.
