import sys

f = open(sys.argv[1])

ids = [int(l) for l in f]

print(ids)