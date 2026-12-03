import sys
import math

TREE = '#'

f = open(sys.argv[1])

treeMap = [[c == TREE for c in line.strip()] for line in f]

rows = len(treeMap)
cols = len(treeMap[0]) if rows > 0 else 0

squares = 0

# I haven't done anything this imperative in ages
# Note: we don't need the last row/col, there's nowhere left to go to make a square
for rid in range(rows-1):
    for cid in range(cols-1):
        if treeMap[rid][cid]:
            for stride in range(1, min(rows-rid, cols-cid)):
                if treeMap[rid][cid+stride] and treeMap[rid+stride][cid] and treeMap[rid+stride][cid+stride]:
                    squares += 1

print(squares)