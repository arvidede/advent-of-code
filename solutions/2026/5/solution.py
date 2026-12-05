from itertools import product
from math import inf
from sys import argv


def press_button(value: str, button: str, max_len: int):

    if button.startswith("/"):
        return str(int(value) // int(button.removeprefix("/")))

    elif button.startswith("*"):
        candidate = str(int(value) * int(button.removeprefix("*")))

        if len(candidate) <= max_len:
            return candidate

    elif button == "oct":
        candidate = oct(int(value)).removeprefix("0o")

        if len(candidate) <= max_len:
            return candidate

    elif button == "bksp":
        if len(value) == 1:
            return "0"
        else:
            return value[:-1]

    elif "->" in button:
        return value.replace(*button.split("->"))

    else:
        candidate = f"{value}{button}".removeprefix("0")

        if len(candidate) <= max_len:
            return candidate

    return value


def __1__(buttons: list[str], n=3, max_len=inf):
    combinations = [c for r in range(n + 1) for c in product(buttons, repeat=r)]
    values = set()

    for sequence in combinations:
        value = "0"
        for button in sequence:
            value = press_button(value, button, max_len)
        values.add(int(value))

    return sum(values)


def is_integer(button: str):
    try:
        int(button)
        return True
    except:
        return False


def __2__(buttons):
    # Aight, I keep running into the same trap.
    # Got to stop with the brute-force, but ape strong.
    # Anyway, this is a triangular sum, so the upper limit should be n * (n + 1) / 2.
    # However, I'm not clever enough to figure out the arithmetics for all reachable numbers.
    # If we were to think of all possible numbers between 1 and the upper limit as visitable nodes,
    # we could start with all integer nodes as "visited", apply each operation to all visited nodes
    # and repeat until no operation increases the set of visited nodes.

    max_len = 4
    visited = {button for button in buttons if is_integer(button)}
    prev_visited = set()

    while len(visited) != len(prev_visited):
        prev_visited = visited.copy()

        for node in visited.copy():
            for button in buttons:
                visited.add(press_button(node, button, max_len))

    return sum(int(node) for node in visited)


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    buttons = (
        open(file)
        .read()
        .replace("\n", "")
        .strip()
        .replace("[", "")
        .replace("]", "")
        .split(" ")
    )

    return buttons


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
