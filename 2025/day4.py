from aocd.models import Puzzle
from collections import defaultdict
from utils import neighbours, draw_map
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=4)

TEST = False
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

paper_map = dict()

for y, line in enumerate(lines):
    for x, char in enumerate(line):
        if char == '@':
            paper_map[(x, y)] = char

max_y = len(lines) - 1
max_x = len(lines[0]) - 1

draw_map(paper_map, max_x, max_y)

def get_forkables(m):
    forkables = []
    for x, y in paper_map.keys():
        neighbour_count = 0
        for px, py in neighbours(x, y, max_x, max_y):
            if (px, py) in paper_map:
                neighbour_count += 1
        if neighbour_count < 4:
            forkables.append((x, y))
    return forkables

print(f"Overall {len(get_forkables(paper_map))} rolls were forkable")

if not TEST:
    puzzle.answer_a = len(get_forkables(paper_map))

total_forkables = 0
while True:
    forkables = get_forkables(paper_map)
    print(f"Found {len(forkables)} forkable rolls")
    for f in forkables:
        del paper_map[f]
    total_forkables += len(forkables)
    if len(forkables) == 0:
        break

print(f"After repeating, {total_forkables} rolls were forkable")

if not TEST:
    puzzle.answer_b = total_forkables





