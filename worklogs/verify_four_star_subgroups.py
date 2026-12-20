"""Verify the four star subgroups and the complementary tree lifts."""

from verify_all_commuting_registers import based, invariants
from verify_single_group_walks import normalize
from verify_uniform_eight_cycle import eliminate, inverse, mul, perm, transitive

RED = ((0, 1), (1, 2), (2, 3))
BLUE = ((2, 0), (0, 3), (3, 1))
EDGES = RED + BLUE
ORDER = ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))
LOCAL = tuple(
    tuple(next(e for e, (a, b) in enumerate(EDGES) if {a, b} == {i, j}) for j in order)
    for i, order in enumerate(ORDER)
)


def lift(p, t):
    d = len(t[0])
    out = []
    for e in range(6):
        b, c = (1, 2) if e < 3 else (2, 1)
        row = [-1] * (3 * d)
        for i, y in enumerate(p[e]):
            row[i] = b * d + y
            row[b * d + y] = i
            row[c * d + i] = c * d + t[e][i]
        out.append(tuple(row))
    return out


def stars(moves, signs):
    n = len(signs)
    for a in range(4):
        if not transitive(*(moves[e] for e in LOCAL[a])):
            return False
        seq = []
        for i in range(n):
            seq.append([e for e in LOCAL[a][:: signs[i]] if moves[e][i] != i])
        rem = {(i, e) for i, ls in enumerate(seq) for e in ls}
        expected = 2 + len(rem) // 2 - n
        c = 0
        while rem:
            i, e = next(iter(rem))
            c += 1
            while (i, e) in rem:
                rem.remove((i, e))
                i = moves[e][i]
                e = seq[i][(seq[i].index(e) + 1) % len(seq[i])]
        if c != expected:
            return False
    for i in range(n):
        seen = {0}
        for _ in range(3):
            for e, (a, b) in enumerate(EDGES):
                if moves[e][i] != i and (a in seen or b in seen):
                    seen.update([a, b])
        if len(seen) != 4:
            return False
    return True


def action(moves, signs):
    n = len(signs)
    edges = [(a, 4 + i) for a in range(4) for i in range(n)]
    occ = {}
    squares = []
    for e, (a, b) in enumerate(EDGES):
        for i, j in enumerate(moves[e]):
            if i < j:
                w = [a * n + i, b * n + i, b * n + j, a * n + j]
                for k, h in enumerate(w):
                    occ[h, e] = 4 * len(squares) + k
                squares.append(w)
    orders = [
        [occ[a * n + i, e] for e in LOCAL[a][:: signs[i]] if moves[e][i] != i]
        for a in range(4)
        for i in range(n)
    ]
    return normalize(n + 4, edges, squares, orders)


def plain(moves):
    n = len(moves[0])

    def g(a, i):
        return [] if not a or not i else [(a - 1) * (n - 1) + i]

    return [
        g(a, i) + inverse(g(b, i)) + g(b, j) + inverse(g(a, j))
        for e, (a, b) in enumerate(EDGES)
        for i, j in enumerate(moves[e])
        if i < j
    ]


def f(t):
    x, y, z = t
    return (inverse(x + y), x + y + z, inverse(y + z))


def back(t):
    x, y, z = t
    return (y + z, inverse(x + y + z), x + y)


def reduce_free(w):
    a = []
    for x in w:
        if a and x == -a[-1]:
            a.pop()
        else:
            a.append(x)
    return a


def push(p, w):
    out = [[None] * 3 for _ in w]
    for j, row in enumerate(p):
        for i, k in enumerate(row):
            out[k][j] = w[i][j]
    return out


def reduced(p, t):
    d = len(t[0])
    x = [[[3 * (i - 1) + j + 1] if i else [] for j in range(3)] for i in range(d)]
    blue = [f(a) for a in push(p[:3], x)]
    red = [back(a) for a in push(p[3:], [f(b) for b in x])]
    for i, w in enumerate(x):
        assert [reduce_free(q) for q in back(f(w))] == w
        assert [reduce_free(q) for q in f(back(w))] == w
    return [
        reduce_free(z[i][e % 3] + inverse(z[j][e % 3]))
        for e in range(6)
        for z in [red if e < 3 else blue]
        for i, j in enumerate(t[e])
        if i < j
    ]


def orbit_test(p, t):
    d = len(t[0])
    ids = {}
    z = [
        [[ids.setdefault((e, min(i, t[e][i])), len(ids) + 1)] for e in range(3, 6)]
        for i in range(d)
    ]
    ui = [tuple(q.index(i) for i in range(d)) for q in p[:3]]
    x = push(ui, [back(row) for row in z])
    assert [[reduce_free(a) for a in f(row)] for row in push(p[:3], x)] == z
    # Rebuild the original potentials on all three blocks.
    r = push(p[:3], x)
    y = push(p[3:], [f(a) for a in x])
    b = [back(row) for row in y]
    potentials = []
    for i, j, k in x + r + b:
        potentials.append([[], inverse(i), inverse(i + j), inverse(i + j + k)])

    def letter(edge, site):
        a, c = EDGES[edge]
        g = potentials[site]
        return reduce_free(g[a] + inverse(g[c]))

    for e, q in enumerate(lift(p, t)):
        for i, j in enumerate(q):
            if i >= j:
                continue
            word = reduce_free(letter(e, i) + inverse(letter(e, j)))
            if e < 3 and i >= 2 * d:
                assert word == reduce_free(b[i - 2 * d][e] + inverse(b[j - 2 * d][e]))
                assert len(word) <= 54
            else:
                assert not word
    rows = list(x[0]) + [
        b[i][e] + inverse(b[j][e])
        for e in range(3)
        for i, j in enumerate(t[e])
        if i < j
    ]
    assert len(ids) == len(rows) == 3 * (d + 1) // 2
    return rows


def test(p, t, sign, expected):
    d = len(t[0])
    moves = lift(p, t)
    assert all(mul(s, s) == perm(3 * d) for s in moves)
    assert stars(moves, sign)
    small = reduced(p, t)
    big = plain(moves)
    orb = orbit_test(p, t)
    assert invariants(len(orb), orb) == expected
    if d > 1:
        assert invariants(3 * d - 3, small) == expected
    else:
        assert not small and expected == (0, [])
    assert invariants(9 * d - 3, big) == expected
    t, p, q = action(moves, sign)
    assert len(t) == 4 * (9 * d - 3)
    if expected == (0, []):
        eliminate(orb, len(orb))
        eliminate(small, 3 * d - 3)
        eliminate(big, 9 * d - 3)
    if d <= 3:
        raw = based((t, p, q), [(1,), (2,), (3,), (1, 2), (1, 3), (-2, 3)])
        if expected == (0, []):
            eliminate(raw, 3 * len(t))
        else:
            assert invariants(3 * len(t), raw) == expected


def main():
    for d in (1, 3, 5, 9):
        t = [
            perm(d, *[(i, i + 1) for i in range(b, d - 1, 2)])
            for b in [1] * 3 + [0] * 3
        ]
        p = [perm(d)] * 6
        signs = [(-1) ** (i + b) for b in [0, 1, 1] for i in range(d)]
        test(p, t, signs, (0, []))
    from random import Random

    rng = Random(2045)
    for d in (3, 5, 11, 35):
        for _ in range(20):
            p = [tuple(rng.sample(range(d), d)) for _ in EDGES]
            t = []
            for _ in EDGES:
                v = rng.sample(range(d), d)
                t.append(perm(d, *zip(v[::2], v[1::2])))
            orbit_test(p, t)
    from itertools import permutations

    allp = list(permutations(range(3)))
    tids = [perm(3, (i, (i + 1) % 3)) for i in range(3)]
    for u, v, negative, expected in [
        ([0, 0, 0, 0, 3, 0], [0, 2, 1, 0, 1, 0], (3, 4), (0, [])),
        ([0, 3, 5, 0, 0, 0], [0, 1, 1, 1, 1, 2], (7, 8), (1, [])),
        ([0, 3, 4, 0, 2, 4], [0, 1, 2, 2, 2, 1], (6, 7, 8), (0, [2])),
    ]:
        test(
            [allp[i] for i in u],
            [tids[i] for i in v],
            [-1 if i in negative else 1 for i in range(9)],
            expected,
        )
    print("Four rotations, square words, first returns and reduced equations agree.")


if __name__ == "__main__":
    main()
