"""Check sheet-rooted sphere counts for the order-two granny-knot orbifold.

Run with standard Python: python3 -B worklogs/verify_granny_knot_sphere_subgroups.py
"""

from fractions import Fraction
from itertools import permutations, product
from math import factorial


def coefficients(limit):
    def square(values, n):
        return sum(values[i] * values[n - i] for i in range(n + 1))

    single, double = [1] + [0] * limit, [0] * (limit + 1)
    for n in range(1, limit + 1):
        single[n] = double[n - 2] if n >= 2 else 0
        double[n] = 2 * single[n - 1] + square(double, n - 4)
    return [square(single, n - 1) + square(double, n - 2) for n in range(limit + 1)]


def components(generators):
    seen, rows = set(), []
    for first in range(len(generators[0])):
        if first in seen:
            continue
        row = [first]
        seen.add(first)
        for i in row:
            for p in generators:
                dest = p[i]
                if dest not in seen:
                    seen.add(dest)
                    row.append(dest)
        rows.append(row)
    return rows


def unrooted_key(generators):
    """Canonical generator table for a transitive action, using all possible roots."""
    degree = len(generators[0])
    candidates = []
    for root in range(degree):
        rows, indices = [root], {root: 0}
        table = []
        for i in rows:
            for p in generators:
                j = p[i]
                if j not in indices:
                    indices[j] = len(rows)
                    rows.append(j)
                table.append(indices[j])
        assert len(rows) == degree
        candidates.append(tuple(table))
    return min(candidates)


def row_rank(rows, prime):
    basis = {}
    for row in rows:
        v = [x % prime for x in row]
        for i in range(len(v)):
            coefficient = v[i]
            if not coefficient:
                continue
            if i not in basis:
                scale = pow(coefficient, -1, prime)
                basis[i] = [(scale * x) % prime for x in v]
                break
            v = [(a - coefficient * b) % prime for a, b in zip(v, basis[i])]
    return len(basis)


def filled_betti(generators):
    """Schreier 2-complex, including every fixed-meridian filling."""
    degree = len(generators[0])
    words = ((0, 0), (1, 1, 1), (2, 2, 2), (0, 1, 0, 1), (0, 2, 0, 2))
    rows = []
    for s in range(degree):
        for word in words + (((0,),) if generators[0][s] == s else ()):
            row = [0] * (3 * degree)
            v = s
            for j in word:
                row[3 * v + j] += 1
                v = generators[j][v]
            assert v == s
            rows.append(row)
    return tuple(2 * degree + 1 - row_rank(rows, p) for p in (2, 3))


def census(degree):
    sheet_rooted = Fraction(0)
    seen = set()
    for t in range(1 + degree // 2):
        mu = tuple(i ^ 1 if i < 2 * t else i for i in range(degree))
        rotations = [
            a
            for a in permutations(range(degree))
            if all(a[a[a[i]]] == i and mu[a[mu[a[i]]]] == i for i in range(degree))
        ]
        orbit_sizes = {a: list(map(len, components((mu, a)))) for a in rotations}
        named_spheres = 0
        for a, b in product(rotations, repeat=2):
            generators = mu, a, b
            if len(components(generators)) != 1:
                continue
            pieces = orbit_sizes[a] + orbit_sizes[b]
            cycle_rank = (degree - t) - len(pieces) + 1
            lens_count = pieces.count(2)
            key = unrooted_key(generators)
            if key not in seen:
                assert filled_betti(generators) == (cycle_rank, cycle_rank + lens_count)
                seen.add(key)
            if cycle_rank == 0 and lens_count == 0:
                named_spheres += 1
        meridian_centralizer = 2**t * factorial(t) * factorial(degree - 2 * t)
        sheet_rooted += Fraction(degree * named_spheres, meridian_centralizer)
    assert sheet_rooted.denominator == 1
    return int(sheet_rooted)


def path_action(signs):
    k = len(signs)
    mu, a, b = (list(range(3 * k + 1)) for _ in range(3))
    for i, sign in enumerate(signs, 1):
        u, v = k + 2 * i - 1, k + 2 * i
        mu[u], mu[v] = v, u
        a[i - 1], a[u], a[v] = u, v, i - 1
        if sign < 0:
            u, v = v, u
        b[i], b[u], b[v] = u, v, i
    return mu, a, b


def main():
    counts = coefficients(32)
    for d in range(1, 10):
        assert census(d) == counts[d]
    print("Rooted counts, degrees 1 through 9:", counts[1:10])
    for k in range(1, 7):
        keys = set()
        for signs in product((-1, 1), repeat=k):
            generators = path_action(signs)
            assert len(components(generators)) == 1
            keys.add(unrooted_key(generators))
        assert len(keys) == 2**k
    for k in (3, 4, 6, 9, 10, 12):
        for choices in product((0, 1), repeat=(k - 3) // 3):
            signs = [1, -1, 1]
            for choice in choices:
                signs.extend((-1, -1, 1) if choice else (1, 1, 1))
            signs.extend([1] * (k - len(signs)))
            mu, a, b = path_action(signs)
            h = tuple(a[j] for j in b)
            rows = components((h,))
            lengths = list(map(len, rows))
            assert lengths.count(5) == 1 and set(lengths) <= {1, 2, 3, 5, 7}
            (support,) = (set(row) for row in rows if len(row) == 5)
            assert support == {1, k + 2, k + 3, 2, k + 5}
            assert all(support.intersection(p[i] for i in support) for p in (mu, a, b))
    print(
        "All path phase words distinct through length 6; 5-cycle supports and block witnesses checked at six lengths"
    )


if __name__ == "__main__":
    main()
