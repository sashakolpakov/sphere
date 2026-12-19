"""Trace four first-return families in F(y,s,a) and test explicit block quotients.

Run python3 -B worklogs/verify_four_return_descent.py from the repository root.
"""

from collections import Counter

Y, S, A = 1, 2, 3
Z = (-A, -A, -Y, A, A, -S, -A)
WORDS = ((S,), Z, (-Y,), (Y, *(-x for x in reversed(Z)), -S))
PRIMES = (2, 3, 5)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def rank(rows, p):
    pivots = {}
    for row in rows:
        r = [x % p for x in row]
        while any(r):
            j = next(i for i, x in enumerate(r) if x)
            if j not in pivots:
                pivots[j] = [x * pow(r[j], -1, p) % p for x in r]
                break
            r = [(x - r[j] * y) % p for x, y in zip(r, pivots[j], strict=True)]
    return len(pivots)


def tree(gens):
    """Use positive directed edges of a Schreier spanning tree."""
    reached, order, edges = {0}, [0], set()
    for i in order:
        for name, perm in gens.items():
            j = perm[i]
            if j not in reached:
                reached.add(j)
                order.append(j)
                edges.add((name, i))
    assert len(order) == len(next(iter(gens.values())))
    return edges


def verify(y, s, a):
    k = len(y)
    basis = {Y: y, S: s, A: a}
    steps = basis | {-g: inverse(p) for g, p in basis.items()}
    omitted = tree(basis)
    columns = [(g, i) for g in basis for i in range(k) if (g, i) not in omitted]
    assert len(columns) == 2 * k + 1

    def trace(word, i, counts):
        # Algebraic words act rightmost first. A backward step uses the
        # positive edge based at its arrival, with coefficient -1.
        for g in reversed(word):
            j = steps[g][i]
            counts[abs(g), i if g > 0 else j] += 1 if g > 0 else -1
            i = j
        return i

    z = tuple(trace(Z, i, Counter()) for i in range(k))
    tree({S: s, 4: z, Y: y})
    si = inverse(s)
    assert all(a[a[i]] == y[a[a[z[a[s[i]]]]]] for i in range(k))
    returns = []
    for word in WORDS:
        unused = set(range(k))
        while unused:
            start = i = min(unused)
            row = Counter()
            while i in unused:
                unused.remove(i)
                i = trace(word, i, row)
            assert i == start
            returns.append([row[e] for e in columns])
    assert len(returns) == 2 * k + 2

    # Independently abelianize the five occurrences of equation (2).
    direct = []
    for i in range(k):
        j = z[a[i]]
        row = [0] * k
        for x in (i, j, a[j]):
            row[x] += 1
        for x in (si[i], a[si[i]]):
            row[x] -= 1
        direct.append(row)
    defect = tuple(k - rank(direct, p) for p in PRIMES)
    assert defect == tuple(len(columns) - rank(returns, p) for p in PRIMES)
    return defect


def quotient(p, d):
    """The blocks are residues modulo d. Check every name, not just representatives."""
    q = tuple(p[i] % d for i in range(d))
    assert sorted(q) == list(range(d)) and all(
        x % d == q[i % d] for i, x in enumerate(p)
    )
    return q


if __name__ == "__main__":
    identity = tuple(range(12))
    fixtures = [
        # y, s, a, proper block degrees, expected coranks in characteristics 2,3,5.
        (identity, (*range(1, 12), 0), identity, (2, 3, 4, 6), (0, 0, 0)),
        ((0, 3, 2, 1), (1, 0, 3, 2), (0, 3, 2, 1), (2,), (0, 0, 0)),
        ((1, 0, 3, 2), (1, 0, 3, 2), (0, 3, 2, 1), (2,), (0, 1, 1)),
        ((0, 1, 5, 3, 4, 2), (0, 1, 5, 3, 4, 2), (1, 2, 0, 4, 5, 3), (3,), (0, 0, 0)),
        ((0, 2, 1, 3, 5, 4), (0, 1, 5, 3, 4, 2), (1, 3, 2, 4, 0, 5), (3,), (2, 0, 0)),
        ((1, 0, 5, 4, 3, 2), (0, 2, 1, 3, 5, 4), (4, 5, 3, 1, 2, 0), (3,), (2, 1, 0)),
        ((1, 2, 0, 4, 5, 3), (0, 1, 5, 3, 4, 2), (1, 5, 0, 4, 2, 3), (3,), (2, 2, 2)),
    ]
    stats = Counter()
    for y, s, a, degrees, expected in fixtures:
        upper = verify(y, s, a)
        assert upper == expected
        stats["actions"] += 1
        for degree in degrees:
            lower = verify(*(quotient(g, degree) for g in (y, s, a)))
            stats["quotients"] += 1
            for top, bottom in zip(upper, lower, strict=True):
                assert bottom <= top
                stats["rank passes descending"] += top == 0
                stats["strict defect drops"] += bottom < top
    assert stats["rank passes descending"] and stats["strict defect drops"]
    print(dict(stats))
