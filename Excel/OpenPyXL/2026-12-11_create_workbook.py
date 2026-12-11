"""Classroom reference: create and rename a worksheet, append rows and save."""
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

# Use a scratch directory; save replaces an existing file of this name.
wb.save("created.xlsx")
wb.close()
