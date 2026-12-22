"""Check the alternating visits and the signed response with arbitrary masks."""

from collections import Counter
from fractions import Fraction
from random import Random

from verify_two_hub_rotations import c, cyc, inv, invert, mul, orbs


def nonsingular(a, binary):
    n = len(a)
    assert all(len(row) == n for row in a)
    a = [list(row) for row in a]
    for i in range(n):
        j = next(j for j in range(i, n) if a[j][i])
        a[i], a[j] = a[j], a[i]
        for j in range(i + 1, n):
            x = Fraction(a[j][i], a[i][i]) if not binary else a[j][i]
            for k in range(i, n):
                a[j][k] -= x * a[i][k]
                if binary:
                    a[j][k] %= 2


def check(t, a, cut, stats):
    n = len(t)
    groups = orbs(t)
    q = len(groups)
    m = [
        [(i not in cut and a[i] == j) - (t[i] == j) - (t[t[i]] == j) for j in range(n)]
        for i in range(n)
    ]
    mi = invert(m)
    if mi is None:
        return
    stats["accepted"] += 1
    paths = []
    for i in sorted(cut):
        p = [a[i]]
        while p[-1] not in cut:
            p.append(a[p[-1]])
        paths.append(p)
    closed = [s for s in orbs(a) if cut.isdisjoint(s)]
    assert sum(map(len, paths + closed)) == n
    src = groups + [(s[-1],) for s in paths]
    tgt = groups + [(s[0],) for s in paths]
    pi = []
    for j, b in enumerate(src):
        w = 3 // len(b) if j < q else 1
        col = [
            -2 * (i == j and i < q) - w * sum(mi[x][y] for x in g for y in b)
            for i, g in enumerate(tgt)
        ]
        assert sum(map(abs, col)) == 1
        pi.append(col.index(1))
    assert sorted(pi) == list(range(len(src)))
    inner = [s for s in orbs(pi) if max(s) < q]

    def alt(seq, group):
        return sum((-1) ** i for i, v in enumerate(seq) if v in group)

    for binary in [True, False]:
        rows = [s[0] for s in inner if binary or not len(s) % 2]
        cols = [s for s in closed if binary or not len(s) % 2]
        mat = [
            [alt(s, groups[i]) % 2 if binary else alt(s, groups[i]) for s in cols]
            for i in rows
        ]
        assert len(mat) == len(cols)
        nonsingular(mat, binary)
    for j, g in enumerate(groups):
        idx = next((s for s in inner if j in s), None)
        if idx is not None:
            for p in paths:
                assert alt(p, g) == -alt(p, groups[pi[j]])
                if alt(p, g):
                    stats["nonzero internal visits"] += 1
            for s in closed:
                assert (alt(s, g) - alt(s, groups[pi[j]])) % 2 == 0
            continue
        assert len(g) == 3
        chain = [j]
        while pi[chain[-1]] < q:
            chain.append(pi[chain[-1]])
        for i, p in enumerate(paths):
            assert alt(p, g) == (pi[chain[-1]] == i + q) * (-1) ** (len(chain) - 1)
        for s in closed:
            assert alt(s, g) % 2 == 0
            if not len(s) % 2:
                assert alt(s, g) == 0
        if not closed:
            for i, b in enumerate(groups):
                # Compute U^t J^{-1} U on paths by expanding the finite series.
                item = (i == j) - sum(
                    (-1) ** (l - k)
                    for p in paths
                    for k, x in enumerate(p)
                    if x in b
                    for l, y in enumerate(p)
                    if y in g and l >= k
                )
                assert item == (-((-1) ** chain.index(i)) if i in chain else 0)
    if not closed:
        stats["path-only"] += 1
    elif paths:
        stats["mixed"] += 1
    return pi


def main():
    stats = Counter()
    t = cyc(6, (0, 1, 2), (3, 4, 5))
    a = cyc(6, (0, 4), (1, 5), (2, 3))
    assert inv(mul(t, a)) == mul(a, inv(t)) and c(mul(a, inv(t))) == 1
    assert check(t, a, {2, 4}, stats)[:2] == [1, 0]
    rng = Random(8213101)
    for n in (3, 4, 5, 6, 7, 8, 9, 12):
        for i in range(150):
            r = n // 3 if i % 3 else rng.randrange(n // 3 + 1)
            t = cyc(n, *(tuple(range(j, j + 3)) for j in range(0, 3 * r, 3)))
            a = tuple(rng.sample(range(n), n))
            cut = set(rng.sample(range(n), rng.randrange(n + 1)))
            check(t, a, cut, stats)
    assert all(stats[key] for key in ("path-only", "mixed", "nonzero internal visits"))
    print(dict(stats))


if __name__ == "__main__":
    main()
