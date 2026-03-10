CREATE TABLE IF NOT EXISTS fact_orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    product TEXT,
    quantity INT,
    price NUMERIC(12,2),
    total_amount NUMERIC(12,2),
    order_date DATE
);