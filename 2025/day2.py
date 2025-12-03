from aocd.models import Puzzle
from collections import defaultdict
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=2)

TEST = False
if TEST:
    ranges = puzzle.examples[0].input_data.split(',')
else:
    ranges = puzzle.input_data.split(',')

total = 0

# for r in ranges:
#     a, b = r.split('-')
#     an, bn = int(a), int(b)
#     if len(a) <= 1:
#         half = 1
#     else:
#         half = int(a[0:len(a)//2])
#     print(f"Range: {a} to {b}. Checking {half}")
#     whole = int(f"{half}{half}")
#     while whole <= bn:
#         if whole >= an:
#             print(f"Found one: {whole}")
#             total += whole
#         half += 1
#         whole = int(f"{half}{half}")

# print(f"Total: {total}")
# if not TEST:
#     puzzle.answer_a = total
#     # Total: 19386344304 too low

# part 2

total = 0
def is_repeater(n):
    ns = str(n)
    # if len(set(ns)) == 1:
    #     return True
    for i in range(len(ns) // 2):
        # print(f"Checking {n} for patterns of length {i+1}")
        multiplier = len(ns) // (i+1)
        chunk = ns[0:i+1]
        if chunk * multiplier == ns:
            print(f"{ns} = {chunk} * {multiplier}")
            return True
    return False

for r in ranges:
    a, b = r.split('-')
    an, bn = int(a), int(b)
    current = an
    while current <= bn:
        if is_repeater(current):
            total += current
        current += 1

print(f"Total: {total}")
if not TEST:
    puzzle.answer_b = total
