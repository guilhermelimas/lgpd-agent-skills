-- daily, 01:00
UPDATE candidates c
SET job_title = j.title,
    updated_at = now()
FROM jobs j
WHERE j.id = c.job_id;
