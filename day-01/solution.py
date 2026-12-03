import sys
from collections import defaultdict


#Part 1

sys.stdin = open(r"C:...", "r")

lines = sys.stdin.readlines()

counts = defaultdict(int)

for travel in lines:
    counts[int(travel.strip())] += 1


sorted_ids = sorted(counts.items(), key=lambda x: x[1], reverse=True)

part1 = 1

for i in range(3):
    part1 *= sorted_ids[i][0]

print(part1)

#---------------------------------------------------------

# Part 2
sorted_ids = sorted(counts.items(), key=lambda x: x[1]) # just remove the reverse=True from part 1

part2 = 1

for i in range(3):
    part2 *= sorted_ids[i][0]

print(part2)
