# -*- coding: utf-8 -*-
# نفس البرنامج بس try/except بتمسك الغلط بدل ما يقع

try:
    age = int(input("السن: "))
    print(10 / age)
except ValueError:
    print("ده مش رقم")

# ملف مش موجود؟ غلط تاني مختلف
try:
    f = open("notes.txt")
except FileNotFoundError:
    print("الملف مش موجود")

# finally بيتنفذ في كل الحالات، حتى لو حصل غلط
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("سطر\n")

try:
    f = open("notes.txt", encoding="utf-8")
    print(f.readline())
finally:
    f.close()
