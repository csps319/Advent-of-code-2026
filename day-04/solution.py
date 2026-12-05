import sys
input = sys.stdin.readline        # faster than the default input() for large inputs

from collections import defaultdict, deque, Counter


#part 1

sys.stdin = open(r"C:\Repos\Advent-of-code-2026\day-04\day4.txt", "r")

barcode = [list(line.strip()) for line in sys.stdin.readlines() if line.strip()]

barcode_length = len(barcode)

total = 0

for i in range(barcode_length):
    code = barcode[i]

    # try pattern length 1, 2, 3, ... until one works
    for p in range(1, len(code) + 1):
        pattern = [None] * p      # the letter each slot needs
        sure = True
        g = 0                     # which slot the current position belongs to

        for l in range(len(code)):
            if code[l] != "?":
                if pattern[g] is None:
                    pattern[g] = code[l]        # first letter for this slot
                elif pattern[g] != code[l]:
                    sure = False                # clash, so this length fails
                    break
            g += 1
            if g == p:                          # finished one copy of the pattern
                g = 0

        if sure:
            total += p            # first length that works is the answer
            break                 # don't try longer lengths

print(total)

#Part 2

# barcode = ["".join(line.strip() for line in sys.stdin.readlines() if line.strip())] 
# change this from barcode