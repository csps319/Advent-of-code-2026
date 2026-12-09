import sys
input = sys.stdin.readline 
import re  

from collections import defaultdict, deque, Counter

sys.stdin = open(r"C:\Repos\Advent-of-code-2026\day-07\day7.txt", "r")
coords = sys.stdin.readlines()

#Ai was used to write the regex
AT      = re.compile(r'^\s*(\w+)\s+is\s+at\s+(-?\d+)\s*,\s*(-?\d+)\s*$')
OFFSET  = re.compile(r'^\s*(\w+)\s+is\s+([+-]?\d+)\s*,\s*([+-]?\d+)\s+from\s+(\w+)\s*$')
BETWEEN = re.compile(r'^\s*(\w+)\s+is\s+between\s+(\w+)\s+and\s+(\w+)\s*$')


def classify(line):
    m = AT.match(line)
    if m:
        return ("at", *m.groups())

    m = OFFSET.match(line)
    if m:
        return ("offset", *m.groups())

    m = BETWEEN.match(line)
    if m:
        return ("between", *m.groups())

    return None

def resolve(name):
    entry = points[name]
    kind = entry[0]

    if kind == "at":
        #coordinates given 
        return (int(entry[1]), int(entry[2]))

    if kind == "offset":
        dx, dy, ref = entry[1], entry[2], entry[3]
        rx, ry = resolve(ref)                 # find the reference point first
        return (rx + int(dx), ry + int(dy))

    if kind == "between":
        p, q = entry[1], entry[2]
        px, py = resolve(p)
        qx, qy = resolve(q)
        return ((px + qx) / 2, (py + qy) / 2)  # midpoint

points = defaultdict(tuple)

for line in coords:
    result = classify(line)
    if result is None:
        continue                      

    kind = result[0]
    name = result[1]

    if kind == "at":
        x, y = result[2], result[3]
        points[name] = ("at", x, y)

    elif kind == "offset":
        dx, dy, ref = result[2], result[3], result[4]
        points[name] = ("offset", dx, dy, ref)

    elif kind == "between":
        p, q = result[2], result[3]
        points[name] = ("between", p, q)

print(resolve("SHOVEL"))

#Part 2---------------------
