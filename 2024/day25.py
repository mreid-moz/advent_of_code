from aocd.models import Puzzle
from collections import defaultdict
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

p = Puzzle(year=2024, day=25)

TEST = False
if TEST:
    lines = p.examples[0].input_data.splitlines()
else:
    lines = p.input_data.splitlines()

def parse_lock(lines):
    logging.debug(f"parsing {len(lines)} lines as a lock")
    vals = [0] * 5
    for line in lines:
        for i, c in enumerate(line):
            if c == '#':
                vals[i] += 1
    for line in lines:
        logging.debug(line)
    logging.debug(f" -> {vals}")
    return vals

def parse_key(lines):
    logging.debug(f"parsing {len(lines)} lines as a key")
    vals = [0] * 5
    for line in reversed(lines[0:-1]):
        for i, c in enumerate(line):
            if c == '#':
                vals[i] += 1
    for line in lines:
        logging.debug(line)
    logging.debug(f" -> {vals}")
    return vals

def test_overlapping(lock, key):
    for i, l in enumerate(lock):
        if l + key[i] > 5:
            return False
    return True

line_num = 0
locks = []
keys = []
while len(lines) > line_num:
    base = lines[line_num]
    rest = lines[line_num+1:line_num+7]
    if base == '#####': # lock
        locks.append(parse_lock(rest))
    elif base == '.....': # key
        keys.append(parse_key(rest))
    line_num += 8

non_overlapping = 0
for i, lock in enumerate(locks):
    for j, key in enumerate(keys):
        if test_overlapping(lock, key):
            logging.debug(f"Key {j} fits lock {i}")
            non_overlapping += 1

logging.info(f"There are {non_overlapping} lock/key pairs that don't overlap")

if not TEST:
    p.answer_a = non_overlapping
