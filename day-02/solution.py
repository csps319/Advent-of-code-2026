#Part 1
import sys
input = sys.stdin.readline

from collections import defaultdict

sys.stdin = open(r"C:...", "r")

travel = sys.stdin.readline()
#print(travel)

pattern = "roygbv"

indexes = defaultdict(int)

for i in range(len(pattern)):
    indexes[pattern[i]] = i

start_pos = 0
distance = 0
for letter in travel:
    if start_pos >= indexes[letter]: #so the current position is ahead so need to go back
        distance += (6 - start_pos) + (indexes[letter] - 0)
    else:
        distance += indexes[letter] - start_pos
    start_pos = indexes[letter]
print(distance)

#--------------------------------------------
#Part 2

sys.stdin = open(r"C:...", "r")

travel = sys.stdin.readline()
#print(travel)

pattern = "roygbv"

freqs = defaultdict(int)
for letter in travel:
    freqs[letter] += 1

start_pos = 0
distance = 0

for letter in travel:
    decrease = 0 
    while decrease < 6: #When it reaches 6, all other colors have been exhausted
        if freqs[pattern[(start_pos - decrease)]] > 0:
            freqs[pattern[(start_pos - decrease)]] -= 1
            distance += 6-decrease
            start_pos = (start_pos - decrease)
            break
        else:
            decrease +=1

print(distance)