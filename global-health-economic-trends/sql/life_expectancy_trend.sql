SELECT year,ROUND(AVG(lifeExp),2) AS country_mean_life_expectancy,ROUND(SUM(lifeExp*pop)/SUM(pop),2) AS population_weighted_mean FROM fact GROUP BY year ORDER BY year;
