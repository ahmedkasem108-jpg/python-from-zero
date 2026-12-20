import csv, json

grades = []
with open("grades.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        grades.append(int(row["grade"]))

avg = round(sum(grades) / len(grades), 2)
report = {"students": len(grades), "average": avg, "top": max(grades)}

with open("report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False)

print(report)
