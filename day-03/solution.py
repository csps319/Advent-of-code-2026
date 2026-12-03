import sys
input = sys.stdin.readline        # faster than the default input() for large inputs

from collections import defaultdict, deque, Counter


#part 1

sys.stdin = open(r"C:\Repos\Advent-of-code-2026\day-03\day3.txt", "r")

square = [list(line.strip()) for line in sys.stdin.readlines() if line.strip()]
#print(square)

positions = defaultdict(int)

length = len(square[0])
#print(length)

squares = 0
for row in range(length):
    for col in range(length):
        if square[row][col] == "#":
            positions[(row,col)] = 1#represents true
#print(positions)
for position in list(positions.keys()):
    row = position[0]
    col = position[1]
    for i in range(length):
        if positions.get((row, col + i + 1), 0) == 1 and positions.get((row + i + 1, col + i + 1), 0) == 1 and positions.get((row + i + 1, col), 0) == 1:
            squares += 1

print(squares)

#------------------------------------------------------------------

#Part 2
positions_list = list(positions.keys())

squares_p2 = 0

for first_position in range(len(positions_list)):
    for second_position in range(first_position + 1, len(positions_list)):
        row1, col1 = positions_list[first_position]
        row2, col2 = positions_list[second_position]
        difference = (row1 - row2, col1 - col2)

       
        if positions.get((row1 - difference[1], col1 + difference[0]), 0) == 1 and positions.get((row2 - difference[1], col2 + difference[0]), 0) == 1:
            squares_p2 += 1
        
        if positions.get((row1 + difference[1], col1 - difference[0]), 0) == 1 and positions.get((row2 + difference[1], col2 - difference[0]), 0) == 1:
            squares_p2 += 1

print(squares_p2 // 4)