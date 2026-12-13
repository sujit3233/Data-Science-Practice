-- SQL Day 01 | 2026-12-13
-- AI-assisted reconstruction of today's MySQL Workbench practice.
-- Run once in a fresh scratch environment; example data is synthetic.
CREATE DATABASE IF NOT EXISTS sql_day01_practice;
USE sql_day01_practice;

CREATE TABLE student_marks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    gender ENUM('Male', 'Female', 'Other'),
    date_of_birth DATE
);

RENAME TABLE student_marks TO student;

ALTER TABLE student ADD COLUMN is_active BOOLEAN DEFAULT TRUE;
ALTER TABLE student DROP COLUMN is_active;

-- Preserve NOT NULL when changing column definition and position.
-- The existing unique index is retained by MODIFY COLUMN.
ALTER TABLE student MODIFY COLUMN email VARCHAR(100) NOT NULL AFTER id;
ALTER TABLE student MODIFY COLUMN date_of_birth DATE FIRST;

-- Current order: date_of_birth, id, email, name, gender.
INSERT INTO student VALUES
('2004-01-15', DEFAULT, 'student1@example.com', 'Student One', 'Male');

-- Recommended: explicit column names; omit auto-increment ID.
INSERT INTO student (name, email, gender, date_of_birth)
VALUES ('Student Two', 'student2@example.com', 'Female', '2004-05-10');

SHOW DATABASES;
SHOW TABLES;
DESC student;
SHOW CREATE TABLE student;
SELECT * FROM student;
