"""Independent checks of the number of usable cubic cycle words."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_ternary_cubic import cycles, extend, inv, mul, perm, rank
from verify_transport_folds import connected


def parts(*perms):
    n = len(perms[0])
    lab = list(range(n))
    for p in perms:
        for i, j in enumerate(p):
            x, t = lab[i], lab[j]
            if x != t:
                lab = [x if v == t else v for v in lab]
    return lab


def count(p):
    return len(list(cycles(p)))


def complement(a, b, m):
    lab = list(range(2 * len(a)))
    for row in cycles(m):
        x = lab[a[row[0]]]
        t = lab[len(a) + b[row[0]]]
        if x == t:
            yield row
        else:
            lab = [x if v == t else v for v in lab]


def check(y, z, k, j, stats, words=False, expressions=None):
    n = len(y)
    assert connected(k, z) and mul(k, k) == mul(y, k, z)
    lab = parts(y, z)
    d = len(set(lab))
    pins = []
    for i, jj in enumerate(k):
        x, t = lab[i], lab[jj]
        if x != t:
            lab = [x if v == t else v for v in lab]
            pins.append((i + 1,))
    assert len(pins) == d - 1
    c = mul(inv(y), k)
    v = mul(inv(z), k)
    m = mul(inv(j), k)
    w = mul(inv(y), z)
    assert count(c) + count(v) + count(w) == n + 2 * d
    g = len(set(parts(c, v)))
    assert g == len(set(parts(c, v, m)))
    ac = parts(c, m)
    bc = parts(v, m)
    a, b = len(set(ac)), len(set(bc))
    beta = count(m) - a - b + g
    cols = [(i + 1, k[i] + 1, z[i] + 1) for i in range(n)] + pins
    base = rank(n, cols)

    def rows(p):
        return [tuple(i + 1 for i in xs) for xs in cycles(p)]

    assert rank(n, cols + rows(c) + rows(v)) == base
    full = rank(n, cols + rows(m))
    assert full - base <= beta <= g - d <= n - base
    keep = list(complement(ac, bc, m))
    assert len(keep) == beta

    def plane(x):
        return count(x) + count(m) + count(mul(x, inv(m))) == n + 2 * len(
            set(parts(x, m))
        )

    assert (plane(c) and plane(v)) == (beta == g - d)
    stats["checked"] += 1
    if d > 1:
        stats["disconnected coefficients"] += 1
    if g > d and full == n:
        stats["full after repair"] += 1
    if beta < g - d:
        stats["insufficient"] += 1

    if words and beta == g - d:
        group = list(permutations(range(3)))
        one = tuple(range(3))
        assignments = product(group, repeat=n)
        if expressions is not None:

            def evaluate(x, t):
                return tuple(
                    mul(
                        *[
                            x
                            if i == 1
                            else inv(x)
                            if i == -1
                            else t
                            if i == 2
                            else inv(t)
                            for i in w
                        ],
                        one,
                    )
                    for w in expressions
                )

            assignments = (evaluate(x, t) for x, t in product(group, repeat=2))
        for u in assignments:
            if any(u[x - 1] != one for (x,) in pins):
                continue
            if any(mul(u[i], u[k[i]]) != u[z[i]] for i in range(n)):
                continue

            def clear(sets, u=u):
                return all(mul(*(u[i] for i in xs)) == one for xs in sets)

            assert clear(cycles(c)) and clear(cycles(v))
            assert clear(keep) == clear(cycles(m))
            if any(mul(x, t) != mul(t, x) for x in u for t in u):
                stats["noncommuting"] += 1


def counts(y, z, k, j):
    c = mul(inv(y), k)
    v = mul(inv(z), k)
    m = mul(inv(j), k)
    return [len(set(parts(x, t))) for x, t in ((c, m), (v, m), (c, v))] + [count(m)]


def main():
    rng = Random(723)
    stats = Counter()
    y = perm(5, (1, 2), (3, 4))
    z = perm(5, (0, 3, 4, 1))
    k = perm(5, (0, 2, 3, 4))
    j = perm(5, (3, 4))
    check(y, z, k, j, stats, True)
    # These substitutions leave a cyclic quotient of order three after repair.
    check(
        (9, 8, 1, 4, 3, 10, 6, 7, 0, 2, 5),
        (3, 8, 7, 6, 4, 1, 10, 2, 0, 9, 5),
        (6, 2, 9, 3, 10, 7, 4, 1, 0, 8, 5),
        (7, 8, 1, 3, 4, 10, 6, 2, 0, 9, 5),
        stats,
        True,
        [[1], [-2], [2], [-1], [1, 1], [-2, -2, -2], [-1, -1], [2, 2], [], [2], []],
    )
    check(
        (2, 1, 5, 4, 6, 7, 0, 3, 8),
        (7, 3, 2, 4, 6, 5, 0, 8, 1),
        (8, 2, 6, 4, 1, 3, 0, 5, 7),
        (7, 1, 2, 4, 6, 5, 0, 3, 8),
        stats,
        True,
        [[-2, -1, -2], [-1], [1], [], [1], [1, 2, 2], [], [-2, -1], [2]],
    )
    assert stats["noncommuting"]
    # A cyclic permutation action of the original infinite cyclic group.
    for q in range(2, 9):

        def lift(t, shift=(0,) * 5, q=q):
            return tuple(
                (a + shift[i]) % q * 5 + t[i] for a in range(q) for i in range(5)
            )

        up = lift(y), lift(z), lift(k, (2, 1, -2, 0, -1)), lift(j)
        check(*up, stats)
        a, b, g, f = counts(y, z, k, j)
        aa, bb, gg, ff = counts(*up)
        assert q * f - ff == 2 * (q * a - aa) == 2 * (q * b - bb)
        assert q * g - gg == q - 1

    for n in range(3, 12):
        for _ in range(3500):
            p, q = (tuple(rng.sample(range(n), n)) for _ in range(2))
            y = mul(q, p, inv(q))
            z = mul(inv(p), q, p)
            if count(y) + count(z) + count(mul(inv(y), z)) != n + 2 or not connected(
                y, z
            ):
                continue
            k = mul(q, p)
            j, _ = extend(y, z, rng)
            check(y, z, k, j, stats)
    print("Verified cubic repair bounds", dict(stats))
    assert stats["insufficient"] and stats["full after repair"]


if __name__ == "__main__":
    main()
