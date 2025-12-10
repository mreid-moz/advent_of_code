from aocd.models import Puzzle
from collections import defaultdict
from utils import draw_map, neighbours
import logging
import re
import sys

sys.setrecursionlimit(9000)

logging.basicConfig(level=logging.INFO)

puzzle = Puzzle(year=2025, day=9)

TEST = False
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

def rect_size(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return (abs(x2-x1)+1) * (abs(y2-y1)+1)

def point_inside(p, r1, r2):
    (x, y) = p
    (x1, y1) = r1
    (x2, y2) = r2

    if x > min(x1, x2) and x < max(x1, x2):
        if y > min(y1, y2) and y < max(y1, y2):
            return True
    return False

def rectangle_inside(p1, p2, border):
    # if no border points are inside the rectangle, it's good.
    for p in border:
        if point_inside(p, p1, p2):
            return False
    return True

split_lines = [ line.split(',') for line in lines ]
tiles = [ (int(a), int(b)) for a, b in split_lines ]

rectangles = []
for i, t1 in enumerate(tiles[:-1]):
    for t2 in tiles[i+1:]:
        rectangles.append((t1, t2))

# Check the largest rectangles first
sorted_rectangles = reversed(sorted(rectangles, key=lambda x: rect_size(x[0], x[1])))

for (b1, b2) in sorted_rectangles:
    biggest = rect_size(b1, b2)
    print(f"Part 1: Largest rect: {biggest}")
    if not TEST:
        puzzle.answer_a = biggest
    break


grid = dict()
max_x = 0
max_y = 0
for x, y in tiles:
    print(f"{x},{y}")
    grid[(x,y)] = 'R'
    max_x = max(max_x, x)
    max_y = max(max_y, y)

current_idx = 0
current_tile = tiles[current_idx]
for next_tile in tiles[1:] + [tiles[0]]:
    x1, y1 = current_tile
    x2, y2 = next_tile
    for xr in range(min(x1,x2)+1, max(x1, x2)):
        grid[xr,y1] = 'G'
        grid[xr,y2] = 'G'
    for yr in range(min(y1,y2)+1, max(y1, y2)):
        grid[x1, yr] = 'G'
        grid[x2, yr] = 'G'
    current_tile = next_tile

if TEST:
    draw_map(grid, max_x, max_y)
    print("---")

print("Part 2: Finding inner rectangle")

border_list = [k for k in grid.keys()]
size = 0
for (t1, t2) in sorted_rectangles:
    size = rect_size(t1, t2)
    print(f"checking {t1} <-> {t2} (size {size})")
    if rectangle_inside(t1, t2, border_list):
        print(f"good: {t1} <-> {t2}")
        break
    # else:
    #     print(f"bad: {t1} <-> {t2}")

print(f"Part 2: Largest rect: {size}")

if not TEST:
    puzzle.answer_b = size
