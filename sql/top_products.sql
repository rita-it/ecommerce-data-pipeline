SELECT 
    p.product_name,
    SUM(f.quantity) AS total_sold
FROM fact_orders f
JOIN dim_products p ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_sold DESC;