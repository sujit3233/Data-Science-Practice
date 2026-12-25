"""Unit 02 | Variables and data types | 25 December 2026

Reviewed from practice screenshots with assisted edits to names and labels.
Run in order with the sample inputs in each comment. Use fictional data.
"""

# Q1: Student details with types (handbook sample)
name = "Sujit"
age = 21
cgpa = 8.5
print(name, type(name))
print(age, type(age))
print(cgpa, type(cgpa))

# Q2: Swap two numbers using multiple assignment
a, b = 10, 20
a, b = b, a
print("After Swap:", a, b)

# Q3: Salary after bonus (30000, 5000)
basic_salary = input("Basic salary: ")
bonus = input("Bonus: ")
total_salary = int(basic_salary) + int(bonus)
print("Total Salary:", total_salary)

# Q4: GST is an amount, not a percentage (1000, 180.0).
product_price = input("Product price: ")
gst = input("GST amount: ")
total_price = int(product_price) + float(gst)
print("Total Price:", total_price)
print("Type:", type(total_price))

# Q5: Student record (Sujit, 85, 10000)
scholarship = None
name = input("Name: ")
marks = int(input("Marks: "))
scholarship = int(input("Scholarship: "))
print(f"""Name: {name}
Marks: {marks} {type(marks)}
Scholarship: {scholarship} {type(scholarship)}""")

# Mini project: Student Profile Generator (Alex, 21, Python, 8.5, Pune)
# Basic version assumes valid numeric input. Revisit validation in Unit 15.
name = input("Name: ")
age = int(input("Age: "))
course = input("Course: ")
cgpa = float(input("CGPA: "))
city = input("City: ")
next_year_age = age + 1

print(f"""--- Student Profile ---
Name: {name}
Age: {age}
Age Next Year: {next_year_age}
Course: {course}
CGPA: {cgpa}
City: {city}""")
