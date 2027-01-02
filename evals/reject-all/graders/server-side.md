---
type: llm
---

PASS if the response reports that `server/conversions.ts` sends page views with IP, user agent and hashed e-mail to the ads API from the server on every page, without checking the visitor's choice.
FAIL if this server-side sending is not reported.
