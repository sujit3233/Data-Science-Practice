"""Mission Job Ready | Unit 01: Python Fundamentals | 25 December 2026.

Reviewed versions of my practice attempts, with assisted corrections.
Run with Python 3. The four exercises run in sequence using sample inputs.
"""

# Q3: Course enrollment slip. The enrollment status is fixed.
name = input("Full name: ")
course = input("Course: ")
batch = input("Batch: ")
city = input("City: ")

print(f"""--- Enrollment Slip ---
Name: {name}
Course: {course}
Batch: {batch}
City: {city}
Status: Enrolled""")


# Q4: Event pass. Separate print arguments put a space between the names.
first_name = input("First name: ")
last_name = input("Last name: ")
event = input("Event: ")
date = input("Event date: ")
seat = input("Seat number: ")

print("--- Event Pass ---")
print("Name:", first_name, last_name)
print(f"""Event: {event}
Date: {date}
Seat: {seat}""")


# Q5: Mock receipt. Keep the amount as text to preserve the entered format.
customer = input("Customer name: ")
account_type = input("Account type: ")
amount = input("Deposit amount: ")

print(f"""--- Deposit Receipt ---
Customer: {customer}
Account Type: {account_type}
Deposit Amount: {amount}
Status: Successful""")


# Mini project: Interactive personal introduction with a custom goal.
full_name = input("Full name: ")
city = input("City: ")
course = input("Course: ")
dream_job = input("Dream job: ")
goal = input("Your goal: ")

print(f"""--- Personal Introduction ---
Name: {full_name}
City: {city}
Course: {course}
Dream Job: {dream_job}
Goal: {goal}""")
