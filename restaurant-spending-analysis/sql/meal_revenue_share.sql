WITH g AS (SELECT time,SUM(total_bill) AS revenue FROM fact GROUP BY time) SELECT time,ROUND(revenue,2) AS revenue,ROUND(100.0*revenue/SUM(revenue) OVER(),2) AS share_pct FROM g;
