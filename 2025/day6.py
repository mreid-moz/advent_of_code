from aocd.models import Puzzle
from collections import defaultdict
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=6)

TEST = False
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

grid = [line.split() for line in lines]

def prod(nums):
    p = 1
    for n in nums:
        p *= n
    return p

grand_total = 0

for i in range(len(grid[0])):
    operator = grid[-1][i]
    nums = [ int(row[i]) for row in grid[:-1] ]
    if operator == '+':
        grand_total += sum(nums)
    elif operator == '*':
        grand_total += prod(nums)

print(f"grand total was {grand_total}")

if not TEST:
    puzzle.answer_a = grand_total

# part 2
max_len = max([len(line) for line in lines])
groups = []
current_group = []
for i in range(max_len, -1, -1):
    current_num = ""
    current_op = ""
    for line in lines[:-1]:
        if len(line) > i and line[i] != ' ':
            current_num += line[i]
    if len(lines[-1]) > i and lines[-1][i] != ' ':
        current_op = lines[-1][i]
    if current_num == "":
        if len(current_group) > 0:
            groups.append(current_group)
            current_group = []
    else:
        current_group.append(current_num)
        if current_op != "":
            current_group.append(current_op)
groups.append(current_group)

part2_total = 0
for g in groups:
    print(f"current group: {g}")
    operator = g[-1]
    nums = [int(n) for n in g[:-1]]
    if operator == '+':
        part2_total += sum(nums)
    elif operator == '*':
        part2_total += prod(nums)

print(f"part 2 total was {part2_total}")

if not TEST:
    puzzle.answer_b = part2_total
