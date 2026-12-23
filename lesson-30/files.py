# -*- coding: utf-8 -*-
# قراءة وكتابة ملفات: open وwith وpathlib

from pathlib import Path

with open("names.txt", "w", encoding="utf-8") as f:
    f.write("Ahmed\nSara\n")

f = open("names.txt", encoding="utf-8")
print(f.read().split())
f.close()

with open("names.txt", encoding="utf-8") as f:
    names = f.read().split()
print(names)

with open("names.txt", "a", encoding="utf-8") as f:
    f.write("Nour\n")

p = Path("out.txt")
print(p.exists())
p.write_text("مرحبا", encoding="utf-8")
print(p.exists(), p.read_text(encoding="utf-8"))
