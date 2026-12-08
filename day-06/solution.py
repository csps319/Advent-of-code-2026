import sys
input = sys.stdin.readline        # faster than the default input() for large inputs

from collections import defaultdict, deque, Counter


sys.stdin = open(r"C:\Repos\Advent-of-code-2026\day-06\day6.txt", "r")
input = sys.stdin.readline   

data = [list(map(int, l.replace('-', ',').split(','))) for l in sys.stdin.read().split()]

length = len(data)

tracking = defaultdict(list)
amount_of_values = defaultdict(int)


def counting(amount_of_values):
    amount_of_conn = 0
    for node, connections in amount_of_values.items():
        if connections > 3:
            amount_of_conn += 1
        if amount_of_conn > 1:
            return True
    return False


for i in range(length):
    constant = data[i][0]
    for j in range(1, len(data[i]), 1):
        tracking[constant].append(data[i][j])
        amount_of_values[constant] += 1
        tracking[data[i][j]].append(constant)
        amount_of_values[data[i][j]] += 1


# save copies for part 2 before part 1 deletes things
full_tracking = defaultdict(list)
for node in tracking:
    full_tracking[node] = list(tracking[node])
full_amount = defaultdict(int)
for node in amount_of_values:
    full_amount[node] = amount_of_values[node]


# ---------------- part 1 ----------------
while(counting(amount_of_values)):
    outer = []
    for node in list(amount_of_values.keys()):
        if (amount_of_values[node] < 4):
            outer.append(node)

    for node in outer:
        for j in tracking[node]:
            if node in tracking[j]:
                tracking[j].remove(node)
                amount_of_values[j] -= 1
    for node in outer:
        del tracking[node]
        del amount_of_values[node]

for node, values in amount_of_values.items():
    if values == 4:
        print(node)


# ---------------- part 2 ----------------
placed = {}

# start at a corner (only 2 connections)
corner = None
for node, values in full_amount.items():
    if values == 2:
        corner = node
        break

placed[corner] = (0, 0)
top_row = [corner]

# walk along the top edge
current = full_tracking[corner][0]
while True:
    placed[current] = (0, len(top_row))
    top_row.append(current)
    if full_amount[current] == 2:      # reached the other corner
        break
    for j in full_tracking[current]:
        if j not in placed and full_amount[j] < 4:
            current = j
            break

size = len(top_row)
grid = [top_row]

# every other row: the light below is the only unplaced neighbour of the light above
for r in range(1, size):
    row = []
    for c in range(size):
        above = grid[r - 1][c]
        for j in full_tracking[above]:
            if j not in placed:
                placed[j] = (r, c)
                row.append(j)
                break
    grid.append(row)


coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
target = 2026


def convert(dr, dc, swap, sx, sy):
    if swap:
        return (sx * dc, sy * dr)
    return (sx * dr, sy * dc)


for swap in (False, True):
    for sx in (1, -1):
        for sy in (1, -1):
            works = True
            for light in (2, 3):
                dr = placed[light][0] - placed[1][0]
                dc = placed[light][1] - placed[1][1]
                dx, dy = convert(dr, dc, swap, sx, sy)
                if (coords[1][0] + dx, coords[1][1] + dy) != coords[light]:
                    works = False
            if works:
                dr = placed[target][0] - placed[1][0]
                dc = placed[target][1] - placed[1][1]
                dx, dy = convert(dr, dc, swap, sx, sy)
                print(f"{coords[1][0] + dx},{coords[1][1] + dy}")