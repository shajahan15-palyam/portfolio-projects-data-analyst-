SELECT carat_band,ROUND(AVG(price),2) AS average_price,COUNT(*) AS products FROM fact GROUP BY carat_band ORDER BY MIN(carat);
