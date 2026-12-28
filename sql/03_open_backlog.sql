-- Open cases (not yet activated), their current stage and age in days at the end of the period.
WITH last_event AS (
    SELECT case_id, MAX(event_at) AS last_at FROM events GROUP BY case_id
)
SELECT c.case_id, c.segment, c.analyst, ev.stage AS current_stage,
       ROUND(julianday('2026-12-15') - julianday(c.received_at), 1) AS age_days
FROM cases c
JOIN last_event le ON le.case_id = c.case_id
JOIN events ev ON ev.case_id = le.case_id AND ev.event_at = le.last_at
WHERE c.case_id NOT IN (SELECT case_id FROM events WHERE stage = 'activated')
ORDER BY age_days DESC;
