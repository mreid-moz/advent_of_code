from aocd.models import Puzzle
from collections import defaultdict
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=5)

TEST = False
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

middle = lines.index('')

ranges = lines[0:middle]
split_ranges = [s.split('-') for s in ranges]
split_ranges = [(int(a), int(b)) for a, b in split_ranges]

ingredients = [int(l) for l in lines[middle+1:]]

def check_fresh(v, ranges):
    for lo, hi in ranges:
        if v >= lo and v <= hi:
            return True
    return False

fresh_count = 0

for ingredient in ingredients:
    if check_fresh(ingredient, split_ranges):
        fresh_count += 1

print(f"out of {len(ingredients)}, {fresh_count} were fresh")
if not TEST:
    puzzle.answer_a = fresh_count

# Part 2
def get_non_overlapping(ranges):
    non_overlapping = []
    for i in range(len(ranges) - 1):
        a, b = ranges[i]
        move_count = 0
        for j in range(i+1, len(ranges)):
            c, d = ranges[j]
            #   a   b
            #      c   d
            if a < c and b >= c and b <= d:
                move_count += 1
                print(f"A: Ranges overlap: {a}-{b} and {c}-{d}. Moving to {a}-{c-1}. Move count: {move_count}")
                b = c - 1
            #     a   b
            #   c   d
            elif c <= a and d >= a and d < b:
                move_count += 1
                print(f"B: Ranges overlap: {a}-{b} and {c}-{d}. Moving to {d+1}-{b}. Move count: {move_count}")
                a = d+1
            #     a   b
            #   c       d
            elif c <= a and b <= d:
                print(f"C: {a}-{b} totally inside {c}-{d}.")
                # Add dummy busted values we'll skip later.
                a = 2
                b = 1
            #   a      b
            #     c  d
            elif a < c and d < b:
                print(f"D: {a}-{b} totally outside {c}-{d}.")
                # split into two ranges
                a1 = a
                b1 = c - 1
                a2 = d + 1
                b2 = b
                non_overlapping.append((a1, b1))
                a = a2
            #   a b
            #        c d
            elif a < c and b < c:
                print(f"E: {a}-{b} strictly less than {c}-{d}.")
            #     a b
            # c d
            elif a > d:
                print(f"F: {a}-{b} strictly greater than {c}-{d}.")
            # special case: 5-8 and 8-8
            elif a < c and b == c and b == d and a < b:
                print(f"G: {a}-{b} ends with {c}-{d}.")
                b = c - 1
            # special case: 5-8 and 5-5
            elif a == c and a == d and a < b:
                print(f"H: {a}-{b} starts with {c}-{d}.")
                a = c + 1
            else:
                print(f"Z: wat: {a}-{b} and {c}-{d}.")
        print(f"Adding range {a}-{b}")
        non_overlapping.append((a, b))
    non_overlapping.append(ranges[-1])
    return non_overlapping


non_overlapping = get_non_overlapping(sorted(split_ranges, key=lambda x: x[0]))
range_size = 0
for a, b in non_overlapping:
    if a > b:
        continue
    range_size += b - a + 1

print(f"Overall, the ranges contained {range_size} values.")

if not TEST:
    puzzle.answer_b = range_size

