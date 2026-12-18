# الدرس ١٣: لعبة تخمين الرقم
# البرنامج يختار رقم من 1 لـ 10، وانت تخمّن.

import random

secret = random.randint(1, 10)

while True:
    guess = int(input("خمّن رقم من 1 لـ 10: "))

    if guess < secret:
        print("أكبر")
    elif guess > secret:
        print("أصغر")
    else:
        print("صح")
        break
