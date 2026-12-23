# -*- coding: utf-8 -*-
# البرنامج ده بيقرا الدرجات ويكتب التقرير في ملف

grades = [70, 90, 80]

with open("report.txt", "w", encoding="utf-8") as f:
    f.write("تقرير الدرجات\n")
    f.write("عدد الطلبة: " + str(len(grades)) + "\n")
    f.write("المتوسط: " + str(sum(grades) / len(grades)) + "\n")
    f.write("أعلى درجة: " + str(max(grades)) + "\n")
