import sys
input = sys.stdin.readline 
import math

from collections import defaultdict, deque, Counter

sys.stdin = open(r"C:\Repos\Advent-of-code-2026\day-08\day8.txt", "r")


def continue_seq(p, q, seed):
    temp_seq = seed[p:q]
    temp_seq = temp_seq[::-1]
    seed += temp_seq

    return seed

info = {}
for line in sys.stdin.read().splitlines():
    key, value = line.split(": ")
    info[key] = value
    print(value)

seed = info["Seed"]

p = 0 #iterator
q = 1

while len(seed) < int(info["Password start"]) + int(info["Password length"]):
    seed = continue_seq(p, q, seed)
    p += 1
    q = 1 + (p * 2)

start = int(info["Password start"]) - 1 
length = int(info["Password length"])

print(seed[start:start+length])


#Part 2------------

def char_at(i):
    seed_len = len(info["Seed"])
    if i < seed_len:
        return info["Seed"][i]                     # its one of the original letters

    p = (math.isqrt(8 * (i - seed_len) + 1) - 1) // 2   # which step added position i
    offset = i - (seed_len + p * (p + 1) // 2)          # how far into that steps letters
    return char_at(2 * p - offset)                 # the letter it was copied from


starts = int(info["Password start"]) - 1 + 100000000000000

password = ""
for k in range(length):
    password += char_at(starts + k)

print(password)