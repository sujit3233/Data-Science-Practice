"""Guided pandas practice. Run with Python, pandas and openpyxl."""
from io import BytesIO, StringIO

import pandas as pd

# 1. Series and custom labels
names = pd.Series(["jay", "ajay", "arun", "pavan", "sujay"], index=[10, 20, 30, 40, 50])
print(names)
assert names.loc[30] == names.iloc[2] == "arun"

# 2. Small illustrative files in memory. No personal records or disk writes.
csv = StringIO("""pid,pname,category,brand,mrp,quantity
1,Mouse,Electronics,A,799,35
1,Mouse,Electronics,A,799,35
2,Cable,Accessories,B,299,
3,Watch,Electronics,A,2999,20
4,T-shirt,Clothing,C,999,25
5,Saree,Clothing,D,1999,9
6,Hoodie,Clothing,C,1799,13
7,Chair,Furniture,E,6999,6
8,Bookshelf,Furniture,F,3499,5
""")
product_df = pd.read_csv(csv)
excel = BytesIO()
pd.DataFrame({
    "roll": range(1001, 1013),
    "name": [f"Student {i}" for i in range(1, 13)],
    "branch": ["North", "South"] * 6,
    "course": ["Analytics", "Python"] * 6,
    "fees": [45000, 25000] * 6,
    "paid fees": [30000, 25000] * 6,
}).to_excel(excel, index=False, engine="openpyxl")
excel.seek(0)
student_df = pd.read_excel(excel, engine="openpyxl")

# 3. Columns, row labels and positions
print(student_df["name"].head())
print(student_df[["name", "course", "fees"]].head())
print(student_df.loc[5], student_df.iloc[0])
print(student_df.loc[5:10, ["name", "fees"]])
print(student_df.iloc[0:5, [1, 4]])
assert len(student_df.loc[5:10]) == 6 and len(student_df.iloc[5:10]) == 5
student_df["remaining"] = student_df["fees"] - student_df["paid fees"]
assert student_df.loc[0, "remaining"] == 15000
print(student_df[["name", "remaining"]])

# 4. Inspect repeated brands, but remove only exact duplicates.
print(product_df.isna().sum(), product_df.duplicated().sum())
print(product_df[product_df.duplicated(subset=["brand"], keep=False)])
clean_data = product_df.dropna().drop_duplicates()
assert len(clean_data) == 7 and clean_data.iloc[1].name == 3
assert not clean_data.isna().any().any() and not clean_data.duplicated().any()

# 5. Single condition, AND and OR
expensive = clean_data["mrp"] > 1000
print(clean_data[expensive])
electronics = clean_data[(clean_data["category"] == "Electronics") & expensive]
print(electronics)
assert electronics["pname"].tolist() == ["Watch"]
selected = clean_data[
    (clean_data["category"] == "Clothing") | (clean_data["category"] == "Furniture")
]
print(selected)

# 6. Aggregation and stock at listed prices
print(clean_data["quantity"].sum())
print(clean_data["mrp"].agg(["sum", "max", "min", "mean"]))
print(clean_data.groupby("brand")["mrp"].sum())
units = selected.groupby("category")["quantity"].sum()
print(units)
assert units.to_dict() == {"Clothing": 47, "Furniture": 11}
print("Stock at MRP", (clean_data["mrp"] * clean_data["quantity"]).sum())
