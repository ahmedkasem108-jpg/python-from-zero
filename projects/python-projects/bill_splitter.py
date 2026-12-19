# اقسم الفاتورة بالتساوي، واحسب الزيادة اللي ترجع لكل شخص.
total = float(input("إجمالي الفاتورة: "))
people = int(input("عدد الناس: "))
if people < 1: raise ValueError("عدد الناس لازم يكون أكبر من صفر.")
share = total / people
print(f"نصيب كل واحد: {share:.2f}")
for person in range(1, people + 1):
    paid = float(input(f"دفع الشخص {person}: "))
    refund = max(0, paid - share)
    print(f"يرجع له {refund:.2f}")
