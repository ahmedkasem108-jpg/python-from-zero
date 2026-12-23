# -*- coding: utf-8 -*-
# أول مكتبة خارجية: requests
# قبل ما تشغّل: pip install requests

import requests

url = "https://api.github.com/users/octocat"
r = requests.get(url)

print(r.status_code)
print(r.json())
