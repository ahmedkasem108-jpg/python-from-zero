# الدرس ١٣: لعبة تخمين الرقم
#
# البرنامج يختار رقم من 1 لـ 10، وإنت تخمّن.
# هيفضل يسألك لحد ما تخمّن الرقم الصح.

import random

secret = random.randint(1, 10)

while True:
    guess = int(input("خمّن رقم من 1 لـ 10: "))

    if guess < secret:
        print("كبّر")
    elif guess > secret:
        print("صغّر")
    else:
        print("صح")
        break
