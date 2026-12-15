SELECT time,ROUND(AVG(total_bill),2) AS avg_check,COUNT(*) AS bills,ROUND(100*SUM(tip)/SUM(total_bill),2) AS weighted_tip_pct FROM fact GROUP BY time;
