"""Unit 3 - Calculate monthly expenses and check a 20% savings goal."""

monthly_salary = int(input("Enter monthly salary: "))
if monthly_salary <= 0:
    raise SystemExit("Monthly salary must be positive.")

house_rent = int(input("Enter house rent: "))
food_expenses = int(input("Enter food expenses: "))
travelling_expenses = int(input("Enter travelling expenses: "))
other_expenses = int(input("Enter other expenses: "))

total_exp = house_rent + food_expenses + travelling_expenses + other_expenses
saving = monthly_salary - total_exp
saving_per = saving / monthly_salary * 100
saving_check = saving_per >= 20
yearly_saving = saving * 12

print(f"""
---------- Salary and Expense Report ----------
Salary: {monthly_salary}
Total expenses: {total_exp}
Monthly savings: {saving}
Savings percentage: {saving_per:.2f}%
Saving at least 20%: {saving_check}
Projected yearly savings: {yearly_saving}
""")
