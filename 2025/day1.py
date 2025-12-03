from aocd.models import Puzzle
from collections import defaultdict
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=1)

TEST = False
if TEST:
    # lines = puzzle.examples[0].input_data.splitlines()
    # Moving 0 < 705 to 95. Zero: 20. Click: 32
    lines = [
    "R1000",
    "L1000",
    "L68",
    "L30",
    "R48",
    "L105",
    "R260",
    "L155",
    "L1",
    "L99",
    "R14",
    "L82",
    ]
else:
    lines = puzzle.input_data.splitlines()

current = 50
previous = 1
zero_count = 0
clicks = 0
for line in lines:
    previous = current
    direction = line[0]
    amount = int(line[1:])
    move_amount = amount % 100

    if amount > 99:
        clicks += (amount // 100)

    d_letter = '>'
    if direction == 'L':
        current -= move_amount
        d_letter = '<'
    else:
        current += move_amount

    if current < 0 and previous != 0:
        clicks += 1
    elif current > 100 and previous != 0:
        clicks += 1
    current = current % 100
    if current == 0:
        zero_count += 1
    print(f"Moving {previous} {d_letter} {amount} to {current}. Zero: {zero_count}. Click: {clicks}")

if not TEST:
    puzzle.answer_a = zero_count
    puzzle.answer_b = clicks + zero_count
