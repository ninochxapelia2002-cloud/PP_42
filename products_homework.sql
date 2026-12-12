CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    quantity INT NOT NULL,
    price NUMERIC(10, 2) NOT NULL
);

INSERT INTO products (product_name, quantity, price) VALUES
('Mechanical Keyboard', 15, 145.00),
('Mechanical Keyboard', 25, 75.00),
('Wireless Mouse', 30, 45.00),
('Wireless Mouse', 12, 120.00),
('Gaming Monitor', 8, 320.00),
('Gaming Monitor', 20, 95.00),
('USB-C Hub', 40, 55.00),
('Desk Lamp', 18, 130.00),
('Webcam', 22, 85.00),
('Headphones', 10, 190.00);

SELECT
    SUM(quantity) AS total_quantity,
    MIN(price) AS min_price,
    MAX(price) AS max_price,
    ROUND(AVG(price), 2) AS avg_price,
    SUM(price) AS total_price
FROM products;

CREATE INDEX idx_products_name
ON products (product_name);

SELECT *
FROM products;

CREATE INDEX idx_products_name_price
ON products (product_name, price);

SELECT *
FROM products
WHERE product_name = 'Mechanical Keyboard'
  AND price > 100;