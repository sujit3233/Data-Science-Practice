"""AI-assisted revision. Reconcile inventory value across brands."""
from io import StringIO

import pandas as pd

# Synthetic snapshot from the previous exercise, reduced to relevant columns.
SAMPLE = """pid,brand,mrp,quantity
1,A,799,35
1,A,799,35
2,B,299,
3,A,2999,20
4,C,999,25
5,D,1999,9
6,C,1799,13
7,E,6999,6
8,F,3499,5
"""


def inventory_by_brand(products):
    """Count an identical snapshot row once. Report missing quantities separately."""
    unique = products.drop_duplicates()
    missing = unique.loc[unique["quantity"].isna(), "pid"].tolist()
    priced = unique.dropna(subset=["quantity"]).copy()
    priced["stock_value"] = priced["mrp"] * priced["quantity"]
    report = priced.groupby("brand", dropna=False).agg(
        units=("quantity", "sum"),
        value=("stock_value", "sum"),
    )
    return report.sort_values("value", ascending=False), missing


if __name__ == "__main__":
    products = pd.read_csv(StringIO(SAMPLE), dtype={"quantity": "Int64"})
    report, missing = inventory_by_brand(products)
    assert missing == [2]
    assert report.loc["A", "units"] == 55
    assert report.loc["A", "value"] == 87945
    assert report["value"].sum() == 213787

    # Zero is a known count. A missing brand must still contribute to the total.
    extra = pd.DataFrame({"brand": ["Z", None], "pid": [9, 10],
                          "mrp": [100, 50], "quantity": [0, 2]})
    check, skipped = inventory_by_brand(extra)
    assert skipped == [] and check.loc["Z", "units"] == 0
    assert check["value"].sum() == 100
    print(report)
    print("Total at MRP:", report["value"].sum())
    print("Missing quantity for product IDs:", missing)
