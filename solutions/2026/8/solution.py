import math
import re
from sys import argv


def __1__(options):
    seed, password_start, password_length = options
    required_length = password_start + password_length
    password = seed
    n = 0

    while len(password) < required_length:
        password = password + password[n : 2 * n + 1][::-1]
        n += 1

    return password[password_start - 1 : password_start + password_length - 1]


def nth(n: int):
    return math.ceil((math.sqrt(1 + 8 * n) - 1) / 2)


def get_character_position(seed, i):
    while i > len(seed):
        # which step
        n = nth(i - len(seed))

        # full length of string after step n
        nth_password_length = int(n * (n + 1) / 2) + len(seed)

        # map current position i in the reversed block to its source position n + k
        # i = nth_password_length - k <=> k = nth_password_length - i
        # source position = n + k => n + nth_password_length - i
        i = n + nth_password_length - i

    return seed[i - 1]


def __2__(options):
    # Triangular numbers again?
    # Given n = k(k+1)/2 => k = (sqrt(1+8n)-1)/2
    seed, password_start, password_length = options
    n = password_start + 10**14

    return "".join(
        get_character_position(seed, i) for i in range(n, n + password_length)
    )


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    line = open(file).read()

    return (
        re.search("Seed: (\w+)", line)[1],
        int(re.search("Password start: (\d+)", line)[1]),
        int(re.search("Password length: (\d+)", line)[1]),
    )


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
