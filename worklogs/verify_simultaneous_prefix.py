"""Simultaneous splitting on cosets and comparison of the two group tests."""

from functools import lru_cache
from itertools import pairwise, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_register_first_return import hom
from verify_residue_complements import clock, cycles, inv, length, mul, prefix
from verify_signed_dual_pair import count, cycle_names
from verify_twin_tour import rank


@lru_cache(None)
def parts(n):
    if n == 0:
        return ((),)
    ans = []
    for j in range(n):
        for l, r in product(parts(j), parts(n - j - 1)):
            z = [0] + [t + 1 for t in l] + [t + 1 + j for t in r]
            z[j], z[0] = z[0], z[j]
            ans.append(tuple(z))
    return tuple(ans)


def pp(p, goal):
    rows = cycles(p)

    def gen(i, t):
        if i == len(rows):
            if t == 0:
                yield tuple(ans)
            return
        if t < 0:
            return
        c = rows[i]
        for z in parts(len(c)):
            if length(z) > t:
                continue
            for j, q in enumerate(z):
                ans[c[j]] = c[q]
            yield from gen(i + 1, t - length(z))

    ans = list(range(len(p)))
    yield from gen(0, goal)


def signed_rows(u, x, y):
    s = cycle_names(x)
    ids = sorted(set(s))
    a = [ids.index(j) + 1 for j in s]
    return [[a[i], -a[u[i]], a[j], -a[u[j]]] for i, j in cycles(y)]


def reduced(b, c, x, u, y):
    v = cycle_names(b)
    labels = {i: j for j, row in enumerate(cycles(mul(u, y))) for i in row}
    words = {v[0]: []}
    todo = [v[0]]
    for t in todo:
        for i, j in enumerate(x):
            if v[i] != t or v[j] in words:
                continue
            w = words[t] + [-labels[i], labels[j]]
            words[v[j]] = [h for h in w if h]
            todo.append(v[j])
    assert len(words) == count(b)
    return [
        words[v[i]] + [-t for t in reversed(words[v[j]])]
        for row in cycles(c)
        for i, j in pairwise(row)
    ]


def check(u, x, y, force=False):
    m = len(x) // 2
    rows = signed_rows(u, x, y)
    binary = (
        rank(
            [
                sum(
                    (row.count(i) + row.count(-i)) % 2 << (i - 1)
                    for i in range(1, m + 1)
                )
                for row in rows
            ]
        )
        == m - 1
    )
    if not binary and not force:
        return 0, 0
    corners = (u, mul(x, u), mul(u, y), mul(x, u, y))
    full = sum(map(count, corners)) == 2 * m + 4
    if not binary:
        v, d, f, h = map(count, corners)
        full = full and v == h and d == f
    found = 0
    checked = 0
    for b in pp(u, m - 1):
        assert prefix(b, u)
        p, q = mul(x, b), mul(y, b)
        if count(p) != 1 or count(q) != 1:
            continue
        found = 1
        if not full:
            break
        k = m + 1 - count(u)
        c = mul(inv(u), b)
        assert length(c) == k and mul(b, inv(c)) == u
        assert count(mul(p, inv(c), q, inv(b))) == m + 1 - k
        assert all(prefix(g, h) for g in (b, c) for h in (p, q))
        small = reduced(b, c, x, u, y)
        assert len(small) == k
        big = rows + [[1]]
        assert hom(m, big, {}) == hom(k, small, {})
        if k:
            assert invariants(m, big) == invariants(k, small)
        else:
            assert invariants(m, big) == (0, [])
        checked += 1
        if checked == 5:
            break
    assert found or not binary
    return found, checked


def main():
    rng = Random(831)
    result = []
    for m in range(1, 7):
        n = 2 * m
        x = tuple(i ^ 1 for i in range(n))
        y = tuple((i + 1 if i % 2 else i - 1) % n for i in range(n))
        for j in range(40):
            u = tuple(rng.sample(range(n), n))
            if j % 2:
                y = mul(u, x, inv(u))
            result.append(check(u, x, y, force=m < 5))
        if m <= 5:
            for b in pp(clock(n), m - 1):
                if count(mul(x, b)) == 1 and count(mul(y, b)) == 1:
                    result.append(check(b, x, y, True))
    u, x, y = (0, 3, 1, 2), (1, 0, 3, 2), (3, 2, 1, 0)
    assert hom(2, signed_rows(u, x, y) + [[1]], {}) == 6
    assert check(u, x, y, True)[1]
    for a in [(6, 0, 8, 2, 7, 5, 9, 1, 3, 4), (2, 3, 8, 1, 6, 11, 9, 7, 10, 4, 0, 5)]:
        n = len(a)
        x = tuple(i ^ 1 for i in range(n))
        y = tuple((i + 1 if i % 2 else i - 1) % n for i in range(n))
        for u in (a, mul(x, a), mul(a, y), mul(x, a, y)):
            r = check(u, x, y)
            assert r[1]
            result.append(r)
    print(
        sum(s for s, t in result),
        "simultaneous splits and",
        sum(t for s, t in result),
        "word comparisons",
    )


if __name__ == "__main__":
    main()
