from collections import defaultdict
from sys import argv


def bfs(grid, start, end):
    visited = set([start])
    queue = [(start, 0)]

    while queue:
        node, distance = queue.pop(0)

        if node == end:
            return distance

        for neighbor in grid[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))


def __1__(grid):
    # For all lights with four connections, find the one with the same
    # distance to all corners

    corners = [light for light in grid if len(grid[light]) == 2]
    inner_lights = [light for light in grid if len(grid[light]) == 4]

    for light in inner_lights:
        if len(set(bfs(grid, light, corner) for corner in corners)) == 1:
            return light

    return corners


def __2__(grid):
    start = "2026"
    d1 = bfs(grid, start, "1")  # 47,30
    d2 = bfs(grid, start, "2")  # 29,59
    d3 = bfs(grid, start, "3")  # 56,35

    print(d1, d2, d3)

    # abs(x - 47) + abs(y - 30) = d1 = 38
    # abs(x - 29) + abs(y - 59) = d2 = 9
    # abs(x - 56) + abs(y - 35) = d3 = 42

    # x >= 47, y >= 59
    # x - 47 + y - 30 = 38 <=> x = 115 - y
    # Nope

    # x >= 47, 59 >= y > 30
    # x - 29 + 59 - y = 145 - 2y = 9 <=> y = 68
    # Nope

    # x >= 47, y < 30
    # x - 47 + 30 - y = 38 <=> x = 55 + y
    # x - 29 + 59 - y = 85 != 9
    # Nope

    # x < 29, y >= 59
    # 47 - x + y - 30 = 38 <=> x = y - 21
    # Nope

    # 29 < x <= 47, 35 < y <= 59
    # 47 - x + y - 30 = 38 <=> x = y - 21
    # x - 29 + 59 - y = y - 21 - 29 + 59 - y = 9, aight
    # 56 - x + y - 35 = 56 + 21 - y + y - 35 = 42, aight
    # => y = x + 21, 29 < x <= 38, oh no

    # 30,51 nope
    # 31,52 nope
    # 32,53 nope
    # 33,54 nope
    # 34,55 bingo, that was easy


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    lines = open(file).read().splitlines()

    grid = defaultdict(set)

    for line in lines:
        light, connections = line.split("-")
        connections = connections.split(",")

        grid[light].update(connections)

        for connection in connections:
            grid[connection].add(light)

    return grid


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
