-- daily, 03:00
DELETE FROM candidates
WHERE status = 'closed'
  AND updated_at < now() - interval '12 months';
