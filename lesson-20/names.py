# -*- coding: utf-8 -*-
# برنامج صغير: نضيف أسماء ونعرضها، والأسماء بتتحفظ في ملف

import os

names = []
if os.path.exists("names.txt"):
    names = open("names.txt").read().split()


def add():
    global names
    name = input("الاسم: ").strip()
    if name:
        names.append(name)
        with open("names.txt", "a") as f:
            f.write(name + "\n")
        print("اتضاف:", name)


def show():
    if not names:
        print("مفيش أسماء لسه")
        return
    for i, name in enumerate(names, 1):
        print(i, name)


def main():
    print("1. ضيف اسم")
    print("2. اعرض الأسماء")
    try:
        choice = int(input("رقم: "))
    except ValueError:
        print("اكتب رقم من 1 أو 2")
        return
    if choice == 1:
        add()
    elif choice == 2:
        show()
    else:
        print("مفيش اختيار بالرقم ده")


if __name__ == "__main__":
    main()
