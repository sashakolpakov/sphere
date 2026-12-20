"""Check primitive slopes by composing actual changes on permutations and S3 labels."""

from itertools import product
from math import gcd
from random import Random

from verify_alternating_paired_products import back, read, table
from verify_parallel_coset_expansion import (
    expand,
    first_return,
    orbits,
    perm,
    plane,
    power,
)


def W(r, x, i):
    return table[x[r[i]]][back[x[i]]]


def squares(r, p, x):
    return all(table[x[i]][x[r[j]]] == table[x[r[i]]][x[j]] for i, j in enumerate(p))


def word(r, x, cycle, a, b):
    w = W(r, x, cycle[0])
    c = read(x[i] for i in cycle)
    assert table[w][c] == table[c][w]
    # Every S3 element has order dividing six.
    return table[power(w, a % 6)][power(c, b % 6)]


def operations(a, b):
    assert gcd(a, b) == 1
    yield "local", 1
    u, v = a, b
    if not v:
        yield "double", 1
        yield "finish", 0
        return
    while abs(v) > 1:
        sign = 1 if u * v > 0 else -1
        if abs(u) > abs(v):
            yield "local", 2 + sign
            u -= sign * v
        else:
            yield "double", sign
            v -= sign * u
    yield "finish", 1 + u * v


def charge(l, a, b):
    cost = l
    for op, j in operations(a, b):
        if op == "local":
            cost += 4 + abs(j)
        elif op == "double":
            cost += 2 + abs(1 + j)
        else:
            cost += abs(j)
    # Sum the quotients independently of the unit-change implementation.
    u, v = abs(a), abs(b)
    count = 0
    while v:
        count += u // v
        u, v = v, u % v
    assert cost <= 10 * (l + count)
    return cost


def local(r, p, path, states, shifts, k):
    n = len(r)
    e, f, g, s = range(n, n + 4)
    i = path[0]
    for x in states:
        w = W(r, x, i)
        c = read(x[j] for j in path)
        a, b = table[power(w, -k)][back[c]], table[power(w, 1 - k)][back[c]]
        # Solve the two new squares and the integer word directly.
        candidates = []
        for j, z in product(range(6), repeat=2):
            if (
                table[j][z] == table[z][j]
                and table[w][j] == z
                and read([power(w, k), c, j]) == 0
            ):
                candidates.append((j, z))
        assert candidates == [(a, b)]
        x.extend([a, b, w, 0])
    r = r + (f, e, s, g)
    p = list(p) + [i, g, f, s]
    p[path[-1]] = e
    shifts[i] = k
    shifts[s] = 0
    return r, tuple(p), [f, g]


def double(r, p, path, states, shifts, sign):
    # Old names on the continuing cycle, physically second at the origin.
    r1, p1, bundles = expand(r, p, path[1:] + path[:1], 2)
    i = path[0]
    fixed = bundles[i][0]
    assert fixed >= len(p)
    half = len(path) // 2
    shifts[fixed] = half + sign
    for x in states:
        d = word(r, x, path, half, 1)
        # All six possible initial first-slot differences. Exactly one
        # satisfies the prescribed integer shift on the auxiliary cycle.
        possible = []
        for initial in range(6):
            y = x + [0] * len(path)
            A = initial
            for v in path:
                j, k = bundles[v]
                y[j] = x[v]
                y[k] = table[A][x[v]]
                B = table[W(r, x, v)][back[A]]
                A = read((back[y[k]], B, y[k]))
            if not squares(r1, p1, y):
                continue
            assert A == initial
            lifted = [fixed]
            while p1[lifted[-1]] != fixed:
                lifted.append(p1[lifted[-1]])
            if word(r1, y, lifted, shifts[fixed], 1) == 0:
                possible.append((initial, y))
        assert len(possible) == 1 and possible[0][0] == power(d, -sign)
        x[:] = possible[0][1]
    return r1, p1, path


def verify(R, states, a, b):
    n = len(R)
    path = list(range(n))
    r, p = R, perm(n, tuple(path))
    assert plane(r, p)
    before = [word(R, x, path, a, b) == 0 for x in states]
    shifts = {}
    for op, j in operations(a, b):
        if op == "finish":
            shifts[path[0]] = j
            break
        action = local if op == "local" else double
        r, p, path = action(r, p, path, states, shifts, j)
        assert plane(r, p)
        assert all(squares(r, p, x) for x in states)
        assert all(p[i] == v for i, v in zip(path, path[1:] + path[:1], strict=True))
    assert tuple(first_return(r, n)) == R
    assert tuple(first_return(p, n)) == perm(n, tuple(range(n)))
    assert len(p) + sum(map(abs, shifts.values())) == charge(n, a, b)
    for orbit in orbits(p):
        (k,) = shifts.keys() & set(orbit)
        index = orbit.index(k)
        orbit = orbit[index:] + orbit[:index]
        passed = [word(r, x, orbit, shifts[k], 1) == 0 for x in states]
        if k == path[0]:
            assert passed == before
        else:
            assert all(passed)


def main():
    rng = Random(8814)
    examples = [(1, 0), (-1, 0), (0, 1), (7, 4), (-3, 2), (1, -3), (9, -5), (2, 7)]
    seen = False
    for R in [(0,), (1, 0, 3, 2), (1, 3, 4, 0, 2)]:
        n = len(R)
        p = perm(n, tuple(range(n)))
        models = [x for x in product(range(6), repeat=n) if squares(R, p, x)]
        seen |= any(table[v][w] != table[w][v] for x in models for v in x for w in x)
        for a, b in examples:
            sample = rng.sample(models, min(10, len(models)))
            verify(R, [list(x) for x in sample], a, b)
    assert seen
    a, b = 1, 1
    for _ in range(95):
        a, b = a + b, a
    assert b > 10**19
    verify((0,), [[i] for i in range(6)], a, b)
    for _ in range(500):
        a, b = rng.randint(-500, 500), rng.randint(-100, 100)
        g = gcd(a, b)
        if g:
            charge(rng.randint(1, 80), a // g, b // g)
    print(
        "Checked signed and zero slopes, rotations, S3 labels, inverse names and cost."
    )


if __name__ == "__main__":
    main()
