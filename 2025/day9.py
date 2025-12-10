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

# don't use flood fill. recursion level is too deep.
def flood(target_map, perimeter_map, x, y, max_x, max_y, min_x=0, min_y=0, level=0):
    # if level % 1000 == 0:
    #     logging.debug(f"Flood recursion level: {level} ({x},{y})")
    if len(target_map) % 100000 == 0:
        logging.debug(f"Target map has {len(target_map)} items: l={level} ({x},{y})")

    if level > 8000:
        return

    for nx, ny in neighbours(x, y, max_x, max_y, min_x, min_y):
        # logging.debug(f"Considering ({nx},{ny})")
        if (nx, ny) not in target_map and (nx, ny) not in perimeter_map:
            # logging.debug(f"Flooding ({nx},{ny})")
            target_map[(nx, ny)] = '#'
            flood(target_map, perimeter_map, nx, ny, max_x, max_y, min_x, min_y, level + 1)

# don't fill rectangles either, there's too much to track.
def fill(target_map, perimeter_map):
    min_x = None
    max_x = 0
    min_y = None
    max_y = 0
    for (x, y), c in perimeter_map.items():
        if min_x is None or x < min_x:
            min_x = x
        if min_y is None or y < min_y:
            min_y = y
        max_x = max(x, max_x)
        max_y = max(y, max_y)

    for y in range(min_y, max_y+1):
        inside = False
        if y % 100 == 0:
            print(f"On line {y}")
        for x in range(min_x - 1, max_x + 1):
            if (x-1, y) in perimeter_map and not (x, y) in perimeter_map:
                inside = not inside
            if inside:
                target_map[(x,y)] = 'X'

# def check_rg(p1, p2, grid):
#     x1, y1 = p1
#     x2, y2 = p2
#     for x in range(min(x1, x2)+1, max(x1, x2)):
#         for y in range(min(y1, y2)+1, max(y1, y2)):
#             if (x, y) not in grid:
#                 return False
#     return True

CACHE = dict()

def check_rg(p1, p2, grid):
    global CACHE
    x1, y1 = p1
    x2, y2 = p2
    for x in range(min(x1, x2)+1, max(x1, x2)):
        print(f"Checking col {x}")
        for y in range(min(y1, y2)+1, max(y1, y2)):
            # print(f"Checking {x},{y}")
            if not check_inside((x, y), grid):
                return False
        # if y1 == y2:
        #     # print(f"Setting cache for {x},{y1} to true")
        #     CACHE[(x, y1)] = True
    return True

def check_inside(p, grid, min_x=0):
    global CACHE
    if p in CACHE:
        # print(f"hit cache for {p}")
        return CACHE[p]

    if p in grid:
        CACHE[p] = True
        return True
    inside = False
    y = p[1]
    for x in range(min_x - 1, p[0]+1):
        if (x, y) in CACHE:
            # print(f"hit cache for {x},{y}")
            return CACHE[(x,y)]
        if (x-1, y) in grid and not (x, y) in grid:
            inside = not inside
        # print(f"Setting cache for {x},{y} to {inside}")
        CACHE[(x,y)] = inside

    CACHE[p] = inside
    return inside

def point_inside(p, borders):
    x, y = p
    if y not in borders:
        logging.debug(f"Didn't have any cached borders for y={y}")
        return False

    border_count = 0
    for b in borders[y]:
        if b < x:
            border_count += 1
        elif b == x:
            # it was on the border. count it?
            logging.debug(f"{p} was on a border.")
            return True
        else:
            break
    logging.debug(f"{p} border count was {border_count}")
    return border_count % 2 == 1

def rectangle_inside(p1, p2, borders, point_inside_cache):
    x1, y1 = p1
    x2, y2 = p2

    cache_hits = 0

    # Just need to check the edges, if they're all inside, we're good.
    # (x1,y1)  (x2,y1)
    # (x1,y2)  (x2,y2)
    # horizontals:
    for x in range(min(x1, x2), max(x1, x2)+1):
        for y in [y1,y2]:
            # logging.debug(f"Checking {x},{y}")
            if (x,y) in point_inside_cache:
                # logging.debug(f"Cache hit for {x},{y}")
                if not point_inside_cache[(x,y)]:
                    return False
            else:
                inside = point_inside((x,y), borders)
                point_inside_cache[(x,y)] = inside
                if not inside:
                    return False
    # Verticals:
    for x in [x1, x2]:
        for y in range(min(y1,y2), max(y1,y2)+1):
            # logging.debug(f"Checking {x},{y}")
            if (x,y) in point_inside_cache:
                # logging.debug(f"Cache hit for {x},{y}")
                if not point_inside_cache[(x,y)]:
                    return False
            else:
                inside = point_inside((x,y), borders)
                point_inside_cache[(x,y)] = inside
                if not inside:
                    return False
    return True

def point_inside2(p, r1, r2):
    (x, y) = p
    (x1, y1) = r1
    (x2, y2) = r2

    if x > min(x1, x2) and x < max(x1, x2):
        if y > min(y1, y2) and y < max(y1, y2):
            return True
    return False

def rectangle_inside2(p1, p2, border):
    # if no border points are inside the rectangle, it's good.
    for p in border:
        if point_inside2(p, p1, p2):
            return False
    return True


split_lines = [ line.split(',') for line in lines ]
tiles = [ (int(a), int(b)) for a, b in split_lines ]

biggest = 0
for i, t1 in enumerate(tiles[:-1]):
    for t2 in tiles[i+1:]:
        size = rect_size(t1, t2)
        if size > biggest:
            biggest = size

print(f"Part 1: Largest rect: {biggest}")

if not TEST:
    puzzle.answer_a = biggest

grid = dict()
borders = dict()
max_x = 0
max_y = 0
for x, y in tiles:
    print(f"{x},{y}")
    grid[(x,y)] = 'R'
    max_x = max(max_x, x)
    max_y = max(max_y, y)

# draw_map(grid, max_x, max_y)
print("---")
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

# logging.info(f"Computing border list: {len(grid)}")
# bcount = 0
# for (x, y), c in grid.items():
#     bcount += 1
#     if bcount % 10000 == 0:
#         logging.info(f"Processed {bcount} borders")
#     if y not in borders:
#         borders[y] = []
#     borders[y] = sorted(borders[y] + [x])
#     # borders[y].append(x)
#     # logging.debug(f"Borders[{y}] = {borders[y]}")
# logging.info("Done computing border list")

# test_grid = dict()
# for x in range(0, max_x+1):
#     for y in range(0,max_y+1):
#         test_grid[(x,y)] = 'o'
#         if check_inside((x, y), grid):
#             test_grid[(x,y)] = 'i'

# draw_map(test_grid, max_x, max_y)
# print("---")

# infill = dict()

# # flood_x = 4
# # flood_y = 4
# # if not TEST:
# #     # flood_x = 97934
# #     # flood_y = 50023
# #     flood_x, flood_y = (95790,48408)

# # flood(infill, grid, flood_x, flood_y, max_x, max_y)
# print("Filling map")
# fill(infill, grid)
# print("Done filling map, transferring to grid")
# for k, v in infill.items():
#     grid[k] = 'G'
# # draw_map(grid, max_x, max_y)

# print("Finding rectangle")
# biggest = 0
# for i, t1 in enumerate(tiles[:-1]):
#     for t2 in tiles[i+1:]:
#         # print(f"checking {t1} <-> {t2}")
#         if check_rg(t1, t2, grid):
#             print(f"good: {t1} <-> {t2}")
#             size = rect_size(t1, t2)
#             if size > biggest:
#                 biggest = size
#         else:
#             print(f"bad: {t1} <-> {t2}")


# print("Finding rectangle")
# biggest = 0
# for i, t1 in enumerate(tiles[:-1]):
#     for t2 in tiles[i+1:]:
#         print(f"checking {t1} <-> {t2}")
#         if check_rg(t1, t2, grid):
#             print(f"good: {t1} <-> {t2}")
#             size = rect_size(t1, t2)
#             if size > biggest:
#                 biggest = size
#             print(f"Biggest so far: {biggest}")
#         else:
#             print(f"bad: {t1} <-> {t2}")


# for p in [(5,4), (5,5), (9,2)]:
#     logging.debug(f"{p} inside? {point_inside(p, borders)}")

# for p in [(0,0), (2,2), (3,6)]:
#     logging.debug(f"{p} inside? {point_inside(p, borders)}")


print("Finding rectangle")
# pcache = dict()

# biggest = 0
# if not TEST:
#     # from an earlier guess :(
#     # biggest = 32756049
#     biggest = 231949683
# num_tiles = len(tiles)

# for p, a, b in [((9,5),(7,1),(11,7))]:
#     print(f"{p} inside ({a} <> {b})? {point_inside2(p, a, b)}")

rectangles = []
for i, t1 in enumerate(tiles[:-1]):
    for t2 in tiles[i+1:]:
        rectangles.append((t1, t2))

# Check the largest rectangles first
sorted_rectangles = reversed(sorted(rectangles, key=lambda x: rect_size(x[0], x[1])))
border_list = [k for k in grid.keys()]
size = 0
for (t1, t2) in sorted_rectangles:
    size = rect_size(t1, t2)
    print(f"checking {t1} <-> {t2} (size {size})")
    if rectangle_inside2(t1, t2, border_list):
        print(f"good: {t1} <-> {t2}")
        break
    # else:
    #     print(f"bad: {t1} <-> {t2}")

print(f"Part 2: Largest rect: {size}")


# if not TEST:
#     puzzle.answer_b = biggest
