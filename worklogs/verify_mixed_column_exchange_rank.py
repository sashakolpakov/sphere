"""Check mixed coefficient changes, the rank argument and visit decoding."""

from itertools import product
from random import Random

from verify_matched_cycle_exchanges import CHORDS, RED, build, counts
from verify_uniform_eight_cycle import cycles, inv, mul, perm

SHORT = ((5, 8, 11, 20), (6, 21), (10, 19))
T_LETTERS = (4, 5, 7, 9, 10, 18, 19, 20)
# Row, XYZ, and the two contacts in each active column. d8 includes J8.
TABLE = (
    (4, "011", "c1 d5", "", "c1 d5"),
    (5, "101", "d5 d6", "c0 d5", "c0 d6"),
    (6, "110", "c0 d6", "c1 d6", "c1 c0"),
    (7, "011", "c1 d8", "", "c1 d8"),
    (8, "110", "c2 d8", "c0 d8", "c0 c2"),
    (9, "011", "c0 d10", "", "c0 d10"),
    (10, "101", "d10 d11", "c2 d10", "c2 d11"),
    (11, "110", "c2 d11", "c0 d11", "c0 c2"),
    (18, "011", "c0 e7", "", "c0 e7"),
    (19, "101", "e7 d8", "c2 e7", "c2 d8"),
    (20, "101", "d8 e9", "c0 d8", "c0 e9"),
    (21, "110", "c0 e9", "c1 e9", "c1 c0"),
)


def rank(edges):
    parent = {}

    def root(i):
        while i in parent:
            i = parent[i]
        return i

    for x, y in edges:
        x, y = root(x), root(y)
        if x != y:
            parent[x] = y
    return len(parent)


def orbit(p, x):
    row = [x]
    while p[row[-1]] != x:
        row.append(p[row[-1]])
    return set(row)


def visits(names, dual, p, a):
    mate = {w[i] // 12: w[12 - i] // 12 for w in names for i in (0, 12)}
    first = {w[0] // 12 for w in names}
    slots = []
    visit = {}
    for residue in (0, 2, 1):
        v = 0
        for _ in dual:
            left, right = (3, 7, 11)[residue], (9, 7, 5)[residue]
            if v not in first:
                left, right = right, left
            for x in [12 * v + j for j in range(residue, left + 1, 3)] + [
                12 * mate[v] + j for j in range(right + 3, 12, 3)
            ]:
                slots.append(x)
                visit[x] = v
            v = dual[v]
        if residue == 0:
            slots.append(len(p) - 1)
    assert perm(len(p), slots) == a
    shifted = {}
    for x, v in visit.items():
        if x % 12 != 11:
            shifted[p[x]] = visit[p[x]]
        else:
            w = visit[p[x]] if p[x] != len(p) - 1 else 0
            shifted[p[x]] = dual.index(w)
    for w in names:
        for k, x in enumerate(w):
            assert shifted[p[x]] == (mate[visit[x]] if k in RED else visit[x])
    return visit, shifted


def contacts(names, cols, p, q, c, d):
    cs, ds, red, letters = {}, {}, {}, {}
    for i, w in enumerate(names):
        red.update({w[k]: i for k in RED})
        letters.update({w[k]: i for k in T_LETTERS})
        for j, row in enumerate(SHORT):
            assert orbit(c, w[row[0]]) == {w[k] for k in row}
            cs.update({w[k]: (i, f"c{j}") for k in row})
        for k in RED:
            group = {8, 20} if k in (8, 20) else {k}
            assert orbit(d, w[k]) == {w[t] for t in group}
            m = min(group)
            ds[w[k]] = (i, f"d{m}" if m < 12 else f"e{m - 12}")

    table = {k: (bits, row) for k, bits, *row in TABLE}
    role = {x: k for w in names for k, x in enumerate(w)}
    pairs = {}
    data = {}
    for x in range(len(p)):
        xyz = [red.get(y) for y in (x, q[x], p[x])]
        assert [letters.get(col[x]) for col in cols] == [xyz[2], xyz[0], xyz[1]]
        assert len(set(xyz) - {None}) <= 1
        k = role.get(x)
        bits, expected = table.get(k, ("000", [""] * 3))
        assert bits == "".join("1" if t is not None else "0" for t in xyz)
        for j, sites in enumerate(
            (
                (cs.get(q[x]), ds.get(x), ds.get(p[x])),
                (cs.get(x), ds.get(x)),
                (cs.get(x), cs.get(q[x]), ds.get(p[x])),
            )
        ):
            data[x, j] = sites
            active = [w for w in sites if w is not None]
            assert " ".join(t for _, t in active) == expected[j]
            if active:
                assert len(set(active)) == 2
                pairs.setdefault(frozenset(active), set()).add(x)
    for rows in pairs.values():
        if rows - red.keys():
            assert len(rows) == 1
    return red, letters, data


def check(pairs, rng):
    names, cols, dual = build(pairs)
    m = len(names)
    n = len(cols[0])
    p, q = inv(cols[1]), inv(cols[2])
    a, c, d = mul(p, p, inv(q)), mul(q, q, inv(p)), mul(p, q)
    visit, shifted = visits(names, dual, p, a)
    red, letters, data = contacts(names, cols, p, q, c, d)

    def verify(ex):
        assert len({x for u, v, j in ex for x in (u, v)}) == 2 * m
        assert rank((red.get(u), red.get(v)) for u, v, j in ex) == m
        assert (
            rank((letters.get(cols[j][u]), letters.get(cols[j][v])) for u, v, j in ex)
            == m
        )
        edges = [e for u, v, j in ex for e in zip(data[u, j], data[v, j])]
        assert rank(edges) >= 2 * m
        t = [perm(n, *[(u, v) for u, v, j in ex if j == h]) for h in range(3)]
        actual = counts(tuple(mul(col, s) for col, s in zip(cols, t)))
        x, y, z = t
        assert actual == (
            cycles(mul(y, z, p, x, y, inv(p), a)),
            cycles(mul(y, z, q, x, z, inv(q), c)),
            cycles(mul(x, y, p, x, z, inv(p), d)),
        )
        na = m + sum(j == 1 for _, _, j in ex)
        diff = actual[1] + actual[2] - cycles(c) - cycles(d)
        assert 4 * m - na - diff >= 2 * rank(edges)
        if sum(actual) == n + 2:
            assert actual[0] == na + 1
            assert rank(edges) == 2 * m
            reached = {None}
            for u, v, j in ex:
                if j != 1:
                    label = visit[u] if j == 2 else shifted[p[u]]
                    reached.add(red[u])
                    assert label in {names[red[u]][i] // 12 for i in (0, 12)}
            for _ in names:
                for u, v, j in ex:
                    if j == 1 and red.get(v) in reached:
                        assert {visit[u], shifted[p[u]]} == {
                            names[red[u]][i] // 12 for i in (0, 12)
                        }
                        reached.add(red[u])
            assert reached == set(range(m)) | {None}

    # Single, double and longer cycles away from the ground.
    for k in range(1, m + 1):
        for j, x in ((0, 6), (2, 5)):
            ex = [(names[i][x], names[(i + 1) % k][4], j) for i in range(k)]
            ex += [(names[i][5], names[i - 1][10], 0) for i in range(k, m)]
            if len({x for u, v, j in ex for x in (u, v)}) == 2 * m:
                verify(ex)
    # Trees with both shifted and raw chords.
    for _ in range(30):
        ex = []
        for i, w in enumerate(names):
            j = rng.randrange(3)
            u, v = ((5, 10), (5, 19), (6, 8))[j]
            ex.append((w[u], names[i + 1][v] if i + 1 < m else w[1], j))
        verify(ex)
    # The three local deletions include sharp rank and coefficient equality.
    for colours in product(range(3), repeat=m):
        ex = []
        for w, h in zip(names, colours):
            x, y = CHORDS[h]
            ex.append((w[x], w[y], 2) if x in RED else (w[y], w[x], 2))
        verify(ex)


if __name__ == "__main__":
    rng = Random(217)
    for m in (2, 4, 6):
        pairs = [(i, i + m) for i in range(m)]
        check(pairs, rng)
        pairs = [(4 * i + j, 4 * i + j + 2) for i in range(m // 2) for j in range(2)]
        check([e[::-1] if rng.randrange(2) else e for e in pairs], rng)
    print("Contact classes, visit names, mixed updates and rank checks passed.")
