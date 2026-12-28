-- Monthly KPIs: cases received, activated within SLA and exception rate.
WITH base AS (
    SELECT c.case_id, strftime('%Y-%m', c.received_at) AS month,
           (julianday(a.event_at) - julianday(c.received_at)) * 24 AS tat_hours,
           EXISTS (SELECT 1 FROM exceptions x WHERE x.case_id = c.case_id) AS had_exception
    FROM cases c
    LEFT JOIN events a ON a.case_id = c.case_id AND a.stage = 'activated'
)
SELECT month,
       COUNT(*)                                                       AS received,
       SUM(tat_hours IS NOT NULL)                                     AS activated,
       ROUND(100.0 * SUM(tat_hours <= 72) / SUM(tat_hours IS NOT NULL), 1) AS sla_72h_pct,
       ROUND(100.0 * SUM(had_exception) / COUNT(*), 1)                AS exception_rate_pct
FROM base
GROUP BY month
ORDER BY month;
