-- MySQL 8+. Synthetic practice data. No destructive statements.
-- Run once in a fresh practice database.
CREATE DATABASE IF NOT EXISTS practice_db;
USE practice_db;
CREATE TABLE departments (department_id INT PRIMARY KEY, department_name VARCHAR(50) NOT NULL);
CREATE TABLE employees (
 employee_id INT PRIMARY KEY, employee_name VARCHAR(60) NOT NULL,
 department_id INT, job_title VARCHAR(50), salary DECIMAL(12,2),
 manager_id INT NULL, hire_date DATE,
 FOREIGN KEY (department_id) REFERENCES departments(department_id),
 FOREIGN KEY (manager_id) REFERENCES employees(employee_id)
);
INSERT INTO departments VALUES (1,'Analytics'),(2,'Engineering'),(3,'HR'),(4,'Finance');
INSERT INTO employees VALUES (1,'Asha',1,'Manager',90000,NULL,'2023-01-10'),(2,'Ravi',2,'Manager',95000,NULL,'2023-02-01');
INSERT INTO employees VALUES (3,'Neha',1,'Analyst',60000,1,'2024-01-15'),(4,'Amit',1,'Analyst',60000,1,'2024-03-01'),(5,'Om',2,'Developer',45000,2,'2025-05-01'),(6,'Isha',2,'Developer',NULL,2,'2025-07-01'),(7,'Meera',3,'Associate',40000,NULL,'2025-08-01'),(8,'Kiran',NULL,'Intern',20000,NULL,'2026-01-01');
CREATE TABLE customers (customer_id INT PRIMARY KEY, customer_name VARCHAR(50), city VARCHAR(50), signup_date DATE);
INSERT INTO customers VALUES (1,'Asha','Pune','2025-12-10'),
(2,'Ravi','Mumbai','2025-12-15'),
(3,'Neha','Pune','2026-01-02'),
(4,'Amit','Nashik','2026-01-15'),
(5,'Om','Pune','2026-02-01'),
(6,'Isha','Mumbai','2026-02-12'),
(7,'Meera','Nagpur','2026-03-01'),
(8,'Kiran','Pune','2026-03-15');
CREATE TABLE orders (order_id INT PRIMARY KEY, customer_id INT NOT NULL, order_date DATE NOT NULL, product VARCHAR(50), category VARCHAR(50), quantity INT, unit_price DECIMAL(10,2), status VARCHAR(20), FOREIGN KEY(customer_id) REFERENCES customers(customer_id));
INSERT INTO orders VALUES (101,1,'2026-01-05','Keyboard','Electronics',2,1200,'Completed'),
(102,2,'2026-01-06','Notebook','Stationery',5,80,'Completed'),
(103,3,'2026-01-20','Mouse','Electronics',1,600,'Cancelled'),
(104,1,'2026-02-03','Pen','Stationery',10,20,'Completed'),
(105,4,'2026-02-15','Chair','Furniture',1,4500,'Completed'),
(106,2,'2026-02-18','Keyboard','Electronics',1,1200,'Completed'),
(107,5,'2026-03-01','Desk','Furniture',1,7000,'Completed'),
(108,3,'2026-03-05','Notebook','Stationery',3,80,'Completed'),
(109,6,'2026-03-19','Mouse','Electronics',2,600,'Completed'),
(110,1,'2026-04-02','Chair','Furniture',2,4500,'Cancelled'),
(111,4,'2026-04-05','Desk','Furniture',1,7000,'Completed'),
(112,2,'2026-04-07','Pen','Stationery',12,20,'Completed'),
(113,5,'2026-05-01','Keyboard','Electronics',1,1200,'Completed'),
(114,6,'2026-05-04','Notebook','Stationery',4,80,'Completed'),
(115,7,'2026-05-12','Mouse','Electronics',1,600,'Completed'),
(116,3,'2026-06-01','Chair','Furniture',1,4500,'Completed'),
(117,1,'2026-06-10','Desk','Furniture',1,7000,'Completed'),
(120,2,'2026-06-20','Mouse',' electronics ',1,600,'Completed');
