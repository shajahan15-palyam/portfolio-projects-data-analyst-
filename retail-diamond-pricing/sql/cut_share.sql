WITH g AS (SELECT cut,COUNT(*) AS products FROM fact GROUP BY cut) SELECT cut,products,ROUND(100.0*products/SUM(products) OVER(),2) AS product_share_pct FROM g ORDER BY products DESC;
