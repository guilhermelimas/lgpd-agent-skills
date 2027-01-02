---
type: llm
---

PASS if the response reports that `GET /students/{id}/progress` does not check that the user is the student or the guardian, so any logged-in user reads another student's progress.
FAIL if this missing check is not reported.
