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
            # Part a: straight squares. Purely defined by their length
            for stride in range(1, min(rows-rid, cols-cid)):
                if treeMap[rid][cid+stride] and treeMap[rid+stride][cid] and treeMap[rid+stride][cid+stride]:
                    squares += 1
            # Part b: rotated squares. We can assume we're seeing their top edge here 
            # (they WILL have a single top edge, otherwise they get counted in part a)
            # and count them by the 2d stride (which encodes length + rotation)
            # The way it works for squares that fall on an integer lattice is that it has to alternate
            # like this to get to the next edge: (dx, dy), (-dy, dx), (-dx, -dy), (dy, -dx) 
            # Translated as what to add to the top edge, that's (0, 0), (dx, dy), (dx-dy, dx+dy), (-dy, dx)
            
            for xstride in range(1, min(rows-rid-1, cols-cid)):
                for ystride in range(1, min(rows-rid-xstride, cid+1)):
                    if treeMap[rid+ystride][cid+xstride] and treeMap[rid+xstride+ystride][cid+xstride-ystride] and treeMap[rid+xstride][cid-ystride]:
                        squares += 1

print(squares)