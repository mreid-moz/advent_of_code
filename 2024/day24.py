from aocd.models import Puzzle
from collections import defaultdict
from functools import cache
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

p = Puzzle(year=2024, day=24)

TEST = False
if TEST:
    lines = p.examples[0].input_data.splitlines()
else:
    lines = p.input_data.splitlines()

wire_map = {}
rules = {}
gates = []
gate_mode = False
for line in lines:
    if line == '':
        gate_mode = True
        continue

    if gate_mode:
        a, gate, b, _, o = line.split(' ')
        gates.append((a, gate, b, o))
        rules[o] = (a, gate, b)
    else:
        wire, val = line.split(': ')
        wire_map[wire] = int(val)

@cache
def compute(n):
    if n in wire_map:
        return wire_map[n]
    a, gate, b = rules[n]
    a = compute(a)
    b = compute(b)
    if gate == 'AND':
        wire_map[n] = a & b
    if gate == 'OR':
        wire_map[n] = a | b
    if gate == 'XOR':
        wire_map[n] = a ^ b
    return wire_map[n]

for a, gate, b, o in gates:
    compute(o)

zeds = sorted([k for k in wire_map.keys() if k[0] == 'z'])

bin_output = ''.join(reversed([str(wire_map[k]) for k in zeds]))
num_output = int(bin_output, 2)
logging.debug(f"Final output: {bin_output} => {num_output}")
if not TEST:
    p.answer_a = num_output
