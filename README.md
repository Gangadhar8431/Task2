CREATE DATABASE company_db;
USE company_db;


CREATE TABLE employees (
    employee_id INT,
    name VARCHAR(50),
    email VARCHAR(100),
    department VARCHAR(30),
    salary DECIMAL(10,2),
    joining_date DATE
);

DESC employees;


INSERT INTO employees
    (employee_id, name, email, department, salary, joining_date)
VALUES
    (101, 'Aman', 'aman@gmail.com', 'IT', 45000, '2026-01-10');
INSERT INTO employees
    (employee_id, name, email, department, salary, joining_date)
VALUES
    (102, 'Priya', 'priya@gmail.com', 'HR', 40000, '2026-02-15'),
    (103, 'Rahul', 'rahul@gmail.com', 'Sales', 38000, '2026-03-12');

SELECT *
FROM employees;


-- Display only employee names
SELECT name
FROM employees;


-- Display employee names and salaries
SELECT name, salary
FROM employees;


-- Display email, name and department
SELECT email, name, department
FROM employees;


-- ============================================================
-- TASK 6: CREATE TABLE WITH CONSTRAINTS
-- ============================================================

CREATE TABLE validated_employees (
    employee_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    department VARCHAR(30) DEFAULT 'General',
    salary DECIMAL(10,2) CHECK (salary >= 0),
    joining_date DATE
);

-- Check table structure
DESC validated_employees;


-- ============================================================
-- TASK 7: TEST CONSTRAINTS
-- ============================================================

-- TEST 1: Valid record
-- This should work
INSERT INTO validated_employees
    (name, email, department, salary, joining_date)
VALUES
    ('Sneha', 'sneha@gmail.com', 'IT', 52000, '2026-04-10');


-- TEST 2: Missing name
-- This should FAIL because name is NOT NULL
INSERT INTO validated_employees
    (email, department, salary, joining_date)
VALUES
    ('kiran@gmail.com', 'Sales', 42000, '2026-04-12');


-- TEST 3: Duplicate email
-- This should FAIL because email is UNIQUE
INSERT INTO validated_employees
    (name, email, department, salary, joining_date)
VALUES
    ('Ravi', 'sneha@gmail.com', 'HR', 39000, '2026-04-14');


-- TEST 4: Department not provided
-- This should work and department becomes 'General'
INSERT INTO validated_employees
    (name, email, salary, joining_date)
VALUES
    ('Meera', 'meera@gmail.com', 48000, '2026-04-16');


-- TEST 5: Negative salary
-- This should FAIL because of CHECK (salary >= 0)
INSERT INTO validated_employees
    (name, email, department, salary, joining_date)
VALUES
    ('Arjun', 'arjun@gmail.com', 'Finance', -5000, '2026-04-18');


-- View validated employees
SELECT *
FROM validated_employees;


-- ============================================================
-- FINAL INTERVIEW CHALLENGE: STUDENTS TABLE
-- ============================================================

CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    course VARCHAR(50) DEFAULT 'SQL',
    marks DECIMAL(5,2) CHECK (marks >= 0 AND marks <= 100),
    joining_date DATE
);


-- Insert student with all values
INSERT INTO students
    (name, email, course, marks, joining_date)
VALUES
    ('Niranjan', 'niranjan@gmail.com', 'Java', 85.50, '2026-08-19');


-- Insert student without course
-- Course will automatically become 'SQL'
INSERT INTO students
    (name, email, marks, joining_date)
VALUES
    ('Rahul', 'rahul@gmail.com', 92, '2026-08-20');


-- Display all students
SELECT *
FROM students;


-- Check students table structure
DESC students;


-- ============================================================
-- OPTIONAL: TEST STUDENT CONSTRAINTS
-- ============================================================

-- Missing name - SHOULD FAIL
INSERT INTO students
    (email, course, marks, joining_date)
VALUES
    ('test@gmail.com', 'Java', 80, '2026-08-21');


-- Duplicate email - SHOULD FAIL
INSERT INTO students
    (name, email, course, marks, joining_date)
VALUES
    ('Test User', 'niranjan@gmail.com', 'Python', 75, '2026-08-21');


-- Marks below 0 - SHOULD FAIL
INSERT INTO students
    (name, email, course, marks, joining_date)
VALUES
    ('Test User 2', 'test2@gmail.com', 'Java', -10, '2026-08-21');


-- Marks above 100 - SHOULD FAIL
INSERT INTO students
    (name, email, course, marks, joining_date)
VALUES
    ('Test User 3', 'test3@gmail.com', 'Java', 110, '2026-08-21');



SELECT *
FROM employees;

SELECT *
FROM validated_employees;

SELECT *
FROM students;
