SELECT zone_id,ROUND(car_hours,2) AS car_hours,centroid_lat,centroid_lon,peak_hour FROM fact ORDER BY car_hours DESC LIMIT 15;
