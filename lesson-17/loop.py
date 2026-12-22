# الدرس ١٧: اللف على البيانات في بايثون
# نلف على القاموس ونطلع المفاتيح والقيم من غير ما نكرر الكود.

students = {"أحمد": 21, "سارة": 19}

# items() بترجع المفتاح والقيمة مع بعض في كل لفة.
for name, age in students.items():
    print(name, age)

# من غير items()، اللفة على القاموس بتديك المفاتيح.
# نستخدم المفتاح عشان نجيب القيمة من القاموس.
for name in students:
    print(name, students[name])

# المفاتيح لوحدها، والقيم لوحدها.
print(students.keys())
print(students.values())

# نقدر نلف على مجموعة كمان، لكن ترتيب عناصرها مش مضمون.
for name in set(students):
    print(name)

# القاموس بيتجاب بالمفتاح، مش برقم المكان زي القائمة.
# السطر ده يسبب KeyError لأن المفتاح 0 مش موجود:
try:
    print(students[0])
except KeyError as error:
    print(f"KeyError: {error}")
