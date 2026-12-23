# -*- coding: utf-8 -*-
import argparse

from reader import read_grades
from stats import summary

parser = argparse.ArgumentParser()
parser.add_argument("--file", required=True, help="اسم ملف الدرجات")
args = parser.parse_args()

rows = read_grades(args.file)

if rows:
    print(summary(rows))
