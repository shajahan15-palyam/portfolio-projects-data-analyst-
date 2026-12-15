SELECT day,ROUND(SUM(total_bill),2) AS bill_revenue,COUNT(*) AS bills,ROUND(AVG(total_bill),2) AS avg_check FROM fact GROUP BY day ORDER BY bill_revenue DESC;
