# -*- coding: utf-8 -*-
# المشروع على جهاز تاني: requirements و .gitignore

import os
import requests
from dotenv import load_dotenv

load_dotenv()

URL = os.environ.get("URL", "https://api.github.com/users/octocat")

r = requests.get(URL)
print(r.status_code)
print(r.json()["login"])
