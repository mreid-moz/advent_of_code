from aocd.models import Puzzle
from collections import defaultdict
import logging
import math
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=8)

TEST = False
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

def distance(a, b):
    x1, y1, z1 = a
    x2, y2, z2 = b
    return math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)

def get_closest(distance_map, num_items=None):
    distance_list = sorted([ (k, v) for k, v in distance_map.items() ], key=lambda x: x[1])
    if num_items is not None:
        return distance_list[0:num_items]
    return distance_list

def set_to_key(s):
    return str(sorted(list(s)))

def combine(circuit_values):
    combined = []
    skip = set()
    combo_count = 0
    circuits = list(circuit_values)
    for i, c1 in enumerate(circuits):#[:-1]):
        c1k = set_to_key(c1)
        found = False
        for j in range(i+1, len(circuits)):
            c2 = circuits[j]
            c2k = set_to_key(c2)
            if c1 == c2:
                continue
            if c1k in skip:
                # print(f"i={i}, j={j}: Skipping c1 {c1}")
                continue
            elif c2k in skip:
                # print(f"i={i}, j={j}: Skipping c2 {c2}")
                continue
            if c1 & c2:
                # print(f"i={i}, j={j}: Found intersection between {c1} and {c2}, adding {c1|c2}")
                combined.append(c1 | c2)
                skip.add(c1k)
                skip.add(c2k)
                found = True
                combo_count += 1
                break
        if not found and not c1k in skip:
            # print(f"i={i} not found, adding {c1}")
            combined.append(c1)

    # print(f"Combined {circuits} into {combined}")
    return combined, combo_count


points = []
for line in lines:
    x, y, z = line.split(',')
    points.append((int(x), int(y), int(z)))

distances = dict()
mins = dict()
for p1 in points:
    current_min = None
    for p2 in points:
        if p1 == p2:
            continue
        # Make sure we use a consistent key for tracking distance.
        # distance from p1 to p2 is the same as p2 to p1.
        k = (p1, p2)
        if p2 < p1:
            k = (p2, p1)
        d = distance(p1, p2)
        if current_min is None or d < current_min:
            current_min = d
            mins[p1] = p2
        # print(f"Distance from {p1} to {p2}: {d}")
        distances[k] = d
    print(f"Shortest was {p1} to {mins[p1]} ({current_min})")

num_connections = 1000
if TEST:
    num_connections = 10

connections = get_closest(distances, num_connections)

circuits = dict()
for (p1, p2), dist in connections:
    # print(f"Finding a home for {p1}-{p2}")
    if p2 in circuits:
        circuits[p2].add(p1)
        # print(f"Yay. {p2} was already there. Adding {p1} to circuit: {circuits[p2]}")
    elif p1 in circuits:
        circuits[p1].add(p2)
        # print(f"Yay2. {p1} was already there. Adding {p2} to circuit: {circuits[p1]}")
    else:
        # print(f"Boo. Neither {p1} nor {p2} was not there. Let's see if they're part of another circuit")
        found = False
        for point, circuit in circuits.items():
            if p2 in circuit:
                circuits[point].add(p1)
                # print(f"Found p2 {p2} in an existing circuit {point} -> {circuits[point]}")
                found = True
                break
            elif p1 in circuit:
                circuits[point].add(p2)
                # print(f"Found p1 {p1} in an existing circuit {point} -> {circuits[point]}")
                found = True
                break
        if not found:
            if p1 not in circuits:
                circuits[p1] = set()
                circuits[p1].add(p1)
            circuits[p1].add(p2)
            # print(f"Didn't find them. adding now: {p1} -> {circuits[p1]}")

print("------ The real friends were the circuits we made along the way ------")
for k, v in circuits.items():
    print(f"Circuit {k}: {v}")

combined = circuits.values()
while True:
    # print(f"Before: {combined}")
    combined, combo_count = combine(combined)
    # print(f"Combined {combo_count} circuits into {combined}.")
    print(f"Combined {combo_count} circuits.")
    if combo_count == 0:
        break

print("Combined circuits:")
for c in combined:
    print(f"  {c}")
unique_circuits = sorted(combined, key=lambda x: len(x))
longest = len(unique_circuits[-1]) * len(unique_circuits[-2]) * len(unique_circuits[-3])

print(f"Part 1: Product was {longest}")

if not TEST:
    puzzle.answer_a = longest


# Part 2
# bootstrap one-item circuits
circuits = [ {node} for node in mins.keys()]
print(f"Combining {len(circuits)} circuits")

connections = get_closest(distances)
connection_idx = 0
# Keep going until we have one giant circuit that connects everything
while len(circuits) > 1 and len(circuits[0]) < len(connections):
    # start adding connections, shortest first.
    (p1, p2), d = connections[connection_idx]
    connection_idx += 1
    print(f"Connecting {p1} to {p2} (d={d})")
    circuit_to_add = set()
    circuit_to_add.add(p1)
    circuit_to_add.add(p2)
    circuits.append(circuit_to_add)
    print(f"Combining {len(circuits)} circuits...")
    while True:
        # print(f"Before: {circuits}")
        circuits, combo_count = combine(circuits)
        # print(f"Combined {combo_count} circuits into {circuits}")
        if combo_count == 0:
            break

(fp1, fp2), fd = connections[connection_idx-1]
final_x = fp1[0] * fp2[0]
print(f"Part 2: Final connection from {fp1} to {fp2} (d={fd}). Final prod {final_x}")

if not TEST:
    puzzle.answer_b = final_x
