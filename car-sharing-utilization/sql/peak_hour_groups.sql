SELECT peak_hour,SUM(car_hours) AS combined_zone_car_hours,COUNT(*) AS zones FROM fact GROUP BY peak_hour ORDER BY peak_hour;
