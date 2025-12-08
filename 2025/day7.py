from aocd.models import Puzzle
from collections import defaultdict
from utils import draw_map
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=7)

TEST = True
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

grid = dict()
start = (0,0)
max_x = len(lines[0])
max_y = len(lines)
for y, line in enumerate(lines):
    for x, c in enumerate(line):
        if c != '.':
            grid[(x, y)] = c
        if c == 'S':
            start = (x, y)

draw_map(grid, max_x, max_y)

split_count = 0
for y in range(start[1]+1, max_y+1):
    print(f"Processing row {y}")
    for x in range(max_x):
        if (x, y-1) in grid and (x, y) not in grid:
            c = grid[(x, y-1)]
            if c == '^' and (x, y-2) in grid and grid[(x, y-2)] == '|':
                grid[(x-1, y)] = '|'
                grid[(x+1, y)] = '|'
                print(f"Split at {x},{y}")
                split_count += 1
            elif c == '|' or c == 'S':
                grid[(x, y)] = '|'
    draw_map(grid, max_x, max_y)

print(f"Beam split {split_count} times")
if not TEST:
    puzzle.answer_a = split_count
