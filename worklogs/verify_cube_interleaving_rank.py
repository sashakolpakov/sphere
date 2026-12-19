"""Test the interleaving inequalities and the exceptional three-class characters."""

from fractions import Fraction
from itertools import permutations
from random import Random

from verify_seven_block_lifts import cycles, inverse, mul, orbit_count


def nullity(a, c, s):
    n = len(a)
    pivots = {}
    ci = inverse(c)
    for i in range(n):
        row = [Fraction(int(i == j)) for j in range(n)]
        for j in (a[i], a[s[i]], a[ci[s[i]]], ci[ci[s[i]]]):
            row[j] -= 1
        for k in range(n):
            if not row[k]:
                continue
            if k in pivots:
                row = [z - row[k] * v for z, v in zip(row, pivots[k], strict=True)]
            else:
                pivots[k] = [v / row[k] for v in row]
                break
    return n - len(pivots)


def graph(b, c):
    q = mul(c, c, c)
    vertex = {}
    for i in range(len(b)):
        if i in vertex:
            continue
        todo = [i]
        while todo:
            j = todo.pop()
            if j not in vertex:
                vertex[j] = i
                todo.extend([q[j], b[j]])
    triples = [
        tuple(vertex[i] for i in row[:3]) for row in cycles(c) if len(row) % 3 == 0
    ]
    t = len(triples)
    assert len(cycles(q)) == len(cycles(c)) + 2 * t
    d = 2 * t + 1 - len(set(vertex.values()))
    assert d >= 0
    exceptional = False
    for j, row in enumerate(triples):
        if len(set(row)) < 3:
            continue
        adjacent = {i: {i} for i in set(vertex.values())}
        for k, other in enumerate(triples):
            if k != j:
                for u in other:
                    adjacent[u].update(other)
        if not any(adjacent[u] & adjacent[v] for u, v in permutations(row, 2)):
            assert t == 1 and d == 0 and len(cycles(q)) == 3
            exceptional = True
    assert exceptional or t <= 3 * d
    return q, t, d, exceptional


def check(a, b, s):
    c = mul(inverse(s), b)
    if mul(s, a, inverse(s)) != mul(c, c, a, c) or orbit_count(b, c) > 1:
        return 0
    u = mul(inverse(c), a, c)
    q, t, d, exceptional = graph(b, c)
    assert q == mul(b, u, inverse(b), inverse(u))
    beta = nullity(a, c, s)
    assert d <= orbit_count(u, q) - len(cycles(c)) <= beta
    assert t <= 3 * beta
    if exceptional:
        assert beta >= 2
    if beta == 0:
        assert t == 0 and orbit_count(b, u) == 1
    return 1


def main():
    ntests = 0
    for n in range(1, 7):
        z = tuple(range(1, n)) + (0,)
        ss = [
            s
            for s in permutations(range(n))
            if all(3 % len(row) == 0 for row in cycles(s))
        ]
        for a in permutations(range(n)):
            b = mul(inverse(a), z)
            if len(cycles(a)) + len(cycles(b)) == n + 1:
                for s in ss:
                    ntests += check(a, b, s)
    assert check((1, 2, 0), (0, 1, 2), (1, 2, 0))
    rng = Random(130467)
    extra = 0
    for n in range(3, 49):
        for _ in range(16):
            s = list(range(n))
            for i, j, k in zip(*[iter(rng.sample(s, n))] * 3):
                s[i], s[j], s[k] = j, k, i
            c = tuple(rng.sample(range(n), n))
            b = mul(s, c)
            if orbit_count(b, c) == 1:
                graph(b, c)
                extra += 1
    print(
        f"Checked both ranks on {ntests} small inputs and short cycles on {extra} more connected pairs."
    )


if __name__ == "__main__":
    main()
