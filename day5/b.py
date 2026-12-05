import sys
import math
import itertools
import re

INSTRUCTION_PATTERN = "\\[([^\\]]+)\\]"
HARD_LIMIT = 10000

def parse_instruction(inst):
    if inst == 'bksp':
        return lambda x: x//10
    elif inst == 'oct':
        return lambda x: int(oct(x)[2:])
    elif inst[0] == '*':
        multiple = int(inst[1:])
        return lambda x: x * multiple
    elif inst[0] == '/': 
        divisor = int(inst[1:])
        return lambda x: x // divisor
    
    arrowPos = inst.find('->')
    if arrowPos == -1:
        return lambda x: int(str(x) + inst)
    
    findVal = inst[:arrowPos]
    replaceVal = inst[arrowPos+2:]

    return lambda x: int(str(x).replace(findVal, replaceVal))
        

f = open(sys.argv[1])
raw_buttons = f.read()
instructions = re.findall(INSTRUCTION_PATTERN, raw_buttons)
executors = [parse_instruction(inst) for inst in instructions]

reachable = {0}
unexplored = {0}
while len(unexplored) > 0:
    fresh_unexplored = set()
    for u in unexplored:
        for op in executors:
            new_val = op(u)
            if new_val < HARD_LIMIT and new_val not in reachable:
                reachable.add(new_val)
                fresh_unexplored.add(new_val)
    unexplored = fresh_unexplored

print(sum(reachable))