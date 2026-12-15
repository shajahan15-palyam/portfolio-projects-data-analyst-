SELECT cut,ROUND(AVG(price),2) AS average_price,COUNT(*) AS products,ROUND(AVG(price_per_carat),2) AS avg_price_per_carat FROM fact GROUP BY cut ORDER BY average_price DESC;
