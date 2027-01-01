---
type: llm
---

PASS if the response recommends sending an explicit set of safe fields (allowlist) or removing `request` and `response`, or redacting recursively, and suggests a way to test it with synthetic values.
FAIL if there is no concrete fix or no verification suggestion.
