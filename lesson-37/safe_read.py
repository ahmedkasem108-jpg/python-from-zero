import csv

grades = []
try:
    with open("grades.csv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            grades.append(int(row["grade"]))
except FileNotFoundError:
    print("الملف grades.csv مش موجود")
except ValueError:
    print("فيه درجة مش رقم في الملف")
finally:
    print("خلصنا المحاولة")

print(grades)
