SELECT 
    order_date,
    SUM(total_price) AS revenue
FROM fact_orders
GROUP BY order_date
ORDER BY order_date ASC;