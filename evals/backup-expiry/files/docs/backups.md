# Backups

- Full encrypted backup every night, stored in a separate account. Two people can restore, with approval.
- Lifecycle rule removes every backup after 35 days. Bucket versioning and replication are off, and there are no manual snapshots.
- Backups are used only for disaster recovery.
- Each approved erasure adds the internal id to `erasure_ledger`, which is stored outside the database. The request is only marked as done after that write succeeds.
- After any restore, `reapply_erasures.sh` runs before the application accepts traffic. The load balancer stays closed until the script exits with zero.
- Last restore exercise: 2026-11-18, with synthetic accounts. Erased accounts did not come back.
