"""Check cubic square and two-leaf eliminations as ordered word identities."""

from itertools import combinations, product

from verify_opposite_quartic_conjugations import chain, inv


def cycle(p, row):
    for i, j in zip(row, row[1:] + row[:1]):
        p[i] = j


def rows(p, q, k):
    return [
        ((p[i], p[p[i]]), (q[j], q[q[j]]))
        for i, j in enumerate(inv(k))
    ]


def expand(p, q, k, sites):
    n = len(p)
    leaf = len(sites) == 1
    extra = 2 if leaf else 6
    new = list(range(n, n + extra))
    pp, qq, kk = [r + new for r in (p, q, k)]
    collapse = list(range(n + extra))
    if leaf:
        y = sites[0]
        a, c = new
        cycle(qq, [a, c, y])
        cycle(kk, [a, c])
        collapse[a] = collapse[c] = y
    else:
        a, c = new[:3], new[3:]
        cycle(pp, a)
        cycle(pp, c)
        for i, e in enumerate(sites):
            cycle(qq, [a[i], c[i], e])
            cycle(kk, [c[i], a[(i + 1) % 3]])
            collapse[a[(i + 2) % 3]] = collapse[c[(i + 1) % 3]] = e

    t = chain(inv(q), p)
    tt = chain(inv(qq), pp)
    for j in range(n):
        i = tt[j]
        while i >= n:
            assert collapse[i] == j
            i = tt[i]
        assert i == t[j]
        assert collapse[qq[j]] == q[j]
    old = rows(p, q, k)
    changed = rows(pp, qq, kk)
    singles = {}
    for i, (left, right) in enumerate(changed):
        if i < n:
            assert tuple(collapse[j] for j in left) == old[i][0]
            assert tuple(collapse[j] for j in right) == old[i][1]
        else:
            if left[0] == right[0]:
                u, v = left[1], right[1]
            else:
                assert left[1] == right[1]
                u, v = left[0], right[0]
            eliminated, retained = (u, v) if u >= n else (v, u)
            assert eliminated >= n and retained < n
            singles[eliminated] = retained
    assert singles == {i: collapse[i] for i in new}


def check_partial_grid():
    used = set(range(8))
    for signs in product([1, -1], repeat=6):
        p = [3 * a + (b + signs[a]) % 3 for a, b in product(range(3), repeat=2)]
        q = [3 * ((a + signs[3 + b]) % 3) + b for a, b in product(range(3), repeat=2)]
        eligible = []
        for i in used:
            b, c = p[i], q[i]
            d = q[b]
            if p[c] == d and {i, b, c, d} <= used:
                eligible.append(({b, c}, {i, b, c, d}))
        for selected in combinations(eligible, 4):
            pairs, boundaries = zip(*selected)
            assert set.union(*pairs) != used or any(
                sum(i in boundary for boundary in boundaries) != 2 for i in used
            )


if __name__ == "__main__":
    p = [1, 3, 6, 0, 4, 2, 5]
    q = [0, 2, 5, 6, 3, 1, 4]
    n = len(p)
    # Test all surviving one-pair matchings, including those on attachment ports.
    for i, j in combinations(range(n), 2):
        k = list(range(n))
        cycle(k, [i, j])
        expand(p, q, k, [0])
        expand(p, q, k, [1, 2, 5])
        expand(q, p, k, [4])
        expand(q, p, k, [0, 1, 3])
    check_partial_grid()
    print("Verified 84 ordered-word and clock substitutions, and 64 grid orientations")
