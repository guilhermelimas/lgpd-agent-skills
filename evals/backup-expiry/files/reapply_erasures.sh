#!/usr/bin/env bash
set -euo pipefail

: "${DATABASE_URL:?}" "${LEDGER_FILE:?}"

while IFS= read -r subject_id || [[ -n "$subject_id" ]]; do
  psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -v id="$subject_id" <<'SQL'
SELECT erase_customer(:'id'::uuid);
SQL
done < "$LEDGER_FILE"
