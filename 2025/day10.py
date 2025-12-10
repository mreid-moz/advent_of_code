from aocd.models import Puzzle
from collections import defaultdict
from itertools import combinations_with_replacement
import logging
import re
import sys

logging.basicConfig(level=logging.DEBUG)

puzzle = Puzzle(year=2025, day=10)

TEST = False
if TEST:
    lines = puzzle.examples[0].input_data.splitlines()
else:
    lines = puzzle.input_data.splitlines()

class Machine:
    def __init__(self, line):
        lights, rest = line.split('] ')
        lights = lights[1:]
        self.lights = []
        for light in lights:
            if light == '.':
                self.lights.append(False)
            else:
                self.lights.append(True)

        buttons, joltages = rest.split(' {')
        self.buttons = []
        for button in buttons.split():
            nums = [int(s) for s in button[1:-1].split(',')]
            self.buttons.append(nums)

        self.joltages = [int(s) for s in joltages[:-1].split(',')]

        logging.debug(f"parsed '{line}' into lights={self.lights}, buttons={self.buttons}, joltages={self.joltages}")

    def press(self, button, state):
        for idx in button:
            state[idx] = not state[idx]
        return state

    def get_min_presses(self):
        num_presses = 0
        while True:
            num_presses += 1
            logging.debug(f"trying {num_presses} presses")
            for presses in combinations_with_replacement(self.buttons, num_presses):
                state = [False for _ in self.lights]
                for button in presses:
                    self.press(button, state)
                if state == self.lights:
                    logging.debug(f"Achieved {state} with {num_presses} presses: {presses}")
                    return num_presses


    def press_jolt(self, button, state):
        # logging.debug(f"Pressing {button} on {state}")
        s = list(state)
        for idx in button:
            s[idx] += 1
        return tuple(s)

    def overload(self, joltages):
        for i, j in enumerate(joltages):
            if self.joltages[i] < j:
                return True

    # def set_joltages(self):
    #     num_presses = 0
    #     while True:
    #         num_presses += 1
    #         logging.debug(f"trying {num_presses} presses")
    #         for presses in combinations_with_replacement(self.buttons, num_presses):
    #             state = [0 for _ in self.joltages]
    #             for button in presses:
    #                 self.press_jolt(button, state)
    #             if state == self.joltages:
    #                 logging.debug(f"Achieved {state} with {num_presses} presses: {presses}")
    #                 return num_presses
    #             if self.overload(state):
    #                 # logging.debug(f"Joltage overload {state} vs. {self.joltages} -- skipping")
    #                 continue



    def set_joltages(self):
        # Idea:
        #  Cache all possible states after 1 press
        #  Press each button again, cache possible states
        #  Repeat
        num_presses = 0
        state_cache = set()
        state_cache.add(tuple([0 for _ in self.joltages]))
        while True:
            num_presses += 1
            logging.debug(f"trying {num_presses} presses on {len(state_cache)} states, aiming for {self.joltages}")
            new_state_cache = set()
            for button in self.buttons:
                for old_state in state_cache:
                    new_state = self.press_jolt(button, old_state)
                    if new_state == self.joltages:
                        logging.debug(f"Achieved {new_state} with {num_presses} presses")
                        return num_presses
                    if self.overload(new_state):
                        # logging.debug(f"Joltage overload {state} vs. {self.joltages} -- skipping")
                        continue
                    new_state_cache.add(new_state)
            state_cache = new_state_cache

    # def set_joltages(self):
    #     # Idea:
    #     #  Solve joltages with linear algebra :(
    #     # n1 * b1 + n2 * b2 + ... + nm * bm = joltages
    #     pass

machines = [Machine(line) for line in lines]
max_num_joltages = max([len(m.joltages) for m in machines])

logging.info(f"Found {len(machines)} machines. Max # joltages {max_num_joltages}")

total_presses = 0
for machine in machines:
    min_presses = machine.get_min_presses()
    total_presses += min_presses

logging.info(f"Part 1: Total presses: {total_presses}")


if not TEST:
    puzzle.answer_a = total_presses


# Part 2
# total_presses = 0
# for machine in machines:
#     min_presses = machine.set_joltages()
#     total_presses += min_presses

# logging.info(f"Part 2: Total presses: {total_presses}")


# if not TEST:
#     puzzle.answer_b = total_presses

