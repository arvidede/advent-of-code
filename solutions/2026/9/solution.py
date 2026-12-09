from collections import defaultdict
from sys import argv

OBSTRUCTION = "#"
DAMAGED = "."
VERTICAL = "|"
HORISONTAL = "-"
DOWN_RIGHT = "F"
DOWN_LEFT = "7"
UP_RIGHT = "L"
UP_LEFT = "J"

DIR_MAP = {"DOWN": "UP", "UP": "DOWN", "LEFT": "RIGHT", "RIGHT": "LEFT"}
DIR_SHAPE_MAP = {
    "LEFT": {HORISONTAL, UP_LEFT, DOWN_LEFT},
    "RIGHT": {HORISONTAL, UP_RIGHT, DOWN_RIGHT},
    "UP": {VERTICAL, UP_RIGHT, UP_LEFT},
    "DOWN": {VERTICAL, DOWN_RIGHT, DOWN_LEFT},
}

TIME_MAP = {
    VERTICAL: 2,
    HORISONTAL: 3,
    DOWN_RIGHT: 5,
    DOWN_LEFT: 7,
    UP_RIGHT: 11,
    UP_LEFT: 13,
}


class Cell:
    def __init__(self, value: str, coord: tuple[int, int]):
        self.x = coord[0]
        self.y = coord[1]
        self.value = value
        self.neighbors: dict[str, Cell] = {
            "UP": None,
            "DOWN": None,
            "LEFT": None,
            "RIGHT": None,
        }

    def add_neighbor(self, dir, neighbor):
        if self.neighbors[dir] is None:
            self.neighbors[dir] = neighbor
            neighbor.add_neighbor(DIR_MAP[dir], self)

    def time(self):
        if self.value == DAMAGED or self.value == OBSTRUCTION:
            return 0

        return TIME_MAP[self.value] * (1 + 1000 * self.x + self.y)

    def can_connect(self, dir):
        if self.value == OBSTRUCTION:
            return False

        neighbor_dir = DIR_MAP[dir]

        if neighbor_dir == "LEFT":
            return self.value in {HORISONTAL, UP_LEFT, DOWN_LEFT}

        if neighbor_dir == "RIGHT":
            return self.value in {HORISONTAL, UP_RIGHT, DOWN_RIGHT}

        if neighbor_dir == "UP":
            return self.value in {VERTICAL, UP_LEFT, UP_RIGHT}

        if neighbor_dir == "DOWN":
            return self.value in {VERTICAL, DOWN_LEFT, DOWN_RIGHT}

        return False

    def get_possible_dirs(self):
        neighbors = [n for n in self.neighbors if self.neighbors[n]]
        connected = [n for n in neighbors if self.neighbors[n].can_connect(n)]

        # this should really never happen, but
        if len(connected) == 2:
            if all(n in {"LEFT", "RIGHT"} for n in connected):
                return {HORISONTAL}

            if all(n in {"UP", "DOWN"} for n in connected):
                return {VERTICAL}

            if all(n in {"UP", "LEFT"} for n in connected):
                return {UP_LEFT}

            if all(n in {"UP", "RIGHT"} for n in connected):
                return {UP_RIGHT}

            if all(n in {"DOWN", "LEFT"} for n in connected):
                return {DOWN_LEFT}

            if all(n in {"DOWN", "RIGHT"} for n in connected):
                return {DOWN_RIGHT}

        if len(connected) == 1:
            return DIR_SHAPE_MAP[connected.pop()]

        return {
            dir
            for n in neighbors
            if self.neighbors[n].is_damaged()
            for dir in DIR_SHAPE_MAP[n]
        }

    def is_obstruction(self):
        return self.value == OBSTRUCTION

    def is_damaged(self):
        return self.value == DAMAGED

    def deduce(self):
        if self.value != DAMAGED:
            return False

        neighbors = self.neighbors

        connections = {"UP", "DOWN", "LEFT", "RIGHT"}

        if neighbors["UP"] == None or neighbors["UP"].is_obstruction():
            connections.remove("UP")

        if neighbors["DOWN"] == None or neighbors["DOWN"].is_obstruction():
            connections.remove("DOWN")

        if neighbors["LEFT"] == None or neighbors["LEFT"].is_obstruction():
            connections.remove("LEFT")

        if neighbors["RIGHT"] == None or neighbors["RIGHT"].is_obstruction():
            connections.remove("RIGHT")

        for n in connections.copy():
            if (
                neighbors[n]
                and not neighbors[n].can_connect(n)
                and not neighbors[n].is_damaged()
            ):
                connections.remove(n)

        can_connect = [
            n for n in neighbors if neighbors[n] and neighbors[n].can_connect(n)
        ]

        if len(can_connect) == 2:
            connections = set(can_connect)

        if len(connections) != 2:
            return False

        if "UP" in connections and "LEFT" in connections:
            self.value = UP_LEFT
            return True

        if "UP" in connections and "DOWN" in connections:
            self.value = VERTICAL
            return True

        if "UP" in connections and "RIGHT" in connections:
            self.value = UP_RIGHT
            return True

        if "LEFT" in connections and "RIGHT" in connections:
            self.value = HORISONTAL
            return True

        if "DOWN" in connections and "RIGHT" in connections:
            self.value = DOWN_RIGHT
            return True

        if "DOWN" in connections and "LEFT" in connections:
            self.value = DOWN_LEFT
            return True

    def __str__(self):
        return self.value


def __1__(grid: dict[str, Cell]):
    changed = True
    while changed:
        changed = any(cell.deduce() for cell in grid.values())

    return sum(cell.time() for cell in grid.values())


def paint(grid: dict[str, Cell]):
    cols = max(c.x for c in grid.values()) + 1
    rows = max(c.y for c in grid.values()) + 1

    temp_grid = [["" for _ in range(cols)] for _ in range(rows)]

    for c in grid.values():
        temp_grid[c.y][c.x] = c.value

    for row in temp_grid:
        print("".join(row))


def __2__(grid: dict[str, Cell]):
    changed = True

    while changed:
        changed = any(cell.deduce() for cell in grid.values())

    damaged = [cell for cell in grid.values() if cell.is_damaged()]

    print(len(damaged))

    paint(grid)
    return sum(cell.time() for cell in grid.values())


def parse_grid(lines):
    grid = defaultdict(None)

    for y, line in enumerate(lines):
        for x, value in enumerate(line):
            cell = Cell(value, (x, y))
            grid[(x, y)] = cell

            if y > 0:
                cell.add_neighbor("UP", grid[(x, y - 1)])

            if x > 0:
                cell.add_neighbor("LEFT", grid[(x - 1, y)])
    return grid


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    lines = open(file).read().splitlines()
    return parse_grid(lines)


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
