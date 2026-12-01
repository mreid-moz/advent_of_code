from aocd.models import Puzzle
from collections import defaultdict
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2026, day=1)

TEST = False
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

counts=defaultdict(int)

for line in lines:
    counts[line] += 1

ordered = sorted(counts.items(), key=lambda x: x[1])

counts = [int(o[0]) for o in ordered]

prod = counts[-3]*counts[-2]*counts[-1]
print(f"Tops: {ordered[-3:]}, prod={prod}")

if not TEST:
    puzzle.answer_a = prod


least_common = counts[0]*counts[1]*counts[2]

print(f"Least common: {ordered[0:3]}, prod={least_common}")

if not TEST:
    puzzle.answer_b = least_common
