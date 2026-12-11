import sys
input = sys.stdin.readline 
import math

from collections import defaultdict, deque, Counter

sys.stdin = open(r"C:\Repos\Advent-of-code-2026\day-09\day9.txt", "r")


def find_options(r, c, grid):
    options = []

    for shape in shapes:
        works = True

        for d in moves:
            nr = r + moves[d][0]
            nc = c + moves[d][1]

            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                nb = grid[nr][nc]
            else:
                nb = "#" #edge counts as a wall

            if nb == "#":
                if d in shapes[shape]:
                    works = False
            elif nb != ".":
                if (d in shapes[shape]) != (opposite[d] in shapes[nb]):
                    works = False

        if works:
            options.append(shape)

    return options


shapes = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
moves = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
opposite = {"U": "D", "D": "U", "L": "R", "R": "L"}

grid = []
total = 0

for r, line in enumerate(sys.stdin.read().splitlines()):
    grid.append(list(line))
    for c in range(len(line)):
        if line[c] in cost:
            total += cost[line[c]] * (1 + r + 1000 * c) 

changed = True

while changed:
    changed = False

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == ".":
                options = find_options(r, c, grid)

                if len(options) == 1:
                    grid[r][c] = options[0]
                    total += cost[options[0]] * (1 + r + 1000 * c) 
                    changed = True

print(total)