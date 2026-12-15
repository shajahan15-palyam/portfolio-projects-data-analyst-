SELECT size,ROUND(AVG(spend_per_guest),2) AS avg_spend_per_guest,COUNT(*) AS bills FROM fact GROUP BY size ORDER BY size;
