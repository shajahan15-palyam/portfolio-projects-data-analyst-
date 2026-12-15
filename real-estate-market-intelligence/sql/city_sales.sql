SELECT city, SUM(sales) AS recorded_sales, COUNT(sales) AS reported_months FROM fact GROUP BY city ORDER BY recorded_sales DESC LIMIT 15;
