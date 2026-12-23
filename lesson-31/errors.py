# -*- coding: utf-8 -*-
# الأخطاء: نقرا الرسالة، نمسكها، ونرفعها بنفسنا


def half(n):
    return 10 / n


print(half(2))

# من غير try البرنامج بيقع برسالة زي: ZeroDivisionError: division by zero
try:
    print(half(0))
except ZeroDivisionError:
    print("n is zero")


def check(n):
    if n == 0:
        raise ValueError("n must not be zero")
    return 10 / n


try:
    check(0)
except ValueError as e:
    print("الغلط:", e)
finally:
    print("done")
