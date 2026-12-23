# -*- coding: utf-8 -*-
# نرتّب الطلبة من الأعلى درجة للأقل

grades = [("Sara", 90), ("Ali", 70), ("Mona", 80)]

sorted_grades = sorted(grades, key=lambda s: s[1], reverse=True)

for name, grade in sorted_grades:
    print(name, grade)
