from aocd.models import Puzzle
from collections import defaultdict
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

def neighbours(x, y, max_x=None, max_y=None, min_x=0, min_y=0, include_diagonals=True):
    n = []
    for xd in [-1, 0, 1]:
        nx = x + xd
        if min_x is not None and nx < min_x:
            continue
        if max_x is not None and nx > max_x:
            continue
        for yd in [-1, 0, 1]:
            if xd == 0 and yd == 0:
                continue
            if not include_diagonals and (xd != 0 and yd != 0):
                continue
            ny = y + yd
            if min_y is not None and ny < min_y:
                continue
            if max_y is not None and ny > max_y:
                continue
            n.append((nx, ny))
    return n

def draw_map(m, max_x, max_y, min_x=0, min_y=0, print_now=True, default_char='.', log=None):
    lines = []
    for y in range(min_y, max_y+1, 1):
        chars = []
        for x in range(min_x, max_x+1, 1):
            chars.append(m.get((x, y), default_char))
        lines.append(''.join(chars))
        if log is not None:
            log.debug(lines[-1])
        if print_now:
            print(lines[-1])
    return lines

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





