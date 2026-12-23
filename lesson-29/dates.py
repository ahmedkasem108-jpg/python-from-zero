# -*- coding: utf-8 -*-
# التواريخ والوقت: datetime و date و strftime و strptime

from datetime import datetime, date, timedelta

today = date.today()
print(today)

now = datetime.now()
print(now)

# نص بتاريخ مخصص
start = datetime(2026, 12, 10)
end = datetime(2026, 12, 20)
print(end - start)

# نطبع التاريخ بالشكل اللي إحنا عايزينه
d = datetime(2026, 12, 20)
print(d.strftime("%d/%m/%Y"))

# والعكس: من نص لتاريخ
s = datetime.strptime("20/12/2026", "%d/%m/%Y")
print(s)

# حساب بسيط
print(today + timedelta(days=10))
