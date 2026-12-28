-- Exception rate at the control desk and average time to resolve, by exception type.
SELECT e.exception,
       COUNT(*)                                                               AS cases,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM cases), 1)              AS pct_of_all_cases,
       ROUND(AVG((julianday(e.resolved_at) - julianday(e.opened_at)) * 24), 1) AS avg_hours_to_resolve
FROM exceptions e
GROUP BY e.exception
ORDER BY cases DESC;
