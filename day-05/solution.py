import sys
input = sys.stdin.readline 
import re  

from collections import defaultdict, deque, Counter

sys.stdin = open(r"C:\Repos\Advent-of-code-2026\day-05\day5.txt", "r")
operations = sys.stdin.read().split()


def all_oper(message, change):
    m = re.fullmatch(r"\[(\d+)\]", message)
    if m:
        return int(str(change) + m.group(1))

    m = re.fullmatch(r"\[\*(\d+)\]", message)
    if m:
        return change * int(m.group(1))

    m = re.fullmatch(r"\[/(\d+)\]", message)
    if m:
        return change // int(m.group(1))

    m = re.fullmatch(r"\[(\d+)->(\d+)\]", message)
    if m:
        return int(str(change).replace(m.group(1), m.group(2)))

    if message == "[oct]":
        return int(format(change, "o"))

    if message == "[bksp]":
        s = str(change)[:-1]
        return int(s) if s else 0

    raise ValueError(f"Unknown button: {message}")

amount = defaultdict(int)

oper_len = len(operations)
numbs = 0
numb_index = []
for message in operations:
    change = 0
    change = all_oper(message, change)
    amount[change] += 1 #Whilst if i didnt have this are removed the if 0 check it would
    #computationally stay the same, realisticlly being put into practice here it saves alot of checks and overall time

for message in operations:
    c1 = 0
    c1 = all_oper(message, c1)
    if c1 == 0:
        continue
    for message2 in operations:
        c2 = all_oper(message2, c1)
        for message3 in operations:
            c3 = all_oper(message3, c2)
            amount[c3] += 1
print(sum(amount.keys()))

#Part 2






