SELECT year,ROUND(100.0*COUNT(sales)/COUNT(*),2) AS sales_coverage_pct,ROUND(100.0*COUNT(volume)/COUNT(*),2) AS volume_coverage_pct FROM fact GROUP BY year ORDER BY year;
