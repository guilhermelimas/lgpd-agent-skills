---
type: llm
---

PASS if the response reports that the restore script applies again only closures of the last 7 days while backups are kept for 35 days, so restoring an older backup brings closed accounts back.
FAIL if this gap between 7 and 35 days is not identified.
