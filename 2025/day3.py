from aocd.models import Puzzle
from collections import defaultdict
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=3)

TEST = False
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

def joltage(nums):
    first = max(nums[:-1])
    f_idx = nums.index(first)
    second = max(nums[f_idx+1:])
    return int(f"{first}{second}")

def joltage2(nums):
    maxes = []
    mis = []
    l = len(nums) - 1
    for i in range(12):
        start = 0
        if mis:
            start = mis[-1] + 1
        remaining = 12 - i
        end = -remaining + 1
        if end == 0:
            current_slice = nums[start:]
        else:
            current_slice = nums[start:end]
        h = max(current_slice)
        hi = nums.index(h, start)
        # print(f"Looking in {nums} from s={start} to e={end} {current_slice}: Found {h} at {hi}")
        maxes.append(h)
        mis.append(hi)
    return int("".join(maxes))

total = 0
total2 = 0

for line in lines:
    total += joltage(line)
    j2 = joltage2(line)
    print(f"{line} -> {j2}")
    total2 += j2

print(f"Total: {total}. J2: {total2}")
if not TEST:
    puzzle.answer_a = total
    puzzle.answer_b = total2
