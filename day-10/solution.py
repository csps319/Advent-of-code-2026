import sys
input = sys.stdin.readline 
import math

from collections import defaultdict, deque, Counter

sys.stdin = open(r"C:\Repos\Advent-of-code-2026\day-10\day10.txt", "r")


def bfs(start, grid):
    # steps from start to every tile it can reach
    dist = {start: 0}
    queue = deque([start])

    while queue:
        r, c = queue.popleft()
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))

    return dist


def best_match(robots, shelter_dist):
    # cheapest way to give every robot its own shelter
    # best[mask] = cheapest cost so far, mask = which shelters are already taken
    best = {0: 0}

    for robot in robots:
        new_best = {}
        for mask in best:
            for i in range(len(shelter_dist)):
                if mask & (1 << i):
                    continue #shelter already taken
                if robot not in shelter_dist[i]:
                    continue #can't reach this shelter
                new_mask = mask | (1 << i)
                cost = best[mask] + shelter_dist[i][robot]
                if new_mask not in new_best or cost < new_best[new_mask]:
                    new_best[new_mask] = cost
        best = new_best

    return min(best.values())


moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

regions = sys.stdin.read().strip().split("\n\n")
answer = 1

for region in regions:
    grid = region.splitlines()
    robots = []
    shelters = []

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == "@":
                robots.append((r, c))
            elif grid[r][c] == "S":
                shelters.append((r, c))

    shelter_dist = []
    for s in shelters:
        shelter_dist.append(bfs(s, grid))

    steps = best_match(robots, shelter_dist)
    print(steps)
    answer *= steps

print(answer)

#Part 2-------