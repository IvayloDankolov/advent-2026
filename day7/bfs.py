import sys
import math
import itertools
import re
import numpy as np
from dataclasses import dataclass

f = open(sys.argv[1])

@dataclass(frozen=True)
class Relative:
    dx: int
    dy: int
    t: str

@dataclass(frozen=True)
class Between:
    a: str
    b: str

# Complementary operation of Between
@dataclass(frozen=True)
class Mirror:
    source: str
    pivot: str

type Loc = Relative | Between | Mirror

def parse_instructions(f):
    instructions = {}
    locs = {}


    def addi(id, instr):
        instructions.setdefault(id, []).append(instr)

    for loc_string in f:
        (id, instr) = loc_string.strip().split(' is ')

        if instr[0] == 'a': 
            (x, y) = instr[3:].split(',')

            locs[id] = np.array([int(x), int(y)])
        elif instr[0] == 'b':
            (a,b) = instr[len("between "):].split(' and ')

            addi(id, Between(a, b))
            addi(a, Mirror(b, id))
            addi(b, Mirror(a, id))
        else:
            
            (loc, fid) = instr.split(' from ')
            (x, y) = loc.split(',')

            addi(id,Relative(int(x), int(y), fid))
            addi(fid, Relative(-int(x), -int(y), id))

    return (locs, instructions)


(locs, instructions) = parse_instructions(f)

N = len(instructions.keys())

all_reachable = set(locs.keys())

new_reachable = set(locs.keys())
missing_halves = {}

def compute(p):
    instr = instructions[p]
    for inst in instr:
        match inst:
            case Relative(dx, dy, t):
                if t in locs:
                    locs[p] = np.array([dx, dy]) + locs[t]
                    break
            case Between(a, b):
                if a in locs and b in locs:
                    locs[p] = (locs[a] + locs[b]) / 2
                    break
            case Mirror(source, pivot):
                if source in locs and pivot in locs:
                    locs[p] = 2 * locs[pivot] - locs[source]
                    break


while "X" not in locs:
    next_reachable = set()

    print(new_reachable)

    if  len(new_reachable) > 0:
        print("Reached: ", len(new_reachable))
    else:
        break
    
    for r in new_reachable:
        if r in missing_halves:
            next_reachable.update(missing_halves[r])
            del missing_halves[r]
        
        for inst in instructions[r]:
            match inst:
                case Relative(_, _, t):
                    next_reachable.add(t)
                case Between(a, b):
                    if a in locs and b in locs:
                        continue
                    if a in locs:
                        next_reachable.add(b)
                    elif b in locs:
                        next_reachable.add(a)
                    else:
                        missing_halves.setdefault(a,[]).append(b)
                        missing_halves.setdefault(b,[]).append(a)
                case Mirror(a, b):
                        if a in locs and b in locs:
                            continue
                        if a in locs:
                            next_reachable.add(b)
                        elif b in locs:
                            next_reachable.add(a)
                        else:
                            missing_halves.setdefault(a,[]).append(b)
                            missing_halves.setdefault(b,[]).append(a)
        
    next_reachable -= all_reachable
    all_reachable.update(next_reachable)
    for n in next_reachable:
        compute(n)
    
    new_reachable = next_reachable


#print(locs["X"])
        

        

