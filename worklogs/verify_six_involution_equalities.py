"""Check the eight triple presentations and cyclic joins in the involution mother."""

from itertools import combinations
from random import Random

from verify_four_column_mother import S3, binary
from verify_six_matching_rank_cost import (
    TRIPLES,
    compose,
    comps,
    direct,
    inv,
    mul,
    plane,
)

PAIRS = sorted({s for t in TRIPLES for s in combinations(t, 2)})
CUBE = {s: tuple(i for i, t in enumerate(TRIPLES) if set(s) <= set(t)) for s in PAIRS}


def square(e):
    edges = [s for s in PAIRS if e in s]
    i = CUBE[edges[0]][0]
    for _ in range(4):
        s = next(s for s in edges if i in CUBE[s])
        edges.remove(s)
        j = sum(CUBE[s]) - i
        yield s, i, j
        i = j
    assert i == CUBE[next(s for s in PAIRS if e in s)][0]


def index(orblist):
    return {x: i for i, orb in enumerate(orblist) for x in orb}


def check_presentation(R):
    assert plane(R)
    m = len(R[0])
    verts = [comps(R, t) for t in TRIPLES]
    pair = {s: index(comps(R, s)) for s in PAIRS}
    total = sum(max(row.values()) + 1 for row in pair.values())
    rank = {}
    rows = []
    for e in range(6):
        for x in range(m):
            row = 0
            for s, _, _ in square(e):
                row ^= 1 << rank.setdefault((s, pair[s][x]), len(rank))
            rows.append(row)
    assert len(rank) == total
    c, _, b, _ = direct(R)
    assert b == total - binary(rows, total)[0] - sum(map(len, verts)) + c
    return b


def check_joins(P, Q, expected):
    R = compose(Q, P)
    m = len(P[0])
    assert check_presentation(R) == 0
    assert all(len(comps(R, t)) == 1 for t in TRIPLES)
    a = [inv(p) for p in P]
    pair = {s: index(comps(R, s)) for s in PAIRS}
    # Work with representatives of proved equalities of parallel edges.
    remaining = set(range(m))
    mergers = 0
    while remaining:
        for x in sorted(remaining):
            bad = [s for s in PAIRS if len({pair[s][a[e][x]] for e in s}) > 1]
            if len(bad) > 1:
                continue
            remaining.remove(x)
            if bad:
                s = bad[0]
                i, j = [pair[s][a[e][x]] for e in s]
                pair[s] = {l: (i if k == j else k) for l, k in pair[s].items()}
                mergers += 1
            break
        else:
            raise AssertionError("no available turn")
    assert mergers == expected
    # Every assignment of noncommuting transition ratios satisfying
    # five square equations determines the sixth and its last edge.
    rng = Random(512)
    for x in range(m):
        v = [rng.choice(S3) for _ in TRIPLES]
        d = {s: mul(v[i], inv(v[j])) for s, (i, j) in CUBE.items()}
        for e in range(6):
            for last, _, _ in square(e):
                for w in S3:
                    g = S3[0]
                    for s, i, j in square(e):
                        k = w if s == last else d[s]
                        g = mul(g, k if CUBE[s] == (i, j) else inv(k))
                    assert (g == S3[0]) == (w == d[last])
        # Recover actual middle potentials using only composite labels.
        left = [rng.choice(S3) for _ in range(m)]
        right = [rng.choice(S3) for _ in range(m)]
        at = [[mul(v[i], l) for l in left] for i in range(8)]
        u = {
            s: {mul(inv(at[t][a[s[0]][x]]), at[t][a[s[1]][x]]) for t in CUBE[s]}
            for s in PAIRS
        }
        assert all(len(z) == 1 for z in u.values())
        recovered = {0: S3[0]}
        for s in PAIRS:
            e, f = s
            if e in recovered:
                y = mul(recovered[e], next(iter(u[s])))
                assert y == recovered.setdefault(f, y)
        for e in range(6):
            c = Q[e][x]
            k = mul(inv(left[a[e][x]]), right[c])
            assert mul(recovered[e], k) == mul(inv(left[a[0][x]]), right[c])


def perm_power(n, shift):
    return tuple((x + shift) % n for x in range(n))


def powers(n, a, b, c):
    # Opposite pairs of colours are (0,5), (1,4), (2,3).
    return tuple(perm_power(n, k) for k in [a, b, 0, 0, 0, c])


def run():
    for m in [5, 7, 11, 17]:
        P = powers(m, -1, 1, 1)
        Q = powers(m, 3, 1, 1)
        assert all(len(comps(P, t)) == 1 for t in TRIPLES)
        assert all(len(comps(Q, t)) == 1 for t in TRIPLES)
        check_joins(P, Q, m - 1)
    # A connected incidence graph with several full components per side.
    for r, s in [(3, 5), (5, 7), (5, 9)]:
        m = r * s
        P = powers(m, r, r, r)
        Q = powers(m, s, s, s)
        assert len(comps(P)) == r and len(comps(Q)) == s
        assert all(len(comps(P, t)) == r and len(comps(Q, t)) == s for t in TRIPLES)
        check_joins(P, Q, 0)
    rng = Random(918)
    for m in [2, 3, 4]:
        for _ in range(30):
            R = tuple(tuple(rng.sample(range(m), m)) for _ in range(6))
            if plane(R):
                check_presentation(R)
    print("Checked circuit and square ranks, S3 transitions and cyclic joins.")


if __name__ == "__main__":
    run()
