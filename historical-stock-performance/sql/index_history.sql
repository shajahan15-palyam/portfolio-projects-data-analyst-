SELECT date,ROUND(AVG(price_index),4) AS equal_weight_mean_index FROM fact GROUP BY date ORDER BY date;
