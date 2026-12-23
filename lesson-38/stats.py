def summary(rows):
    if not rows:
        return {"students": 0, "average": 0, "top": None}
    grades = [r["grade"] for r in rows]
    return {
        "students": len(grades),
        "average": round(sum(grades) / len(grades), 2),
        "top": max(grades),
    }
