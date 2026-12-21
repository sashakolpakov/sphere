"""Compare the orbit formulas, rank losses and shortened parallel insertions."""

from collections import Counter
from itertools import combinations
from random import Random

from regina.engine import AbelianGroup, MatrixInt
from verify_four_return_choices import (
    chains,
    count,
    cycle,
    inv,
    mul,
    rank,
    rows,
    systems,
)


def parts(*perms):
    lab = list(range(len(perms[0])))
    for p in perms:
        for c in rows(p):
            old = {lab[j] for j in c}
            lab = [min(old) if x in old else x for x in lab]
    return lab


def orbits(*perms):
    return len(set(parts(*perms)))


def smith(words, n):
    a = AbelianGroup(
        MatrixInt([[w.count(i) - w.count(-i) for i in range(1, n + 1)] for w in words])
    )
    return a.rank(), tuple(
        int(str(a.invariantFactor(i))) for i in range(a.countInvariantFactors())
    )


def first_system(data):
    o, x, l, e, c, f, w, p, d = data
    n = len(o)
    lists, _ = systems(*data)
    a = orbits(mul(e, l), mul(c, x), mul(c, f), mul(f, inv(e)))
    b = orbits(p, d, mul(x, inv(o)))
    assert a == orbits(lists[0], lists[3]) and b == orbits(lists[1], lists[2])
    assert orbits(lists[0], lists[1]) == orbits(lists[2], lists[3]) == 1
    s = n - (count(mul(e, l)) + count(mul(c, x))) // 2
    g = [a + s, b - 1 - s]
    assert min(g) >= 0
    eq = [[i + 1, f[i] + 1, -w[f[i]] - 1, -e[i] - 1] for i in range(n)]
    assert n - rank(n, eq) >= max(sum(g), orbits(p, d))
    vals = [None] * (4 * n)
    for i in range(n):
        vals[4 * f[i]] = vals[4 * p[f[i]] + 1] = [i + 1]
        vals[4 * p[i] + 2] = [w[i] + 1, -i - 1]
        vals[4 * x[i] + 3] = [w[i] + 1]
    return n, g, eq, [lists[::3], lists[1:3]], vals


def moves(p, q):
    a, b = parts(p), parts(q)
    return [
        (i, j)
        for i, j in combinations(range(len(p)), 2)
        if a[i] == a[j] and b[i] == b[j]
    ]


def step(seq, i, j):
    t = cycle(len(seq[0]), [i, j])
    new = [mul(v, t) for v in seq]
    assert all(count(x) + 1 == count(y) for x, y in zip(seq, new, strict=True))
    diff = orbits(*new) - orbits(*seq)
    assert diff in (0, 1)
    return new, 1 - diff


def check(data, rng, stats):
    n, g, eq, cur, vals = first_system(data)
    orig = [*cur]
    initial = g[:]
    selected = []
    full = eq[:]
    use = eq[:]
    for _ in range(8 * n):
        candidates = [(k, i, j) for k in range(2) for i, j in moves(*cur[k])]
        if not candidates:
            break
        k, i, j = rng.choice(candidates)
        cur[k], drop = step(cur[k], i, j)
        word = vals[i] + [-v for v in reversed(vals[j])]
        if not drop:
            assert smith(full + [word], n) == smith(full, n)
            stats["separating"] += 1
        if rank(n, full + [word]) > rank(n, full):
            assert drop
            selected.append((k, i, j))
            use.append(word)
        full.append(word)
        g[k] -= drop
        assert n - rank(n, full) >= sum(g)
    if rank(n, full) < n:
        return
    stats["binary"] += 1
    assert g == [0, 0] and len(selected) == sum(initial)
    assert [sum(s[0] == i for s in selected) for i in range(2)] == initial
    for k, i, j in selected:
        orig[k], drop = step(orig[k], i, j)
        assert drop
    assert smith(full, n) == smith(use, n)
    if smith(full, n) == (0, ()):
        assert smith(eq, n) == (sum(initial), ())
        stats["integral"] += 1
        if len(use) < len(full):
            stats["shortened"] += 1


def main():
    stats = Counter()
    rng = Random(765)
    for n in (1, 2, 3, 4, 5):
        for i, d in enumerate(chains(n)):
            check(d, rng, stats)
            if i > 90:
                break
    assert stats["shortened"] and stats["separating"]
    print("Orbit and insertion tests passed", dict(stats))


if __name__ == "__main__":
    main()
