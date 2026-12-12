"""Check first-return integration and distinct anonymous rows in small packet tables."""

from itertools import permutations, product
from math import factorial
from random import Random


def orbit_lists(p):
    unseen = set(range(len(p)))
    answer = []
    while unseen:
        start = min(unseen)
        cycle = [start]
        unseen.remove(start)
        x = p[start]
        while x != start:
            cycle.append(x)
            unseen.remove(x)
            x = p[x]
        answer.append(tuple(cycle))
    return answer


def check_runs(n, rng):
    rho = list(range(n))
    rng.shuffle(rho)
    runs = {}
    nu = {}
    for cycle in orbit_lists(rho):
        starts = [i for i in range(len(cycle)) if rng.randrange(3) == 0]
        if not starts:
            starts = [rng.randrange(len(cycle))]
        for a, b in zip(starts, starts[1:] + starts[:1]):
            stop = b if b > a else b + len(cycle)
            runs[cycle[a]] = tuple(cycle[i % len(cycle)] for i in range(a, stop))
            nu[cycle[a]] = cycle[b]
    starts = sorted(runs)
    targets = starts[:]
    rng.shuffle(targets)
    zeta = dict(zip(starts, targets))
    correction = {nu[s]: zeta[s] for s in starts}
    new = [correction.get(y, y) for y in rho]
    si = {x: i for i, x in enumerate(starts)}
    coarse = orbit_lists([si[zeta[x]] for x in starts])
    assert {frozenset(c) for c in orbit_lists(new)} == {
        frozenset(y for i in c for y in runs[starts[i]]) for c in coarse
    }


def binary_group(n):
    if n == 1:
        return [(0,)]
    h = n // 2
    return [
        tuple(v + swap * h for v in left) + tuple(v + (1 - swap) * h for v in right)
        for left, right, swap in product(binary_group(h), binary_group(h), (0, 1))
    ]


def check_packets(n):
    full = list(permutations(range(n)))
    cheap = binary_group(n)
    assert len(set(cheap)) == 2 ** (n - 1)
    results = set()
    for first, second in product(full, cheap):
        # One tuple per owner, ordered by its anchored first-packet position.
        owners = tuple((x, first[x], second[first[x]]) for x in range(n))
        assert tuple(next(z for _, y, z in owners if y == i) for i in range(n)) == second
        results.add(owners)
    assert len(results) == factorial(n) * 2 ** (n - 1)
    assert len({tuple(x[2] for x in owners) for owners in results}) == factorial(n)


if __name__ == "__main__":
    rng = Random(73)
    for n in range(1, 43):
        for _ in range(25):
            check_runs(n, rng)
    for n in (1, 2, 4):
        check_packets(n)
    print("Verified 1050 sparse first-return integrations and all three-row mixed tables through width four.")
