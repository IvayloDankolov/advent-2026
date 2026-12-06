import sys
import math
import itertools
import re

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

graph = parse_neighbors_graph(f)


steps_to_middle = int(math.sqrt(len(graph)) / 2)

corner = next((v for v,ns in graph.items() if len(ns) == 2))
prevA = None
prevB = None

for _ in range(steps_to_middle):
    (nextA, nextB) = [n for n in graph[corner] if n != prevA and n != prevB]
    next_area = graph[nextA].intersection(graph[nextB])
    
    corner = next(new_corner for new_corner in next_area if new_corner != corner)
    (prevA, prevB) = (nextA, nextB)

print(corner)
