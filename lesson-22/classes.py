# -*- coding: utf-8 -*-
# كلاس: الشكل الأولي، والميثود، والقيمة اللي جواه


class Player:
    def __init__(self, name, score=0):
        self.name = name
        self.score = score

    def show(self):
        print(self.name, self.score)

    def add_score(self, n):
        self.score += n


p1 = Player("Sara", 10)
p2 = Player("Ali")
p1.show()
p2.show()

p1.add_score(5)
p1.show()

names = ["Nour", "Mona"]
players = [Player(n) for n in names]
players[0].show()
players[1].show()
