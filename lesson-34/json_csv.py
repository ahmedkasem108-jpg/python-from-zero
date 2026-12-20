import json, csv

user = {"name": "أحمد", "age": 20}

text = json.dumps(user, ensure_ascii=False)
print(text)

user = json.loads(text)

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(user, f, ensure_ascii=False)

with open("data.json", encoding="utf-8") as f:
    user = json.load(f)
print(user)

with open("users.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["name", "age"])
    w.writerow(["أحمد", 20])

with open("users.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], row["age"])
