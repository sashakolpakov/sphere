"""Common prefix, two stars, and transposition of positive systems."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_alternating_circuit_lift import circuits
from verify_alternating_circuit_lift import test as check_lift
from verify_five_directed_returns import parts, plane
from verify_four_block_full_return import chart, path
from verify_signed_coset_intersections import smith
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def full_cycle(a, b):
    n = len(a)
    rem = mul(inv(a), b)
    current = a
    for row in parts(rem):
        for h in reversed(row[1:]):
            swap = perm(n, (row[0], h))
            if cycles(mul(current, swap)) < cycles(current):
                current = mul(current, swap)
    assert cycles(current) == 1 and plane(current, a) and plane(current, b)
    return current


def satisfies(u, v, x):
    return all(x[i] == x[u[i]] for i in u) and all(
        path(*(x[i] for i in row)) == perm(3) for row in parts(v)
    )


def transpose(u, v, x):
    f = {0: perm(3)}
    pending = [0]
    second = mul(u, v, inv(u))
    assert plane(v, second) and transitive(v, second)
    for i in pending:
        for j in (v[i], second[i]):
            val = path(f[i], x[i])
            if j not in f:
                pending.append(j)
                f[j] = val
            assert f[j] == val
    y = tuple(path(f[i], inv(f[u[i]])) for i in range(len(u)))
    assert satisfies(v, u, y)
    return y


def check(a, w, stats):
    n = len(a)
    m = cycles(a)
    if cycles(w) != m:
        return
    b = mul(w, a, inv(w))
    if not transitive(a, b) or not plane(a, b):
        return
    L = full_cycle(a, b)
    T = L + tuple(n + i for i in inv(a))
    P = tuple(n + i for i in range(n)) + perm(n)
    J = tuple(n + i for i in inv(w)) + w
    assert chart(P, T) and chart(J, T)
    assert sorted(sorted(x) for x, y in circuits(P, J)) == sorted(
        sorted(r) for r in parts(w)
    )
    incidence = [[len(set(u) & set(v)) for v in parts(w)] for u in parts(a)]
    smith_form = smith(incidence)
    if len(smith_form) != m:
        return
    stats["nonsingular"] += 1
    if all(v % 2 for v in smith_form) and stats["lift", n] < 2:
        check_lift(T, P, J)
        stats["lift"] += 1
        stats["lift", n] += 1

    if stats["nonsingular", n] >= 10:
        return
    stats["nonsingular", n] += 1
    for u, v in [(a, w), (w, a)]:
        unroll = {i: j for j, row in enumerate(parts(u)) for i in row}
        for values in product(permutations(range(3)), repeat=m):
            x = tuple(values[unroll[i]] for i in range(n))
            if not satisfies(u, v, x):
                continue
            y = transpose(u, v, x)
            assert transpose(v, u, y) == x
            z = x if u == w else y
            assert path(*(z[i] for i in parts(L)[0])) == perm(3)
            labels = z + tuple(map(inv, z))
            assert all(labels[i] == inv(labels[p[i]]) for i in P for p in (P, J))
            assert all(path(*(labels[i] for i in row)) == perm(3) for row in parts(T))
            stats["round trips"] += 1
            if any(path(g, h) != path(h, g) for g in values for h in values):
                stats["noncommuting"] += 1
            if any(h != perm(3) for h in x):
                stats["nontrivial"] += 1


def main():
    rng = Random(2709)
    stats = Counter()
    for g, h in [(1, 0), (1, 1), (2, 0), (2, 1), (2, 2), (3, 1)]:
        n = 3 * g + 2 * h
        a = perm(
            n,
            *(tuple(range(i, i + 3)) for i in range(0, 3 * g, 3)),
            *((i, i + 1) for i in range(3 * g, n, 2)),
        )
        for _ in range(1500):
            check(a, tuple(rng.sample(range(n), n)), stats)
    assert stats["noncommuting"] and stats["lift"] == 12
    print(dict(stats))


if __name__ == "__main__":
    main()
