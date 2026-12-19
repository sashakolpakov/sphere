"""Verify the cubic mother with three cyclic blocks."""

from itertools import combinations, permutations, product
from random import Random

from verify_nine_k33_returns import cyclic_word, first_words, verify
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def all_squares(g):
    m = len(g[0][0])
    back = [[inv(t) for t in row] for row in g]
    words = []

    def letter(j, r, i):
        return 1 + (3 * j + r) * m + i

    for j, k in combinations(range(3), 2):
        for r, s in combinations(range(3), 2):

            def step(i, j=j, k=k, r=r, s=s):
                h = back[k][s][g[j][s][i]]
                return back[j][r][g[k][r][h]], (
                    -letter(j, r, i),
                    letter(j, s, i),
                    -letter(k, s, h),
                    letter(k, r, h),
                )

            words.extend(first_words(range(m), step))
    return sorted(words)


def table(g):
    m = len(g[0][0])
    maps = []
    words = {}
    for j, row in enumerate(g):
        orbits = []
        for i in range(m):
            sites = [r * m + col[i] for r, col in enumerate(row)]
            spokes = [1 + (3 * j + r) * m + i for r in range(3)]
            for r, x in enumerate(sites):
                words[j, x] = [-spokes[r], spokes[(r + 1) % 3]]
            orbits.append(sites)
            assert not cyclic_word([v for x in sites for v in words[j, x]])
        maps.append(perm(3 * m, *orbits))
    projected = []
    for j, k in combinations(range(3), 2):
        back = inv(maps[k])

        def step(x, back=back, j=j, k=k):
            y = back[maps[j][x]]
            return y, words[j, x] + [-t for t in reversed(words[k, y])]

        projected.extend(first_words(range(3 * m), step))
    assert sorted(projected) == all_squares(g)
    return maps


def readback(maps, order):
    m = len(order) // 3
    h = inv(order)
    maps = [mul(h, p, order) for p in maps]
    t = {h[0]: 0}
    todo = [h[0]]
    for x in todo:
        for p in maps:
            if p[x] not in t:
                t[p[x]] = (t[x] + 1) % 3
                todo.append(p[x])
            assert t[p[x]] == (t[x] + 1) % 3
    assert len(todo) == 3 * m
    z = [h[i] for i in range(2 * m, 3 * m)]
    p = maps[0]
    x, y = [p[i] for i in z], [p[p[i]] for i in z]
    return [
        (tuple(x.index(q[i]) for i in z), tuple(y.index(q[q[i]]) for i in z))
        for q in maps
    ]


def normalized(a, b, c, d):
    m = len(a)
    one = perm(m)
    return [(one, one, one), (a, b, one), (c, d, one)]


def check(a, b, c, d, rng):
    m = len(a)
    g = normalized(a, b, c, d)
    verify(g, False)
    maps = table(g)
    assert transitive(*maps) == transitive(a, b, c, d)
    if transitive(*maps):
        order = list(range(3 * m))
        rng.shuffle(order)
        assert readback(maps, order) == [row[:2] for row in g]
    for j in (1, 2):
        left, right, _ = g[j]
        ratio = mul(maps[j], inv(maps[0]))
        assert ratio == tuple(
            i * m + k
            for i, col in enumerate((left, mul(right, inv(left)), inv(right)))
            for k in col
        )
    e, f = mul(inv(a), c), mul(inv(b), d)

    def score(x, y):
        return cycles(x) + cycles(y) + cycles(mul(y, inv(x)))

    assert score(a, c) + score(b, d) + score(mul(b, inv(a)), mul(d, inv(c))) == score(
        a, b
    ) + score(c, d) + score(e, f)


def four(r, t, z, p):
    m = len(p)
    a, b, c, d = inv(r), mul(z, inv(r)), p, mul(t, p)
    g = normalized(a, b, c, d)
    assert cycles(a) + cycles(b) == m + 1 and cycles(mul(b, inv(a))) == 1
    words = all_squares(g)
    factors = []
    others = []
    for w in words:
        row = []
        for x in w:
            k, i = divmod(abs(x) - 1, m)
            if k in (6, 7):
                row.append((1 if x > 0 else -1) * (1 + i + (k - 6) * m))
        if not row:
            continue
        if {abs(x) > m for x in row} == {True, False}:
            factors.append({(abs(x) - 1) % m for x in row})
        else:
            others.append(
                cyclic_word(
                    [(1 if x > 0 else -1) * (1 + (abs(x) - 1) % m) for x in row]
                )
            )
    assert len(factors) == m + 1
    for _ in range(m):
        i = next(next(iter(row)) for row in factors if len(row) == 1)
        assert sum(i in row for row in factors) == 2
        for row in factors:
            row.discard(i)
    projected = []
    for f in (p, mul(r, p), mul(t, p), mul(r, inv(z), t, p)):
        projected.extend(first_words(range(m), lambda i, f=f: (f[i], [i + 1])))
    assert sorted(others) == sorted(projected)


def indispensable(types):
    from verify_uniform_eight_cycle import eliminate

    m = 2 * len(types)
    z = perm(m, list(range(m)))

    def local(j):
        return perm(m, *[(2 * i, 2 * i + 1) for i, t in enumerate(types) if t != j])

    p = local(0)
    r, t = mul(local(1), p), mul(local(2), p)
    for f in [r, t]:
        assert cycles(f) + cycles(mul(z, inv(f))) == m + 1
    systems = []
    for f in (p, mul(r, p), mul(t, p), mul(r, inv(z), t, p)):
        systems.append(first_words(range(m), lambda i, f=f: (f[i], [i + 1])))
    eliminate([list(w) for system in systems for w in system], m)
    for j in range(4):
        constraints = set()
        for k, system in enumerate(systems):
            if j == k:
                continue
            for w in system:
                v = 0
                for a in w:
                    i = (abs(a) - 1) // 2
                    if types[i] == j:
                        v ^= 1 << i
                if v:
                    constraints.add(v)
        assert len(constraints) <= 1
    return r, t, p


if __name__ == "__main__":
    assert len({indispensable(v) for v in product(range(4), repeat=4)}) == 256
    indispensable(list(range(4)) * 5)
    rng = Random(1281)
    for m in range(1, 10):
        for _ in range(12):
            check(*(tuple(rng.sample(range(m), m)) for _ in range(4)), rng)
    for m in range(1, 5):
        z = perm(m, list(range(m)))
        prefix = [
            r
            for r in permutations(range(m))
            if cycles(r) + cycles(mul(z, inv(r))) == m + 1
        ]
        for r, t in product(prefix, repeat=2):
            for p in permutations(range(m)):
                four(r, t, z, p)
    print(
        "All nine signed families, three cyclic blocks, inverse and prefix reductions passed."
    )
