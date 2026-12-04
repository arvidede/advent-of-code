import re
from functools import cache
from sys import argv

COLORS = ["r", "o", "y", "g", "b", "v"]
UNKNOWN = "?"


def ceil(a: int, b: int):
    return -(a // -b)


@cache
def eval_instruction_candidate(instruction: str, barcode: str):

    if instruction == UNKNOWN:
        return min(
            eval_instruction_candidate(color, barcode.replace(UNKNOWN, color, 1))
            for color in COLORS
        )

    instruction_set = instruction * ceil(len(barcode), len(instruction))
    if re.match(barcode.replace(UNKNOWN, "."), instruction_set):
        return len(instruction)

    candidate = barcode[len(instruction)]

    if candidate == UNKNOWN:
        return min(
            eval_instruction_candidate(
                f"{instruction}{color}", barcode.replace(UNKNOWN, color, 1)
            )
            for color in COLORS
        )

    return eval_instruction_candidate(f"{instruction}{candidate}", barcode)


def __1__(lines):
    instructions = 0
    for barcode in lines:
        if len(set(barcode)) == 1:
            instructions += 1
            continue

        instruction = barcode[0]
        instructions += eval_instruction_candidate(instruction, barcode)

    return instructions


def __2__(lines):
    # lol, that aged like milk. Starting over.
    # What if we, uhm, guess?
    # At least every nth character should be the same or a ?

    barcode = "".join(lines)

    for instruction_length in range(1, len(barcode)):
        if all(
            len(
                {
                    color
                    for color in barcode[instruction::instruction_length]
                    if color != UNKNOWN
                }
            )
            <= 1
            for instruction in range(instruction_length)
        ):
            return instruction_length

    return instruction_length


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    lines = open(file).read().splitlines()
    return lines


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
