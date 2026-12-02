import sys
import math

f = open(sys.argv[1])

program = f.read()

moduloMap = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
N = len(moduloMap)

targets = [moduloMap[c] for c in program]

total = 0
curr = 0
for target in targets:
    # With the +-1 dance, we move the modulo output to [1..p] from [0..p-1] 
    # since to go from e.g. blue to blue we need to skip one entire rotation
    distance = (target - curr -1 ) % N + 1
    total += distance
    curr = target 

print(total)
