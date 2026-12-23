# -*- coding: utf-8 -*-
# ملف notes.txt: نكتب فيه، نقرا منه، ونضيف عليه

# 1) "w" بتفتح الملف للكتابة وتمسح اللي فيه
f = open("notes.txt", "w")
f.write("سطر أول\n")
f.close()

# 2) "r" للقراءة، وreadline بتقرا أول سطر بس
with open("notes.txt", "r") as f:
    print(f.readline())

# 3) "a" بتضيف في الآخر من غير ما تمسح حاجة
with open("notes.txt", "a") as f:
    f.write("سطر تاني\n")

# 4) نلف على الملف سطر سطر
with open("notes.txt") as f:
    for line in f:
        print(line.strip())

# 5) readlines بترجع كل السطور في لستة
with open("notes.txt") as f:
    lines = f.readlines()
print(lines)
