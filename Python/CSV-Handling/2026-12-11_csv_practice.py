"""Classroom reference: CSV revision. Uses synthetic data in a local file."""
import csv
from pathlib import Path

path = Path("student_records.csv")
if not path.exists():
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Student_ID", "Student_Name", "Course", "Fees"])
        writer.writerow([101, "Student 01", "Data Science", 30000])

# Read rows as lists
with path.open("r", newline="", encoding="utf-8") as f:
    for i in csv.reader(f):
        print(i)

# Reopen the file to read from the beginning as dictionaries
with path.open("r", newline="", encoding="utf-8") as f:
    for i in csv.DictReader(f):
        print(i)

# Append a record. Running again appends another row.
with path.open("a", newline="", encoding="utf-8") as f:
    wobj = csv.writer(f)
    wobj.writerow([105, "Student 05", "Machine Learning", 23000])
