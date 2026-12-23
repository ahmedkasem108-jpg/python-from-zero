import csv


def read_grades(path):
    rows = []
    try:
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                rows.append({"name": row["name"], "grade": int(row["grade"])})
    except FileNotFoundError:
        print("الملف مش موجود:", path)
    except ValueError:
        print("فيه درجة مش رقم في الملف")
    return rows
