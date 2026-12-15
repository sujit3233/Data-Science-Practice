-- SQL Day 02 | 2026-12-15
-- AI-prepared practice material for self-study (not a completed study log).
-- MySQL: select a scratch database before running this script.
-- Synthetic data; temporary table is scoped to this connection.

CREATE TEMPORARY TABLE IF NOT EXISTS practice_day02_products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(80) NOT NULL,
    category VARCHAR(40) NOT NULL,
    price DECIMAL(10,2) NOT NULL
);

-- Re-running the script replaces only rows in this temporary table.
DELETE FROM practice_day02_products;
INSERT INTO practice_day02_products VALUES
(1, 'Laptop', 'Electronics', 55000),
(2, 'Mouse', 'Electronics', 800),
(3, 'Keyboard', 'Electronics', 1500),
(4, 'Shirt', 'Clothing', 999),
(5, 'Jeans', 'Clothing', 1499),
(6, 'Rice', 'Grocery', 1200);

-- 1. Retrieve products costing more than 1000. Expected: IDs 1,3,5,6.
SELECT * FROM practice_day02_products WHERE price > 1000 ORDER BY product_id;

-- 2. Filter by category and price. Expected: IDs 2,3.
SELECT * FROM practice_day02_products
WHERE category = 'Electronics' AND price <= 2000 ORDER BY product_id;

-- 3. Find products in an inclusive price range. Expected: IDs 3,5,6.
SELECT * FROM practice_day02_products
WHERE price BETWEEN 1000 AND 1500 ORDER BY product_id;

-- 4. Find products in either of two categories. Expected: IDs 4,5,6.
SELECT * FROM practice_day02_products
WHERE category IN ('Clothing', 'Grocery') ORDER BY product_id;

-- 5. Find product names beginning with K. Expected: Keyboard.
SELECT product_name FROM practice_day02_products WHERE product_name LIKE 'K%';

-- 6. Return unique categories in alphabetical order. Expected: 3 rows.
SELECT DISTINCT category FROM practice_day02_products ORDER BY category;

-- 7. Find the two most expensive products. Expected: Laptop, Keyboard.
SELECT product_name, price FROM practice_day02_products
ORDER BY price DESC, product_id ASC LIMIT 2;

-- Try independently:
-- A. Return products below 1000, sorted by price ascending.
-- B. Return all non-electronics products.
-- C. Return the cheapest product in the Clothing category.
-- Interview check: BETWEEN includes both endpoints; WHERE filters rows
-- before results are sorted by ORDER BY. LIMIT without ORDER BY does
-- not guarantee which rows will be returned.
