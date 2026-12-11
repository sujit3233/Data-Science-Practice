# 11 December 2026 — CSV revision and Excel practical

Classroom and chat-based AI-assisted reference notes. Student names and IDs are synthetic for the public repository. These are not independently verified solutions. Coverage is limited to the session screenshots and discussion received so far.

## 1. CSV file handling (revision)

- `import csv`: standard library, no installation required.
- `open(path, "r")`: read; `open(path, "a")`: append.
- `csv.reader(f)`: rows as lists of strings.
- `csv.DictReader(f)`: rows as dictionaries using the header.
- `csv.writer(f)` and `writerow([...])`: append one record.
- Reopen the file or use `f.seek(0)` before reading again; the first iteration exhausts the file. Use `newline=""` when opening CSV files.

[Runnable reference script](../Python/CSV-Handling/2026-12-11_csv_practice.py).

## 2. Excel file handling with openpyxl

Install: `python -m pip install openpyxl`.

| Method / property | Purpose |
| --- | --- |
| load_workbook() | Open an existing workbook |
| wb.sheetnames | List worksheet names |
| wb.active | Access active worksheet |
| wb["admission_records"] | Select a worksheet by name |
| for i in sheet | Iterate over rows of cell objects |
| cell.value | Access actual cell data |
| iter_rows(min_row=2, values_only=True) | Read values and skip the header |
| append() | Add one row |
| save() | Persist changes |
| Workbook() | Create a new workbook |
| ws.title | Rename a worksheet |

### Q1. Open the file and read its cell objects.

```python
import openpyxl
wb = openpyxl.load_workbook("student_records.xlsx")
sheet = wb.active
for i in sheet:
    print(i)
```

Each row is a tuple of cell objects. To obtain values use a nested loop with `j.value`, or `sheet.iter_rows(values_only=True)`.

### Q2. Read student records, append one and save.

```python
from openpyxl import load_workbook
wb = load_workbook("student_records.xlsx")
print(wb.sheetnames)
print(wb.active)
ad_record = wb["admission_records"]
all_records = ad_record.iter_rows(min_row=2, values_only=True)
for i in all_records:
    print(i)
ad_record.append([103, "Student 03", "Data Analytics", 40000, 10000])
wb.save("student_records.xlsx")
```

The classroom example uses a five-column sheet named admission_records. The separate four-column chat practice file requires a matching row and sheet name. The reference script saves to a separate output file rather than overwriting the input.

[Read and append script](../Excel/OpenPyXL/2026-12-11_read_append_workbook.py).

### Q3. Create a new workbook, rename the sheet and insert records.

```python
from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.title = "student_records"
print(wb.active)
print(wb.sheetnames)
srecord = wb["student_records"]
srecord.append(["reg", "name", "marks"])
srecord.append([1, "Student 01", 89])
srecord.append([2, "Student 02", 78])
srecord.append([3, "Student 03", 67])
srecord.append([4, "Student 04", 63])
srecord.append([5, "Student 05", 80])
srecord.append([6, "Student 06", 93])
wb.save("created.xlsx")
```

The classroom code used strings for registration numbers and marks. Integers are used here for easier numeric calculations. [Create workbook script](../Excel/OpenPyXL/2026-12-11_create_workbook.py).

## Additional interview revision (AI-assisted)

1. What is the difference between Workbook() and load_workbook()? The former creates a workbook; the latter opens an existing file.
2. What is the difference between wb.active and wb.sheetnames? Active returns a worksheet; sheetnames returns a list of names.
3. What does values_only=True do? Returns cell values rather than cell objects.
4. Why min_row=2? To skip the header.
5. What is the difference between csv.reader and DictReader? Lists versus dictionaries.
6. Why call save()? Workbook changes are in memory until persisted.
7. Does append prevent duplicate IDs? No; validate separately if needed.

## Session status

Covered: CSV revision, opening and reading Excel files, worksheet selection, appending records, saving, creating a workbook, renaming the default worksheet. Additional worksheet creation was mentioned but no implementation screenshot received. Deletion and updating are not documented as completed in the supplied session images.

Scripts are reference examples, not a claim of independent completion or execution.
