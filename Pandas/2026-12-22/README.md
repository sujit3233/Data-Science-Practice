# Pandas lecture · 22 December 2026

[Lecture notes in English and Roman Marathi](Pandas_Lecture_Notes.pdf) · [Guided Python examples](practice.py)

Run from this folder with Python 3 in a virtual environment.

```bash
python -m pip install pandas openpyxl
python practice.py
```

The script creates a small CSV and Excel workbook in memory. The PDF shows the classroom dataset, so full totals differ.

1. Compare a custom Series label with its position.
2. Read CSV and Excel data, then select columns and rows.
3. Calculate remaining fees and check slice endpoints.
4. Inspect missing values and repeated brands before removing exact duplicates.
5. Filter products using AND and OR.
6. Group stock by category and compare the sum of listed prices with inventory value.

The example checks 47 clothing units and 11 furniture units. For independent practice, calculate stock value by brand and check that the sum matches the overall sample value of 213,787.
