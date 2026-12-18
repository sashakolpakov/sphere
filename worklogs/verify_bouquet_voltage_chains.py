"""Verify the bouquet voltage criterion and its complete small counts."""

from itertools import permutations, product
from math import comb, prod
from random import Random

from verify_doubled_dihedral_cycle_transfer import matchings
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_two_packet_clock_trees import length, preceding


def check(stages):
    k, d = len(stages), len(stages[0])
    n = 2*k*d
    s = tuple((i+1) % d for i in range(d))
    u, v = [None] * n, [None] * n
    e = tuple(i ^ 1 for i in range(n))
    for j, row in enumerate(stages):
        for i, new in enumerate(row):
            start = 2*(j*d + i)
            v[start] = 2*(j*d + new)
            v[2*(j*d + new)+1] = start+1
            if j:
                previous = start-2*d+1
                u[previous], u[start] = start, previous
            else:
                last = 2*((k-1)*d + i)+1
                u[start], u[last] = last, 2*s[i]
    u, v = tuple(u), tuple(v)
    assert len(cycles(u)) + len(cycles(e)) + len(cycles(compose(u, e))) == n+2
    end = compose(inverse(stages[-1]), stages[0])
    steps = sum(length(compose(inverse(left), right)) for left, right in zip(stages, stages[1:]))
    predicted = preceding(end, inverse(s)) and preceding(stages[0], end) and steps == length(end)
    native = matchings(e, inverse(u), v)
    assert native.size() == 4*k*d
    assert native.isSphere() == predicted, stages
    return predicted


def expected_count(d, k):
    s_back = tuple((i-1) % d for i in range(d))
    def weight(j):
        catalan = comb(2*j, j)//(j+1)
        chains = comb((k-1)*j, j)//((k-2)*j+1)
        return catalan*chains
    return sum(prod(weight(len(block)) for block in cycles(end))
               for end in permutations(range(d)) if preceding(end, s_back))


if __name__ == "__main__":
    for d, k in ((2, 2), (2, 4), (3, 2), (3, 3), (3, 4)):
        rows = list(permutations(range(d)))
        obtained = sum(check(stages) for stages in product(rows, repeat=k))
        assert obtained == expected_count(d, k)
        print(f"{d} petals, {k} stages: {obtained} passing voltage tuples")
    rng = Random(295814)
    for d in (4, 5, 6):
        s = tuple((i+1) % d for i in range(d))
        rows = list(permutations(range(d)))
        old = [r for r in rows if preceding(r, inverse(s))]
        mid = [r for r in rows if preceding(r, s)]
        for _ in range(12):
            a, m = rng.choice(old), rng.choice(mid)
            assert check((a, compose(a, m), compose(a, s)))
            check(tuple(rng.choice(rows) for _ in range(3)))
