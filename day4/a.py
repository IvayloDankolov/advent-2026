import sys
import math
import itertools

f = open(sys.argv[1])

WILDCARD = '?'


def divisors(n):
    divs = []
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            divs.append(i)
            if i != n // i:
                divs.append(n // i)
    return divs

# n * sqrt(n)
def precompute_divisor_table(n):
    return {i: divisors(i) for i in range(1, n + 1)}


def shortest_encoding(word, divior_table):
    if len(word) == 0: # All wildcards
        return 1

    N = len(word)
    possible_lengths = [True] * (N + 1)
    possible_lengths[0] = False
    
    letter_positions = {}
    for i, letter in enumerate(word):
        if letter != WILDCARD:
            letter_positions.setdefault(letter, []).append(i)
    
    sets = list(letter_positions.values())
    
    for (P1, P2) in itertools.combinations(sets, 2):
        for i in range(len(P1)):
            for j in range(len(P2)):
                diff = abs(P1[i] - P2[j])
                for d in divior_table[diff]:
                    possible_lengths[d] = False

    return min(i for i, v in enumerate(possible_lengths) if v)


words = [line.strip() for line in f]
# strip wildcard prefixes/suffixes
normed_words = [word.strip(WILDCARD) for word in words]
maxLength = max(len(word) for word in normed_words)

divisor_table = precompute_divisor_table(maxLength)

lencodings = [shortest_encoding(word, divisor_table) for word in words]

print(sum(lencodings))