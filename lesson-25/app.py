# -*- coding: utf-8 -*-
# نقرا من API: الحالة، والشكل اللي راجع، والمفتاح السري

import os
import requests

API_URL = "https://api.github.com/users/octocat"

r = requests.get(API_URL)

if r.status_code != 200:
    print("السيرفر رد:", r.status_code)
else:
    data = r.json()
    print(data["name"] if "name" in data else data["login"])
    print(data)

# المفتاح السري بيتقرا من المتغيرات، مش مكتوب في الكود
API_KEY = os.environ.get("KEY")
if API_KEY is None:
    print("مفيش مفتاح في KEY")
