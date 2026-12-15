SELECT year, SUM(sales) AS recorded_sales, COUNT(sales) AS reported_months, COUNT(*) AS source_rows FROM fact GROUP BY year ORDER BY year;
