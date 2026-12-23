# -*- coding: utf-8 -*-
# مشروع صغير: نجيب بيانات من API، نفلترها، ونحفظها في ملف JSON

import json
import requests

API_URL = "https://api.github.com/users/octocat/repos"


def fetch():
    r = requests.get(API_URL)
    if r.status_code != 200:
        print("السيرفر رد:", r.status_code)
        return []
    try:
        data = r.json()
    except ValueError:
        print("الرد مش JSON")
        return []
    return data


def keep_big(items, limit=0):
    keep = []
    for u in items:
        size = u.get("size", 0)
        if size > limit:
            keep.append(u)
    return keep


def save(items, path="users.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)
    print("اتحفظ", len(items), "في", path)


def main():
    data = fetch()
    if not data:
        return
    keep = keep_big(data)
    for u in keep:
        print(u["name"], "-", u["size"])
    save(keep)


if __name__ == "__main__":
    main()
