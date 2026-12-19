# الدرس ١٤: القواميس dict
# القاموس يربط مفتاح بقيمة، وتقدر تسأل بالمفتاح بدل الرقم.

students = {
    "أحمد": 21,
    "سارة": 19,
}
print(students["أحمد"])

# القائمة بتعتمد على الترتيب، والقاموس بتسأل فيه بالاسم.
names = ["أحمد", "سارة"]
# أحمد رقم كام؟
print(students["أحمد"])

students["ليلى"] = 20          # إضافة مفتاح جديد
students["سارة"] = 20          # تغيير قيمة موجودة

# المفتاح غير الموجود يعمل KeyError، لذلك نخلي السطر ده مثالاً معلقاً:
# print(students["علي"])
print(students.get("علي", "مش موجود"))

for name, age in students.items():
    print(name, age)

students["أحمد"] = 22          # المفتاح الواحد يحتفظ بآخر قيمة
print(students["أحمد"])

classes = {}
for name, age in students.items():
    cls = "فصل أ" if age >= 21 else "فصل ب"
    classes.setdefault(cls, []).append(name)
print(classes)
