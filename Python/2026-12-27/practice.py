"""Unit 3 - Python Operators and Unit 4 - Conditional Statements | 27 December 2026

Run python3 practice.py to see the sample answers.
Run python3 practice.py 1 (or 2 through 8) to try one exercise.
"""

import sys


# PRACTICAL QUESTIONS

def shopping_bill(price, quantity, discount_percent):
    """Q1. Read price, quantity and discount percentage. Find the total,
    discount amount and final shopping bill.
    Example: 1000, 2, 10 -> Total 2000, Discount 200.0, Final bill 1800.0
    """
    total = price * quantity
    discount = total * discount_percent / 100
    print(f"Total: {total}\nDiscount: {discount}\nFinal bill: {total - discount}")


def exam_eligibility(attendance, marks):
    """Q2. Is a student eligible with at least 75% attendance AND 40 marks?
    Example: 82, 65 -> Eligible: True
    """
    eligible = attendance >= 75 and marks >= 40
    print(f"Eligible: {eligible}")


def salary_update():
    """Q3. Start with 30000. Use += for a 5000 raise and -= for 2000 tax.
    Expected output: After increment 35000, After tax 33000
    """
    salary = 30000
    salary += 5000
    print(f"After increment: {salary}")
    salary -= 2000
    print(f"After tax: {salary}")


def skill_and_scholarship(skill, amount):
    """Q4. Is the entered skill in 'Python SQL Excel'? Is the scholarship positive?
    Example: Python, 10000 -> Skill available: True, Scholarship received: True
    """
    skills = "Python SQL Excel"
    print(f"Skill available: {skill in skills.split()}")
    print(f"Scholarship received: {amount > 0}")


def loan_eligibility(salary, emi, expenses, score):
    """Q5. Calculate savings after EMI and expenses. Does the applicant have
    at least 10000 in savings and a credit score of at least 700?
    Example: 60000, 15000, 25000, 750 -> Savings: 20000, Loan eligible: True
    """
    savings = salary - emi - expenses
    eligible = savings >= 10000 and score >= 700
    print(f"Savings: {savings}\nLoan eligible: {eligible}")


# INTERVIEW QUESTIONS AND ANSWERS

def interview_answers():
    # Q1. How do /, // and % differ?
    # / divides, // rounds the quotient down, and % gives the remainder.
    print(10 / 4, 10 // 4, 10 % 4)  # 2.5 2 2
    print(-10 // 3)  # -4

    # Q2. How do and, or, not and short-circuit evaluation work?
    # and stops at the first falsy operand. or stops at the first truthy one.
    # Otherwise they return the last operand. not reverses the truth value.
    salary = 0
    print(salary != 0 and 500 / salary >= 0.2)  # False, division skipped
    print("" or "Guest")  # Guest
    print(not False)  # True

    # Q3. What is the difference between == and is?
    # == compares values. is checks whether both names refer to one object.
    a = [1, 2]
    b = [1, 2]
    c = a
    print(a == b, a is b, a is c)  # True False True

    # Q4. Predict the output. Multiplication happens before addition.
    print(10 + 3 * 2)  # 16
    print(10 + 5 * 2)  # 20
    print((10 + 5) * 2)  # 30
    print(10 % 3)  # 1
    print(5 > 3 and 2 > 4)  # False
    print(not False)  # True

    # Q5. How do you check loan eligibility and safely calculate savings %?
    # Combine the thresholds with and. Check salary before dividing.
    salary, emi, expenses, score = 60000, 15000, 25000, 750
    savings = salary - emi - expenses
    print(savings >= 10000 and score >= 700)  # True
    if salary > 0:
        print(f"{savings / salary:.2%}")  # 33.33%
    else:
        print("Savings percentage unavailable")


def power_quiz():
    # Extra quiz. Predict each output. Python groups ** from right to left.
    print(4 ** 2)  # 16
    print(2 ** 5)  # 32
    print(5 ** 3)  # 125
    print(3 ** 2)  # 9
    print(2 ** 3 ** 2)  # 512 because 2 ** 9 = 512
    print(-2 ** 2)  # -4 because the minus applies after exponentiation
    print((-2) ** 2)  # 4
    print(3 ** 2 ** 2)  # 81
    print((3 ** 2) ** 2)  # 81
    print(2 ** 2 ** 3)  # 256
    print((2 ** 2) ** 3)  # 64


# MINI PROJECT

def expense_report(salary, rent, food, travel, other):
    """Calculate total expenses, monthly savings and savings percentage.
    Check whether savings reach 20% of salary. Project savings for 12 months.
    Example: 50000, 15000, 8000, 4000, 5000
    Output: Expenses 32000, Savings 18000, Percentage 36.00%, Good savings True,
    Projected yearly savings 216000.
    """
    expenses = rent + food + travel + other
    savings = salary - expenses
    print(f"Salary: {salary}\nTotal expenses: {expenses}\nMonthly savings: {savings}")
    if salary > 0:
        percentage = savings / salary * 100
        print(f"Savings percentage: {percentage:.2f}%")
        print(f"Saving at least 20%: {percentage >= 20}")
    else:
        print("Savings percentage and 20% check unavailable")
    print(f"Projected yearly savings: {savings * 12}")


# UNIT 4 - CONDITIONAL STATEMENTS | 27 December 2026
# PRACTICAL QUESTIONS

def pass_fail(marks):
    """Q1. Read marks from 0 to 100. Print Pass for 40 or more, Fail below
    40 and Invalid Marks for any value outside the valid range.
    Examples: 35 -> Fail, 65 -> Pass, 123 -> Invalid Marks
    """
    if marks < 0 or marks > 100:
        print("Invalid Marks")
    elif marks >= 40:
        print("Pass")
    else:
        print("Fail")


def salary_parity(salary):
    """Q2. Read an integer salary and use if-else to report even or odd.
    Examples: 15000 -> 15000 is Even, 15001 -> 15001 is Odd
    """
    if salary % 2 == 0:
        print(f"{salary} is Even")
    else:
        print(f"{salary} is Odd")


exercises = [
    (shopping_bill, ("Price", "Quantity", "Discount %"), (1000, 2, 10)),
    (exam_eligibility, ("Attendance %", "Marks"), (82, 65)),
    (salary_update, (), ()),
    (skill_and_scholarship, ("Skill", "Scholarship amount"), ("Python", 10000)),
    (loan_eligibility, ("Salary", "EMI", "Expenses", "Credit score"), (60000, 15000, 25000, 750)),
    (expense_report, ("Salary", "Rent", "Food", "Travel", "Other"), (50000, 15000, 8000, 4000, 5000)),
    (pass_fail, ("Marks",), (65,)),
    (salary_parity, ("Salary",), (15000,)),
]


if __name__ == "__main__":
    if len(sys.argv) == 1:
        for solve, labels, sample in exercises:
            print("\n" + solve.__doc__)
            solve(*sample)
        print("\nInterview answers")
        interview_answers()
        print("\nPower quiz answers")
        power_quiz()
    elif len(sys.argv) == 2 and sys.argv[1] in ("1", "2", "3", "4", "5", "6", "7", "8"):
        solve, labels, sample = exercises[int(sys.argv[1]) - 1]
        print(solve.__doc__)
        values = []
        for label in labels:
            value = input(label + ": ").strip()
            values.append(value if label == "Skill" else int(value))
        solve(*values)
    else:
        raise SystemExit("Usage: python3 practice.py [1-8]")
