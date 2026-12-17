"""Exhaust the square stock and its rooted coset endpoint records."""

from collections import Counter
from itertools import permutations
from math import factorial


def records(s, width):
    degree = 4*s
    adjacent = tuple(i ^ 1 for i in range(degree))
    result = Counter()
    for sigma in permutations(range(degree)):
        inverse = [0] * degree
        for i, j in enumerate(sigma):
            inverse[j] = i
        target = tuple(inverse[adjacent[j]] for j in sigma)
        if any(adjacent[i] == target[i] or adjacent[target[i]] != target[adjacent[i]]
               for i in range(degree)):
            continue
        positive = [None] * degree
        negative = [None] * degree
        sheets = width*(s+1)
        block = 0
        for c in range(degree):
            if positive[c] is not None:
                continue
            block += 1
            b, d = adjacent[c], target[c]
            a = adjacent[d]
            assert target[b] == a
            base = tuple(range(sheets))
            v, h, k = list(base), list(base), list(base)
            for phase in range(width):
                far = width*block+phase
                v[phase], v[far] = far, phase
            lo = width*block
            h[lo], h[lo+1] = lo+1, lo
            k[lo], k[lo+width-1] = lo+width-1, lo
            words = {c: (v,), b: (v, h), d: (k, v), a: (k, v, h)}
            raw = {}
            for label, word in words.items():
                perm = list(base)
                for letter in word:
                    perm = [letter[j] for j in perm]
                raw[label] = perm
                positive[label] = perm[0]
                negative[sigma[label]] = perm.index(0)
            for i in base:
                after = raw[a][i]
                after = raw[b].index(after)
                after = raw[c][after]
                assert raw[d].index(after) == i
        assert block == s
        names = {}
        partition = tuple(names.setdefault(x, len(names)) for x in positive + negative)
        result[partition] += 1
    return result


if __name__ == "__main__":
    for s, width in ((1, 2), (2, 2), (1, 3), (2, 3)):
        observed = records(s, width)
        shores = factorial(2*s) // factorial(s)
        assert len(observed) == shores**2 * 2**s * factorial(s)
        assert set(observed.values()) == {2**s}
        print(s, "squares, block width", width, sum(observed.values()), "inputs,", len(observed),
              "records,", 2**s, "inputs per record")
