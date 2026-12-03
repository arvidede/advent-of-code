from itertools import combinations
from sys import argv

TREE = "#"
GROUND = "."
X, Y = 0, 1
COLS, ROWS = None, None


def cols(grid):
    global COLS
    if COLS is not None:
        return COLS

    COLS = max(grid.keys(), key=lambda c: c[X])[X] + 1
    return COLS


def rows(grid):
    global ROWS
    if ROWS is not None:
        return ROWS

    ROWS = max(grid.keys(), key=lambda c: c[Y])[Y] + 1
    return ROWS


def square_space(position, grid):
    n_cols, n_rows = cols(grid), rows(grid)
    space = []
    x, y = position
    for i in min(range(1, n_cols - x), range(1, n_rows - y), key=len):
        top_right = x + i, y
        bottom_right = x + i, y + i
        bottom_left = x, y + i
        space.append((top_right, bottom_right, bottom_left))
    return space


def get_squares(position, grid, get_search_space):
    n_squares = 0

    if grid[position] == GROUND:
        return n_squares

    search_space = get_search_space(position, grid)

    for top_right, bottom_right, bottom_left in search_space:
        n_squares += 1 * (
            grid[top_right] == TREE
            and grid[bottom_left] == TREE
            and grid[bottom_right] == TREE
        )

    return n_squares


def __1__(grid):
    return sum(get_squares(p, grid, square_space) for p in grid.keys())


def __2__(grid):
    trees = set(c for c in grid if grid[c] == TREE)
    candidates = combinations(trees, 2)
    squares = set()

    for c1, c2 in candidates:
        dx = c2[X] - c1[X]
        dy = c2[Y] - c1[Y]
        c3 = (c1[X] - dy, c1[Y] + dx)
        c4 = (c2[X] - dy, c2[Y] + dx)

        if c3 in trees and c4 in trees:
            squares.add(frozenset((c1, c2, c3, c4)))

    return len(squares)


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    lines = open(file).read().splitlines()
    grid = {(x, y): cell for y, line in enumerate(lines) for x, cell in enumerate(line)}
    return grid


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
