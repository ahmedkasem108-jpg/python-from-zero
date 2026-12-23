# -*- coding: utf-8 -*-
# نقرا الدرجات من ملف ونرتّبها

import csv

with open("grades.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

students = []
for r in rows:
    students.append((r["name"], int(r["grade"])))

sorted_students = sorted(students, key=lambda s: s[1], reverse=True)

for name, grade in sorted_students:
    print(name, grade)
