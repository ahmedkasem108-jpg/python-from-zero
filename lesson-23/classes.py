# -*- coding: utf-8 -*-
# وراثة: كلاس بياخد كل حاجة من كلاس تاني ويغيّر اللي هو عايزه


class Player:
    def __init__(self, name, score=0):
        self.name = name
        self.score = score

    def show(self):
        print(self.name, self.score)

    def add_score(self, n):
        self.score += n


class Admin(Player):
    def __init__(self, name, role):
        super().__init__(name)
        self.role = role

    def show(self):
        print("أدمن:", self.name, self.role)


class Order(Player):
    def __init__(self, name, item):
        super().__init__(name)
        self.item = item

    def show(self):
        print(self.name, "طلب", self.item)


a1 = Admin("Ali", "moderator")
a1.show()
a1.add_score(5)
a1.show()

o1 = Order("Nour", "قهوة")
o1.show()
