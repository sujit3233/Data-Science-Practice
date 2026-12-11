"""Classroom reference: open, access, read, append and save Excel data."""
from pathlib import Path
from openpyxl import Workbook, load_workbook

path = Path("student_records.xlsx")
# Create a compatible synthetic practice workbook if none exists.
if not path.exists():
    wb = Workbook()
    ws = wb.active
    ws.title = "admission_records"
    ws.append(["reg", "name", "course", "total_fees", "paid_fees"])
    ws.append([101, "Student 01", "Data Science", 30000, 15000])
    ws.append([102, "Student 02", "Python", 15000, 5000])
    wb.save(path)
    wb.close()

wb = load_workbook(path)
print(wb.sheetnames)
print(wb.active)

# Display cell objects, then actual values.
sheet = wb.active
for i in sheet:
    print(i)
for i in sheet:
    for j in i:
        print(j.value, end=" ")
    print()

# Access a specific sheet if available; otherwise use the active sheet.
ad_record = wb["admission_records"] if "admission_records" in wb.sheetnames else wb.active
all_records = ad_record.iter_rows(min_row=2, values_only=True)
for i in all_records:
    print(i)

# Match the classroom five-column workbook or the four-column practice file.
if ad_record.max_column == 5:
    ad_record.append([103, "Student 03", "Data Analytics", 40000, 10000])
elif ad_record.max_column == 4:
    ad_record.append([103, "Student 03", "Data Analytics", 40000])
else:
    raise ValueError("Expected a four- or five-column practice sheet")

# Save to a separate copy to protect the original.
wb.save("student_records_updated.xlsx")
wb.close()
