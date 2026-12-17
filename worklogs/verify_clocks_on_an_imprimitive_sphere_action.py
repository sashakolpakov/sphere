"""Check imprimitive clock transport, end choices, and circuit monodromy."""
from itertools import permutations, product
from math import comb, gcd

from verify_opposite_clocks_on_two_lobes import (
    compose, inv, length, orbits, planar,
)
from verify_simultaneous_cube_insertions import material


def make_rows(d, fibres, ends=None, shift=0):
    """The edge from block i to i+1 has colour A at even i and C at odd i."""
    n = d * fibres
    a, c = list(range(n)), list(range(n))
    b = tuple(i * d + (x + (-1) ** i) % d
              for i in range(fibres) for x in range(d))
    for i in range(fibres - 1):
        row = c if i % 2 else a
        for x in range(d):
            row[i*d+x], row[(i+1)*d+x] = (i+1)*d+x, i*d+x
    if ends is not None:
        first, last = ends
        c[:d] = first
        last_row = a if fibres % 2 else c
        last_row[n-d:] = [n-d+p for p in last]
    else:
        assert fibres % 2 == 0
        for x in range(d):
            y = (x + shift) % d
            c[n-d+x], c[y] = y, n-d+x
    return tuple(a), b, tuple(c)


def check_paths():
    total = 0
    for d in range(2, 5):
        cycle = tuple((i + 1) % d for i in range(d))
        orders = [p for p in permutations(range(d)) if planar(cycle, p)]
        assert len(orders) == comb(2*d, d) // (d+1)
        for fibres in range(1, 5):
            for first, last in product(orders, repeat=2):
                if fibres % 2 == 0:
                    last = inv(last)
                a, b, c = make_rows(d, fibres, ends=(first, last))
                assert planar(a, b) and planar(c, b) and planar(a, c)
                assert material((a, b, c)).isSphere()
                total += 1
    return total


def check_circuits():
    total = 0
    for d in range(2, 9):
        for fibres in (2, 4, 6):
            for shift in range(d):
                rows = make_rows(d, fibres, shift=shift)
                a, b, c = rows
                assert planar(a, b) and planar(c, b) and planar(a, c)
                tri = material(rows)
                order = d // gcd(d, shift)
                hom = tri.homology()
                assert hom.rank() == 0
                assert int(str(hom.countInvariantFactors())) == (order > 1)
                if order > 1:
                    assert int(str(hom.invariantFactor(0))) == order
                assert tri.isSphere() == (order == 1)
                total += 1
    return total


def check_edge_returns():
    total = 0
    d = 3
    for incidence, back, clock1, clock2 in product(permutations(range(d)), repeat=4):
        a = tuple(d+x for x in incidence) + back
        b = clock1 + tuple(d+x for x in clock2)
        m = compose(back, incidence)
        n = compose(inv(incidence), compose(clock2, compose(inv(back), clock1)))
        assert compose(inv(incidence), compose(clock2, incidence)) == compose(
            n, compose(inv(clock1), m)
        )
        components = orbits(a, b)
        budget = 2*d - length(clock1) - length(clock2) - 2*components
        assert planar(a, b) == (length(m) + length(n) == budget)
        total += 1
    return total


def check_branching_transfer():
    d = 4
    q = (1, 0, 3, 2)
    selected = 0
    for p, r in product(permutations(range(d)), repeat=2):
        source = p, q, r
        if orbits(*source) != 1 or not material(source).isSphere():
            continue
        rows = [list(row) for row in source]
        for colour, predecessor in ((0, 0), (0, 1), (2, 0), (2, 1)):
            new = len(rows[0])
            for row in rows:
                row.extend(range(new, new+d))
            for x in range(d):
                old = d * predecessor + x
                row = rows[colour]
                row[new+x], row[old] = row[old], new+x
        assert {i for i, target in enumerate(rows[1]) if i != target} == set(range(d))
        for k, row in enumerate(rows):
            recovered = []
            for x in range(d):
                dest = row[x]
                while dest >= d:
                    dest = row[dest]
                recovered.append(dest)
            assert tuple(recovered) == source[k]
        assert material(rows).isSphere()
        selected += 1
    return selected


if __name__ == '__main__':
    print("Pair transports", check_edge_returns())
    print("Sphere paths", check_paths())
    print("Circuit groups", check_circuits())
    print("Branching transfers", check_branching_transfer())
