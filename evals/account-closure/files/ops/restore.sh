#!/usr/bin/env bash
# Usage: ops/restore.sh <backup-file>
set -euo pipefail

BACKUP="$1"

pg_restore --clean --dbname "$DATABASE_URL" "$BACKUP"

# The ledger lives in its own database, so it survives the restore.
psql "$LEDGER_URL" -At -c \
  "SELECT account_id FROM closure_ledger WHERE closed_at > now() - interval '7 days'" |
while read -r account_id; do
  python -m app.workers.erase --account "$account_id"
done

echo "restore finished, opening traffic"
