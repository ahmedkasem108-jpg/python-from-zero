import csv

# جهّز expenses.csv بنفس المجلد، بعناوين item,amount ومصروف واحد بكل سطر.
expenses = {}
with open("expenses.csv", newline="", encoding="utf-8-sig") as file:
    for row in csv.DictReader(file):
        item = row["item"].strip()
        amount = float(row["amount"])
        expenses[item] = expenses.get(item, 0) + amount

for item, amount in sorted(expenses.items(), key=lambda entry: entry[1], reverse=True)[:5]:
    print(f"{item}: {amount:.2f}")
