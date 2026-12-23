# -*- coding: utf-8 -*-
# دوال: print مش زي return، والقيم الافتراضية، والفخ الشهير


def greet():
    print("أهلاً")


def greet2():
    return "أهلاً"


def total(price):
    return price * 2
    print("مش هتشتغل")  # أي سطر بعد return مش بيتنفذ


def greet_name(name="صديقي"):
    return "أهلاً " + name


def order(item, qty=1):
    return item * qty


def add(name, items=[]):  # الغلط الشهير: اللستة الافتراضية بتتعمل مرة واحدة بس
    items.append(name)
    return items


def price(qty, unit=50):
    return qty * unit


print(greet())          # None، لأن الدالة بتطبع مش بترجع
print(greet2())         # أهلاً
print(total(100))       # 200
print(greet_name())     # أهلاً صديقي
print(order(qty=3, item="قهوة"))
print(add("Sara"))
print(add("Ali"))       # هتلاقي Sara لسه جواها
print(price(2) + 10)
