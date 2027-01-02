# Account closure

- Personal data is removed from every system within 30 days after the account is closed.
- Invoices are kept for 5 years after issue (tax obligation, reviewed by the accounting office in 2026-03).
- Database backups are kept for 35 days, encrypted, readable only by the restore role. They are never used for anything except disaster recovery.
- After a restore, closures made since that backup are applied again before the system goes back online.
