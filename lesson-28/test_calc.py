# -*- coding: utf-8 -*-
# أول تيست: pytest test_calc.py

from calc import add, sub


def test_add():
    assert add(1, 2) == 3


def test_sub():
    assert sub(5, 2) == 3
