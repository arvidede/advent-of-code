from collections import defaultdict
from sys import argv

# I should really start using complex numbers for this
X, Y = 0, 1


def get_between(node_a, node_b):
    x = (node_a[X] + node_b[X]) // 2
    y = (node_a[Y] + node_b[Y]) // 2
    return [x, y]


def build_grid(lines):
    known = defaultdict(list)
    relative = defaultdict(list)
    between = defaultdict(list)

    for line in lines:
        if "is at" in line:
            node, location = line.split(" is at ")
            known[node] = eval(location)
            continue

        if "is between" in line:
            node, between_nodes = line.split(" is between ")
            between[node].append(between_nodes.split(" and "))
            continue

        node, relative_to = line.split(" is ")
        offset, relative_node = relative_to.split(" from ")
        relative[node].append((relative_node, eval(offset)))

    changed = True
    while changed:
        changed = False

        for node in relative:
            if node in known:
                continue
            for relative_node, offset in relative[node].copy():
                if relative_node not in known:
                    continue

                known[node] = [
                    known[relative_node][X] + offset[X],
                    known[relative_node][Y] + offset[Y],
                ]
                changed = True

        for node in between:
            if node in known:
                continue
            for node_a, node_b in between[node].copy():
                if node_a not in known or node_b not in known:
                    continue

                known[node] = get_between(known[node_a], known[node_b])
                changed = True

    return known


def __1__(lines):
    grid = build_grid(lines)
    return grid["SHOVEL"]


import numpy as np
import pandas as pd


def __2__(lines):
    # It seems there are a lot of overlapping nodes. What appears to be dead ends
    # are in fact a continuous graph when considering the node under another label.
    # Overlapping nodes either have identical relative distance to another node, or lie between
    # the same set of nodes.

    # This will be a horrible set of linear equations and I'm not building a solver, so numpy unfortunately.
    X, y = [], []

    for line in lines:
        if "is at" in line:
            node, location = line.split(" is at ")
            X.append({node: 1})
            y.append(eval(location))
            continue

        if "is between" in line:
            node, between_nodes = line.split(" is between ")
            a, b = between_nodes.split(" and ")
            X.append({node: 2, a: -1, b: -1})
            y.append((0, 0))
            continue

        node, relative_to = line.split(" is ")
        offset, relative_node = relative_to.split(" from ")
        X.append(
            {
                node: 1,
                relative_node: -1,
            }
        )
        y.append(eval(offset))

    df = pd.DataFrame(X).fillna(0)

    # Doesn't work, so I assume there is not a solution for all nodes
    # return np.linalg.solve(df, y)

    lstsq = np.linalg.lstsq(df, y)

    return lstsq[0][df.columns.to_list().index("X")]


def parse_input():
    file = argv[2] if len(argv) > 2 else "data.txt"
    lines = open(file).read().splitlines()
    return lines


def main():
    print({"1": __1__, "2": __2__}[argv[1]](parse_input()))


main()
