-- 1. Overall SLA breach rate
SELECT COUNT(*) AS tickets, ROUND(100.0*AVG(sla_breached),1) AS breach_pct FROM tickets;
-- 2. Breach rate by category
SELECT category, COUNT(*) AS tickets, ROUND(100.0*AVG(sla_breached),1) AS breach_pct FROM tickets GROUP BY category ORDER BY breach_pct DESC;
-- 3. Effect of reassignments
SELECT reassignments, COUNT(*) AS tickets, ROUND(100.0*AVG(sla_breached),1) AS breach_pct FROM tickets GROUP BY reassignments ORDER BY reassignments;
-- 4. Problem areas: category and priority with at least 50 tickets
SELECT category, priority, COUNT(*) AS tickets, ROUND(100.0*AVG(sla_breached),1) AS breach_pct FROM tickets GROUP BY category, priority HAVING COUNT(*)>=50 ORDER BY breach_pct DESC LIMIT 5;
