"""Retail Sales EDA | Pandas | 30 December 2026

Run python3 practice.py for a synthetic CSV with 30 orders (IDs 1 to 30).
The notebook used retail_sales_eda_dataset.csv with 1,212 rows and 15 columns.
All sample outputs below refer to the synthetic CSV.
"""

from io import StringIO

# STEP 1 - LOAD AND PREVIEW THE DATA

# Q1. What does pd mean?
# It is the alias used to call pandas functions such as pd.read_csv.
import pandas as pd


def load_sales(source):
    """Q2. What does df store, and why specify parse_dates for Order_Date?
    df refers to the DataFrame returned by read_csv. With valid ISO dates,
    parse_dates reads Order_Date as datetime values for date calculations.
    Sample input: Order_ID,Order_Date followed by 1,2026-12-01
    Expected first date: 2026-12-01 00:00:00
    """
    df = pd.read_csv(source, parse_dates=["Order_Date"])
    return df


def preview(df):
    # Q3. How do you display the first 20 rows?
    # Call head on the DataFrame. Expected order IDs: 1 through 20.
    print(df.head(20))

    # Q4. How do you display the last 15 rows? Expected IDs: 16 through 30.
    print(df.tail(15))

    # Q5. How do you get the first 10 rows if the DataFrame has another name?
    # Use that variable as the receiver. Expected IDs: 1 through 10.
    sales = df
    print(sales.head(10))


# STEP 2 - INSPECT THE DATAFRAME

def inspect_sales(df):
    # Q1. What does shape return? Does it need parentheses?
    # It is an attribute containing (rows, columns).
    print(df.shape)  # (30, 2)

    # Q2. How many rows are there, including rows with missing values?
    # count() counts non-missing entries per column. Use the first dimension.
    print(df.shape[0])  # 30

    # Q3. How do you get the column count?
    print(df.shape[1])  # 2

    # Q4. How do you get the column names as a Python list?
    print(df.columns.tolist())  # ['Order_ID', 'Order_Date']

    # Q5. How do you inspect each column's data type?
    # Read dtypes on the DataFrame. Expect integer IDs and datetime dates.
    print(df.dtypes)

    # Q6. How do you display the last 25 rows? Expected IDs: 6 through 30.
    print(df.tail(25))


if __name__ == "__main__":
    rows = "".join(f"{i},2026-12-{i:02d}\n" for i in range(1, 31))
    sample = StringIO("Order_ID,Order_Date\n" + rows)
    df = load_sales(sample)
    preview(df)
    inspect_sales(df)
