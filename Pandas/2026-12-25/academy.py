"""AI-assisted academy review using synthetic IDs and in-memory CSVs."""
from io import StringIO

import pandas as pd


def check_csv(frame):
    """Exercise CSV export without overwriting any local files."""
    csv = frame.to_csv(index=False)
    print(csv)
    pd.testing.assert_frame_equal(pd.read_csv(StringIO(csv)), frame.reset_index(drop=True))


# Test 1 Q22. Filter salaries and compare department totals with overall payroll.
staff = pd.DataFrame({
    "id": range(1, 6),
    "dept": ["IT", "HR", "IT", "Sales", "HR"],
    "salary": [35000, 30000, 40000, 32000, 36000],
})
above = staff[staff.salary > 32000]
payroll = staff.groupby("dept").salary.sum()
print(staff.head(3), above, staff.salary.mean(), payroll, sep="\n")
assert above.id.tolist() == [1, 3, 5] and staff.salary.mean() == 34600
assert payroll.to_dict() == {"HR": 66000, "IT": 75000, "Sales": 32000}

# Test 1 Q23. Follow the exercise order. Duplicates affect the fill value.
people = pd.DataFrame({
    "id": [1, 2, 3, 4, 1], "age": [25, None, 30, 28, 25],
    "city": ["Pune", "Mumbai", None, "Pune", "Pune"],
})
print(people.isna(), people.isna().sum(), sep="\n")
people["age"] = people.age.fillna(people.age.mean())
people["city"] = people.city.fillna(people.city.mode().iloc[0])
people = people.drop_duplicates()
assert len(people) == 4 and people.loc[1, "age"] == 27
assert people.loc[2, "city"] == "Pune"
check_csv(people)

# Test 1 Q24. Attach one department to each employee.
employees = pd.DataFrame({"id": range(1, 6), "dept_id": [10, 20, 10, 30, 20]})
departments = pd.DataFrame({"dept_id": [10, 20, 30], "dept": ["IT", "HR", "Sales"]})
joined = employees.merge(departments, on="dept_id", validate="many_to_one")
counts = joined.groupby("dept").size()
print(joined[["id", "dept"]], counts, sep="\n")
assert counts.to_dict() == {"HR": 2, "IT": 2, "Sales": 1}

# Test 2 Q22. Same spending and city do not imply the same customer.
customers = pd.DataFrame({
    "id": range(101, 106), "city": [" Pune ", "pune", "Mumbai", "Pune", "Mumbai"],
    "sales": [2500, 3200, 1800, 2500, 4000],
})
customers["city"] = customers.city.str.strip().str.title()
print(customers[customers.duplicated(keep=False)])
customers = customers.drop_duplicates()
by_city = customers.groupby("city").sales.sum()
print(by_city)
assert len(customers) == 5 and by_city.to_dict() == {"Mumbai": 5800, "Pune": 8200}
check_csv(customers)

# Test 2 Q23. Reconcile two views of the same sales.
sales = pd.DataFrame({
    "date": pd.to_datetime(["2026-03-10", "2026-01-12", "2026-02-05", "2026-01-20",
                            "2026-03-11", "2026-02-22", "2026-01-25", "2026-03-18"]),
    "region": ["West", "East", "North", "West", "East", "North", "West", "East"],
    "amount": [3000, 1200, 1500, 2200, 800, 2500, 1800, 2000],
})
regional = sales.groupby("region").amount.sum()
monthly = sales.groupby(sales.date.dt.to_period("M")).amount.sum().sort_index()
print(regional, monthly, regional.idxmax(), regional.max(), sep="\n")
assert regional.to_dict() == {"East": 4000, "North": 4000, "West": 7000}
assert monthly.tolist() == [5200, 4000, 5800]
assert monthly.sum() == regional.sum() == 15000

# Test 2 Q24. Keep unmatched orders and catch repeated lookup keys.
orders = pd.DataFrame({
    "order_id": range(1, 7), "id": [101, 102, 101, 103, 104, 999],
    "amount": [500, 800, 700, 600, 900, 400],
})
lookup = customers.loc[customers.id < 105, ["id", "city"]]
merged = orders.merge(lookup, on="id", how="left", indicator=True, validate="many_to_one")
unmatched = merged[merged["_merge"] == "left_only"]
totals = merged.groupby("id").amount.sum()
print(unmatched, totals, sep="\n")
assert unmatched.order_id.tolist() == [6]
assert totals.to_dict() == {101: 1200, 102: 800, 103: 600, 104: 900, 999: 400}
assert len(merged) == len(orders) and totals.sum() == orders.amount.sum()
