"""Verify the exact singleton and partial-injection identities."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_three_letter_square_root import c, inv, mul, orbits

G = tuple(permutations(range(3)))
ONE = G[0]


def counts(d, j):
    return c(mul(d, d)), c(mul(inv(d), j)), c(mul(d, j))


def expand(d, j, a):
    x = len(d)
    y = x + 1
    D = list(d) + [y, d[a]]
    D[a] = x
    J = list(j) + [y, a]
    J[a] = x
    h, l, m = counts(d, j)
    assert counts(D, J) == (h, l + 2, m)
    assert len(orbits(D, J)) == len(orbits(d, j))
    return tuple(D), tuple(J)


def ok(d, j, z):
    di = inv(d)
    u = [mul(z[i], z[di[i]]) for i in range(len(j))]
    if any(mul(u[i], z[i]) != mul(z[i], u[j[i]]) for i in range(len(j))):
        return False
    return all(
        mul(*(z[i] for i in h)) == mul(*([u[h[0]]] * ((len(h) + 1) // 2)))
        for h in orbits(j)
    )


def verify_labels(d, j, rng, stats):
    n = len(d)
    small = all(len(h) <= 3 for h in orbits(j))
    fixed = [i for i in range(n) if i == j[i]]
    if not fixed:
        return
    a = fixed[0]
    D, J = expand(d, j, a)
    ds = list(d)
    rng.shuffle(fixed)
    for i, h in enumerate(fixed):
        ds[h] = d[fixed[i - 1]]
    ds = tuple(ds)
    labels = (
        product(G, repeat=n)
        if n <= 3
        else [(ONE,) * n] + [tuple(rng.choices(G, k=n)) for _ in range(10)]
    )
    for z in labels:
        test = ok(d, j, z)
        w = tuple(z[i] for i in inv(d))
        assert test == ok(ds, j, tuple(w[t] for t in ds))
        if small:
            assert test == all(
                w[i] == ONE if j[i] == i else w[d[i]] == mul(w[j[j[i]]], w[j[i]])
                for i in range(n)
            )
        zz = z + (ONE, z[a])
        assert test == ok(D, J, zz)
        if n <= 3:
            for x, y in product(G, repeat=2):
                assert ok(D, J, z + (x, y)) == (test and x == ONE and y == z[a])
        stats["label tests"] += 1


def first_return(d, j):
    active = [i for i, t in enumerate(j) if i != t]
    D = []
    for i in active:
        k = d[i]
        while j[k] == k:
            k = d[k]
        D.append(active.index(k))
    return tuple(D), tuple(active.index(j[i]) for i in active)


def check(d, j, rng, stats):
    h, l, m = counts(d, j)
    cycles = orbits(d)
    n = len(d)
    if len(orbits(d, j)) > 1:
        return
    stats["transitive"] += 1
    D, J = first_return(d, j)
    if not D:
        assert (h + l + m == n + 2) == (n <= 2)
        return
    assert len(orbits(D, J)) == 1
    H = mul(D, D)
    L = mul(inv(D), J)
    states = orbits(H, L)
    o = len(states)
    assert counts(D, J) == (c(H), l, m)
    twice = len(D) + 2 * o - l - m - c(H)
    assert twice >= 0 and twice % 2 == 0
    rhs = twice // 2
    for r in cycles:
        s = sum(i == j[i] for i in r)
        rhs += s // 2 + int(s % 2 and (len(r) - s) % 2 == 0)
    assert (h + l + m == n + 2) == (o - 1 == rhs)
    assert o - 1 <= min(c(D) - 1, sum(len(r) % 2 == 0 for r in orbits(D)))
    if h + l + m == n + 2:
        stats["passes"] += 1
        assert min(sum(i == j[i] for i in r) for r in cycles) <= 1
        if o > 1:
            stats["multiple residual orbits"] += 1
    if n < 4 or rng.randrange(15) == 0:
        verify_labels(d, j, rng, stats)


def make_j(parts):
    out = []
    for p in parts:
        a = len(out)
        out.extend(list(range(a + 1, a + p)) + [a])
    return tuple(out)


def main():
    stats = Counter()
    rng = Random(45)
    for parts in [
        (1,),
        (1, 1),
        (1, 1, 1),
        (3, 1),
        (3, 1, 1),
        (3, 1, 1, 1),
        (3, 3, 1),
        (5, 1),
        (5, 3, 1, 1),
    ]:
        j = make_j(parts)
        n = len(j)
        if n <= 7:
            cases = permutations(range(n))
        else:
            cases = (tuple(rng.sample(range(n), n)) for _ in range(300))
        for d in cases:
            check(d, j, rng, stats)
    assert stats["multiple residual orbits"]
    print(dict(stats))


if __name__ == "__main__":
    main()
