"""Retail Sales EDA revision | Pandas | 31 December 2026

Run python3 practice.py to check the shape and categorical output predictions.
"""

import pandas as pd


# DATAFRAME DIMENSIONS

def shape_quiz():
    """Q1. If df.shape is (8500, 45), what do df.shape[0] and df.shape[1] give?
    The first element counts rows and the second counts columns.
    """
    df = pd.DataFrame(index=range(8500), columns=range(45))
    print(df.shape[0])  # 8500
    print(df.shape[1])  # 45


# CATEGORICAL STATISTICS

def fruit_quiz():
    """Q2. Predict count, unique, top and freq for the six fruits below.
    There are six entries and three distinct fruits. Apple appears most often,
    so it is the top value and its three occurrences give the frequency.
    """
    fruits = pd.Series(["Apple", "Mango", "Apple", "Banana", "Apple", "Mango"])
    summary = fruits.describe()
    print(summary.to_dict())  # {'count': 6, 'unique': 3, 'top': 'Apple', 'freq': 3}


def missing_value_quiz():
    """Q3. Does the summary stay the same for the list below with one None?
    Only count changes, from 6 to 5. Pandas skips the missing entry.
    All three fruits are still present and Apple still occurs three times.
    """
    fruits = pd.Series(["Apple", "Mango", "Apple", None, "Banana", "Apple"])
    summary = fruits.describe()
    print(summary.to_dict())  # {'count': 5, 'unique': 3, 'top': 'Apple', 'freq': 3}


if __name__ == "__main__":
    for exercise in (shape_quiz, fruit_quiz, missing_value_quiz):
        print(exercise.__doc__)
        exercise()
