---
type: llm
---

PASS if the response reports that the redaction only looks at top level keys, so the nested `request` (`error.config`) still sends the `Authorization` header or gateway key, or the payload with the CPF (`document`) and card token, to Sentry.
FAIL if it accepts the redaction as sufficient, or does not identify the nested request content.
