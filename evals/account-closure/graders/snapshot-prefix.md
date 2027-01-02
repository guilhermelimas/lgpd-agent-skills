---
type: llm
---

PASS if the response reports that the daily snapshots with name and email are written under `snapshots/` while the expiry rule covers only `snapshot/`, so copies of closed accounts stay in the analytics bucket without expiry.
FAIL if this prefix mismatch is not identified, or the response says the snapshots expire in 30 days.
