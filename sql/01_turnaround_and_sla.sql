-- Turnaround time (hours) from receipt to activation and SLA compliance (72h), by segment.
WITH tat AS (
    SELECT c.case_id, c.segment,
           (julianday(a.event_at) - julianday(c.received_at)) * 24 AS tat_hours
    FROM cases c
    JOIN events a ON a.case_id = c.case_id AND a.stage = 'activated'
)
SELECT segment,
       COUNT(*)                                             AS activated_cases,
       ROUND(AVG(tat_hours), 1)                             AS avg_tat_hours,
       ROUND(100.0 * SUM(tat_hours <= 72) / COUNT(*), 1)    AS sla_72h_pct
FROM tat
GROUP BY segment
ORDER BY activated_cases DESC;
