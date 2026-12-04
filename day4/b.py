import sys
import math
import itertools

import numpy as np

from functools import reduce

f = open(sys.argv[1])

def all_position_differences(set1, set2):
    min1 = min(set1)
    max1 = max(set1)

    set2_negated = [-x for x in set2]
    
    min2 = min(set2_negated)
    max2 = max(set2_negated)

    len1 = max1 - min1
    len2 = max2 - min2


    poly1 = np.zeros(len1 + 1, dtype=np.int64)
    for p in set1:
        poly1[p - min1] = 1

    poly2 = np.zeros(len2 + 1, dtype=np.int64)
    for p in set2_negated:
        poly2[p - min2] = 1

    # Now off we go to the frequency domain

    result_length = len1 + len2 + 1
    power_two_length = 1 << (result_length - 1).bit_length()

    f_poly1 = np.fft.fft(poly1, power_two_length)
    f_poly2 = np.fft.fft(poly2, power_two_length)

    # And our convolution becomes pointwise, getting all the time savings
    f_result = f_poly1 * f_poly2

    result_poly = np.fft.ifft(f_result).real.round().astype(np.int64)

    result_offset = min1 + min2
    # We don't need the signed differences
    abs_coefs = {}
    for i, coef in enumerate(result_poly):
        offset = abs(result_offset + i)
        if coef > 0:
            abs_coefs[offset] = abs_coefs.get(offset, 0) + int(coef)

    return abs_coefs

def subtract_counts(counts1, counts2):
    return {
        key: counts1[key] - counts2.get(key, 0) for key in counts1
    }


WILDCARD = '?'


def shortest_encoding(word):
    if len(word) == 0: # All wildcards
        return 1

    N = len(word)
    
    all_positions = []
    letter_positions = {}
    for i, letter in enumerate(word):
        if letter != WILDCARD:
            all_positions.append(i)
            letter_positions.setdefault(letter, []).append(i)
    
    sets = list(letter_positions.values())
    
    total_clashes = all_position_differences(all_positions, all_positions)

    individual_clashes = [all_position_differences(positions, positions) for positions in sets]

    difference_clashes = reduce(subtract_counts, individual_clashes, total_clashes)

    for min_candidate in range(1, N-1):
        valid = True
        for multiple in range(1, N // min_candidate + 1):
            candidate = min_candidate * multiple
            if difference_clashes.get(candidate, 0) > 0:
                valid = False
                break
        if valid:
            return min_candidate
    
    return N

long_barcode = f.read().replace('\n', '')

print(shortest_encoding(long_barcode))