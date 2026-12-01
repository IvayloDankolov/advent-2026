import sys
import math

f = open(sys.argv[1])

ids = [int(l) for l in f]

counts = {}

for id in ids:
    counts[id] = counts.get(id, 0) + 1

least_common = sorted(counts.items(), key=lambda x: x[1])

idMul = math.prod([id for id, count in least_common[:3]])

print(idMul)