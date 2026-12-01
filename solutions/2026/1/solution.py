from collections import Counter
from functools import reduce
from sys import argv


def __1__(lines):
    return reduce(lambda a, b: a * int(b[0]), Counter(lines).most_common(3), 1)


def __2__(lines):
    return reduce(lambda a, b: a * int(b[0]), Counter(lines).most_common()[-3:], 1)


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    lines = open(file).read().splitlines()
    return lines


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
