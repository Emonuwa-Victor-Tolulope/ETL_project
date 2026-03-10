CREATE TABLE IF NOT EXISTS staging_customers_orders (
    order_id INT,
    customer_id INT,
    product TEXT,
    quantity INT,
    price NUMERIC,
    order_date DATE
);