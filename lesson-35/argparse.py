import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--file', required=True, help='اسم الملف')
parser.add_argument('--lines', type=int, default=10, help='عدد السطور')
args = parser.parse_args()

print(args.file, args.lines)
