
DROP TABLE IF EXISTS analytics_sales;

CREATE TABLE analytics_sales AS
SELECT
    country,
    product_category,
    SUM(quantity * unit_price) AS total_revenue,
    COUNT(transaction_id) AS total_orders
FROM raw_transactions
GROUP BY country, product_category;

