import sys
import math
import itertools
import re
import numpy as np

def parse_coords(line):
    for pair in line.split(';'):
        (x,y) = pair.split(',')
        yield (int(x),int(y))

def parse_neighbors_graph(lines):
    graph = {}
    for line in lines:
        (raw_v, raw_neighbors) = line.split('-')
        v = int(raw_v)
        neighbors = [int(n) for n in raw_neighbors.split(',')]
        graph.setdefault(v, set()).update(neighbors)
        for n in neighbors:
            graph.setdefault(n, set()).add(v)
    return graph

f = open(sys.argv[1])

abc_coords = parse_coords(next(f))
abc_ids = [int(id) for id in next(f).split(',')]
target_id = int(next(f))

graph = parse_neighbors_graph(f)


N = int(math.sqrt(len(graph)))

corner = next((v for v,ns in graph.items() if len(ns) == 2))


def unlabeled_neighbors(v):
    return sum((1 for n in graph[v] if n not in coords))

coords = {}
coords[corner] = (0, 0)
(first, second) = graph[corner]


(x, y) = (0, 0)
current = corner
(current_horizontal, current_vertical) = (first, second)

for it in range(N-1):
    next_corner = next(c for c in graph[current_horizontal].intersection(graph[current_vertical]) if c != current)

    next_horizontal = current_horizontal
    for current_dx in range(1, N-x): 
        coords[next_horizontal] = (x+current_dx, y)
        next_horizontal = next((n for n in graph[next_horizontal] if n not in coords and unlabeled_neighbors(n) <= 2), None)

    next_vertical = current_vertical
    for current_dy in range(1, N-y):
        coords[next_vertical] = (x, y+current_dy)
        # Have to additionally not pick the next corner here as we just labeled the edge above it and it's going to introduce ambiguity
        next_vertical = next((n for n in graph[next_vertical] if n != next_corner and n not in coords and unlabeled_neighbors(n) <= 2), None)

    current = next_corner

    current_ns = graph[current].difference({current_horizontal, current_vertical})

    if len(current_ns) > 0:
        (A, B) = current_ns

        # Find which direction by comparing to the other labeled neighbor
        A_attachment = next((n for n in graph[A] if n != current and n in coords))
        (nx, ny) = coords[A_attachment]

        if (nx, ny) == (x+2, y):
            (current_horizontal, current_vertical) = (A, B)
        else:
            (current_horizontal, current_vertical) = (B, A)

    x+=1
    y+=1

    coords[current] = (x,y)


s1 = np.array(coords[abc_ids[0]])
s2 = np.array(coords[abc_ids[1]])
s3 = np.array(coords[abc_ids[2]])

b1 = s2-s1
b2 = s3-s1

(t1, t2, t3) = [np.array(t) for t in abc_coords]
d1 = t2-t1
d2 = t3-t1

Mb = np.linalg.inv(np.vstack([b1, b2]))
Md = np.vstack([d1, d2])

orientation = Mb @ Md

target_original = np.array(coords[target_id]) - s1

target = (target_original @ orientation) + t1

print(','.join(str(round(t)) for t in target))