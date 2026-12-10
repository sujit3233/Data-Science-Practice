# 10 December 2026 — Python MySQL practical

Student admission and remaining fees management. Classroom and chat-based, AI-assisted reference notes; not independently verified solutions. Names and registration numbers are replaced with example labels and IDs for the public repository. Fees and course distribution are practice values from the notes. Run SQL in MySQL Workbench and Python snippets separately using the connection in Q3. Never commit a real password. Use a local scratch database.

## Q1. Create a student database and students table.

```sql
CREATE DATABASE IF NOT EXISTS student_db;
USE student_db;
CREATE TABLE IF NOT EXISTS students (
    reg_no INT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    course_name VARCHAR(50) NOT NULL,
    total_fees DECIMAL(10,2) NOT NULL,
    paid_fees DECIMAL(10,2) NOT NULL
);
```

## Q2. Insert 20 student records and display them.

```sql
INSERT IGNORE INTO students
(reg_no, student_name, course_name, total_fees, paid_fees)
VALUES
(1, 'Student 01', 'Python', 25000, 25000),
(2, 'Student 02', 'Data Analytics', 35000, 20000),
(3, 'Student 03', 'Python', 25000, 15000),
(4, 'Student 04', 'Data Science', 45000, 45000),
(5, 'Student 05', 'Power BI', 20000, 10000),
(6, 'Student 06', 'Data Analytics', 35000, 35000),
(7, 'Student 07', 'Python', 25000, 5000),
(8, 'Student 08', 'Data Science', 45000, 25000),
(9, 'Student 09', 'Power BI', 20000, 20000),
(10, 'Student 10', 'Data Analytics', 35000, 15000),
(11, 'Student 11', 'Python', 25000, 25000),
(12, 'Student 12', 'Data Science', 45000, 10000),
(13, 'Student 13', 'Power BI', 20000, 5000),
(14, 'Student 14', 'Data Analytics', 35000, 35000),
(15, 'Student 15', 'Python', 25000, 10000),
(16, 'Student 16', 'Data Science', 45000, 45000),
(17, 'Student 17', 'Power BI', 20000, 15000),
(18, 'Student 18', 'Data Analytics', 35000, 25000),
(19, 'Student 19', 'Python', 25000, 20000),
(20, 'Student 20', 'Data Science', 45000, 30000);

SELECT * FROM students;
```

## Q3. Connect Python to MySQL and fetch all student records.

Install the connector in your environment: `python -m pip install mysql-connector-python`.

```python
import mysql.connector
from getpass import getpass

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("MySQL password: "),
    port=3306,
    database="student_db"
)

cursor = conn.cursor(dictionary=True)
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()

for record in data:
    print(record)
```

Use the connection and cursor setup above for Q4–Q10. Close the cursor and connection after each practical.

## Q4. Display students separately according to course.

```python
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()
courses = {}

for record in data:
    course = record['course_name']
    if course not in courses:
        courses[course] = []
    courses[course].append(record)

for course, students in courses.items():
    print("Course:", course)
    for record in students:
        print(record)
```

## Q5. Create separate admission tables in MySQL Workbench.

```sql
USE student_db;
CREATE TABLE IF NOT EXISTS python_admission LIKE students;
CREATE TABLE IF NOT EXISTS DataAnalytics_admission LIKE students;
CREATE TABLE IF NOT EXISTS DataScience_admission LIKE students;
CREATE TABLE IF NOT EXISTS PowerBI_admission LIKE students;
SHOW TABLES;
```

Use exact table names on your system.

## Q6. Insert Python students into python_admission.

Original classroom pattern (a second run may cause duplicate error 1062).

```python
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()

for record in data:
    if record['course_name'] == 'Python':
        value = tuple(record.values())
        query = "INSERT INTO python_admission VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(query, value)
        conn.commit()
```

Verify: `SELECT * FROM python_admission;` — expected 6 rows on the example dataset.

## Q7. Separate all four courses into their respective tables.

```python
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()

for record in data:
    value = tuple(record.values())

    if record['course_name'] == 'Python':
        query = "INSERT IGNORE INTO python_admission VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(query, value)

    elif record['course_name'] == 'Data Analytics':
        query = "INSERT IGNORE INTO DataAnalytics_admission VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(query, value)

    elif record['course_name'] == 'Data Science':
        query = "INSERT IGNORE INTO DataScience_admission VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(query, value)

    elif record['course_name'] == 'Power BI':
        query = "INSERT IGNORE INTO PowerBI_admission VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(query, value)

conn.commit()
print("Course-wise data inserted successfully")
```

```sql
SELECT * FROM python_admission;
SELECT * FROM DataAnalytics_admission;
SELECT * FROM DataScience_admission;
SELECT * FROM PowerBI_admission;
```

Expected: 6, 5, 5, 4 records respectively.

## Q8. Create remaining_fees table.

```sql
USE student_db;
CREATE TABLE IF NOT EXISTS remaining_fees (
    reg_no INT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    course_name VARCHAR(50) NOT NULL,
    rfees DECIMAL(10,2) NOT NULL
);
```

Only reg_no is the primary key.

## Q9. Calculate and insert pending fees.

Formula: rfees = total_fees - paid_fees. Only insert records where rfees > 0.

Method 1 — explicit tuple, as in the laptop screenshot.

```python
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()

for record in data:
    rfees = record['total_fees'] - record['paid_fees']
    if rfees > 0:
        value = (
            record['reg_no'],
            record['student_name'],
            record['course_name'],
            rfees
        )
        query = "INSERT INTO remaining_fees VALUES (%s,%s,%s,%s)"
        cursor.execute(query, value)
        conn.commit()
```

Method 2 — alternative with pop() and tuple(record.values()).

```python
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()

for record in data:
    rfees = record['total_fees'] - record['paid_fees']
    if rfees > 0:
        record.pop('total_fees')
        record.pop('paid_fees')
        record['rfees'] = rfees
        value = tuple(record.values())
        query = "INSERT IGNORE INTO remaining_fees VALUES (%s,%s,%s,%s)"
        cursor.execute(query, value)
        conn.commit()
```

Verify: `SELECT * FROM remaining_fees;` — expected 13 records on the example dataset.

## Q10. Handle duplicate records using try-except.

Teacher's classroom pattern, with the connection from Q3.

```python
cursor.execute("SELECT * FROM students")
all_records = cursor.fetchall()

try:
    for record in all_records:
        if record['course_name'] == "Python":
            values = tuple(record.values())
            query = "INSERT INTO python_admission VALUES (%s,%s,%s,%s,%s)"
            cursor.execute(query, values)
            conn.commit()

except mysql.connector.errors.IntegrityError:
    print("duplicate records")

cursor.close()
conn.close()
```

This outer try block stops the loop at the first integrity error. IntegrityError may also represent other constraint violations. INSERT IGNORE was the alternative discussed in class/chat; it can suppress other errors as warnings and does not update existing rows.

## Errors and fixes

| Error | Cause | Fix |
| --- | --- | --- |
| 1064 | Unquoted space in a table name | Use the correct name, e.g. python_admission |
| 1146 | Destination table does not exist | SHOW TABLES; create the missing table in Workbench |
| 1062 | Duplicate primary key | INSERT IGNORE or exception handling |

## Quick revision

- dictionary=True returns rows as dictionaries.
- execute() runs SQL; fetchall() fetches remaining result rows.
- for and if/elif filter rows.
- record.values() and tuple() prepare parameters; the order must match the destination columns.
- pop() changes the Python dictionary, not the original database record.
- %s is a connector parameter placeholder.
- commit() saves transaction changes.
- PRIMARY KEY uniquely identifies records; DECIMAL(10,2) stores exact decimals.
- CREATE TABLE ... LIKE copies table structure, not rows.
- try/except handles exceptions; IntegrityError indicates a constraint violation.
- Close resources with cursor.close() and conn.close() after each practical.

Reference code has not been executed against the user's local MySQL database. No exercise is marked independently verified.
