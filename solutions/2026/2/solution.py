from sys import argv

DISTANCE_MAP = {
    "ro": 1,
    "ry": 2,
    "rg": 3,
    "rb": 4,
    "rv": 5,
    "oy": 1,
    "og": 2,
    "ob": 3,
    "ov": 4,
    "or": 5,
    "yg": 1,
    "yb": 2,
    "yv": 3,
    "yr": 4,
    "yo": 5,
    "gb": 1,
    "gv": 2,
    "gr": 3,
    "go": 4,
    "gy": 5,
    "bv": 1,
    "br": 2,
    "bo": 3,
    "by": 4,
    "bg": 5,
    "vr": 1,
    "vo": 2,
    "vy": 3,
    "vg": 4,
    "vb": 5,
    "rr": 6,
    "oo": 6,
    "yy": 6,
    "gg": 6,
    "bb": 6,
    "vv": 6,
}


def __1__(program):
    position = "r"
    distance = 0

    for instruction in program:
        distance += DISTANCE_MAP[f"{position}{instruction}"]
        position = instruction

    return distance


def __2__(program):
    position = "r"
    distance = 0

    while program:
        instruction_index, instruction = max(
            enumerate(program), key=lambda x: DISTANCE_MAP[f"{position}{x[1]}"]
        )
        distance += DISTANCE_MAP[f"{position}{instruction}"]
        position = instruction
        program = program[:instruction_index] + program[(instruction_index + 1) :]

    return distance


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    lines = open(file).read()
    return lines


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
