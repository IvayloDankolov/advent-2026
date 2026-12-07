import sys
import math
import itertools
import re
import numpy as np
from dataclasses import dataclass

f = open(sys.argv[1])

@dataclass(frozen=True)
class Absolute:
    x: int
    y: int

@dataclass(frozen=True)
class Relative:
    dx: int
    dy: int
    t: str

@dataclass(frozen=True)
class Between:
    a: str
    b: str

type Loc = Absolute | Relative | Between

def parse_instructions(f):
    locs = {}

    for loc_string in f:
        (id, instr) = loc_string.strip().split(' is ')

        if instr[0] == 'a': 
            (x, y) = instr[3:].split(',')

            locs[id] = Absolute(int(x), int(y))
        elif instr[0] == 'b':
            (a,b) = instr[len("between "):].split(' and ')

            locs[id] = Between(a, b)
        else:
            
            (loc, fid) = instr.split(' from ')
            (x, y) = loc.split(',')

            locs[id] = Relative(int(x), int(y), fid)

    return locs


instructions = parse_instructions(f)

eval_stack = []
load_next = ['SHOVEL']

while len(load_next) > 0:
    id = load_next.pop()
    eval_stack.append(id)
    inst = instructions[id]
    match inst:
        case Relative(_, _, t):
            load_next.append(t)
        case Between(a, b):
            load_next.append(a)
            load_next.append(b)


locs={}

while len(eval_stack) > 0:
    id = eval_stack.pop()
    # No need to double eval if another branch also referred to this earlier
    if id in locs:
        continue
    inst = instructions[id]
    match inst:
        case Absolute(x, y):
            locs[id] = np.array([x,y])
        case Relative(dx, dy, t):
            locs[id] = np.array([dx, dy]) + locs[t]
        case Between(a, b):
            locs[id] = (locs[a] + locs[b]) / 2

shovel = locs['SHOVEL']
print(','.join(str(int(v)) for v in shovel))


        