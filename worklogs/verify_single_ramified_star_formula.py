"""Exact cycle formula versus native sphere recognition for single-ramified star blocks."""

from collections import Counter
from itertools import permutations, product
from math import comb, factorial

from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


def formula(d, b):
    ident = tuple(range(b))
    s_inv = inverse(ident[1:] + (0,))
    profiles = {p: [len(a) for a in cycles(p)] for p in permutations(ident)}
    nc = [p for p, lengths in profiles.items()
          if len(lengths) + len(profiles[compose(s_inv, p)]) == b+1]
    def weight(p):
        value = 1
        for length in profiles[p]:
            value *= comb((d-1)*length, length-1) // length
        return value
    return sum(weight(compose(inverse(x), y)) for x in nc for y in nc)


def native_census(d, b):
    n = d*b
    ident = tuple(range(b))
    perms = list(permutations(ident))
    red = tuple((i+1) % b if i < b else i for i in range(n))
    blue = tuple((i+b) % n for i in range(n))
    s_inv = inverse(ident[1:] + (0,))
    count, verdicts = 0, Counter()
    for choices in product(perms, repeat=d):
        x = choices[0]
        y = ident
        length_sum = 0
        for word in choices[1:]:
            y = compose(word, y)
            length_sum += b-len(cycles(word))
        minimal = length_sum == b-len(cycles(y))
        y = compose(x, y)
        passes = minimal and all(len(cycles(q))+len(cycles(compose(s_inv,q))) == b+1 for q in (x,y))
        t = tuple(j*b+l for j, row in enumerate(choices) for l in row)
        expected = native_table(red, blue, t).isSphere()
        assert expected == passes, (d, b, choices)
        count += expected
        verdicts[expected] += 1
    assert count == formula(d,b)
    return count, sum(verdicts.values())


if __name__ == "__main__":
    for d,b in ((2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(4,3),(5,2)):
        print(d, b, native_census(d,b), flush=True)
    for d in (2,3,4,5,8):
        print("sum", d, [formula(d,b) for b in range(2,7)], flush=True)
