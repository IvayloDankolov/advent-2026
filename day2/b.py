import sys
import math

alphabet = 'roygbv'
moduloMap = {c: i for i, c in enumerate(alphabet)}

N = len(moduloMap)

def walk(program):
    targets = [moduloMap[c] for c in program]

    total = 0
    curr = 0
    for target in targets:
        # With the +-1 dance, we move the modulo output to [1..p] from [0..p-1] 
        # since to go from e.g. blue to blue we need to skip one entire rotation
        distance = (target - curr -1 ) % N + 1
        total += distance
        curr = target 

    return total

f = open(sys.argv[1])

program = f.read()

counts = {}
for instruction in program:
    counts[instruction] = counts.get(instruction, 0) + 1

# Basically, you want to go backwards through the modulo ring, ignoring red because we start on it
necessary_jumps = [char for char in reversed(alphabet[1:]) if counts.get(char, 0) > 0]

repeats = sum(counts[char] for char in counts) - len(necessary_jumps)

# And now we add the reds and all the repeats, worth maximum distance
total = walk(necessary_jumps) + repeats * N

print(total)
