"""Verify the twelve-role replacement preserving both lists of orbits."""

from random import Random

from verify_modular_bundle_recovery import parts
from verify_residue_complements import cycles, inv, mul

ROLES = (
    (1, 0, 5, 4, 3, 2, 6, 8, 7, 9, 11, 10),
    (0, 2, 1, 3, 4, 6, 5, 10, 8, 9, 7, 11),
    (0, 7, 3, 2, 4, 5, 6, 1, 9, 8, 10, 11),
)
R = ((1, 3, 2, -3, -1), (2, 1, 3, -1, -2), (3, 2, 1, -2, -3))
S = ((-1, -2, 3, 2, 1), (-2, -3, 1, 3, 2), (-3, -1, 2, 1, 3))
WORDS = (
    {0: (-1,), 11: (1,), 1: (3, 2, -3)},
    {0: (-1, -2), 8: (2, 1), 2: (3,)},
    {0: (-2, -3), 3: (3, 2, 1)},
    {1: (-1, -2, 3, 2, 1)},
    {0: (3, 2), 10: (-2, -3, 1)},
    {0: (3,), 5: (-3,), 7: (-1, 2, 1)},
)
PAIRS = (
    ((0, 11), (2, 6), (4, 8)),
    ((0, 8), (4, 6), (9, 10)),
    ((0, 3), (1, 11), (2, 4), (6, 7), (9, 10)),
    ((0, 4), (5, 11), (7, 9)),
    ((0, 10), (1, 4), (2, 9), (3, 6), (7, 11)),
    ((0, 5), (3, 6), (9, 11)),
)


def triple(y):
    return y[0] + y[1] + y[2]


def event(i, a):
    if (i == 0 and a in (-1, 2, -2, 3, -3)) or (i == 1 and a == 1):
        return a
    return None


def trace(i, word):
    seen = []
    for a in reversed(word):
        mark = event(i, a)
        if mark is not None:
            if seen and seen[-1] == -mark:
                seen.pop()
            else:
                seen.append(mark)
        i = ROLES[abs(a) - 1][i]
    return i, tuple(reversed(seen))


def checks():
    assert triple(S) == (triple(R) * 2)[8:23]
    assert len(set(parts(range(12), *ROLES).values())) == 1
    for p in ROLES:
        assert p == inv(p)
    for w, labels, pairs in zip(R + S, WORDS, PAIRS, strict=True):
        action = []
        for i in range(12):
            j, word = trace(i, w)
            action.append(j)
            assert word == labels.get(i, ())
        assert tuple(t for t in cycles(action) if len(t) > 1) == pairs
    for rows in R, S:
        action = [trace(i, triple(rows))[0] for i in range(12)]
        for c in cycles(action):
            if 0 in c:
                assert len(c) == 8 and trace(0, triple(rows) * 8) == (0, triple(rows))
            else:
                assert len(c) == 1 and trace(c[0], triple(rows)) == (c[0], ())
    v2 = S[2] + S[0] + S[1]
    assert [i for i in range(12) if trace(i, v2)[0] == i] == [3, 6, 8, 11]
    assert [trace(i, (1, 3)) for i in (3, 6, 8, 11)] == [(j, ()) for j in (5, 6, 9, 10)]
    for rows, paths in [
        (R, [(0, 2, 0, -3, -1), (1, 0, 2, 1, -3, -1, -2), (2, 2)]),
        (S, [(0, 1, 0, -2, -1), (1, 1), (2, 0, 1, 2, -2, -1, -3)]),
    ]:
        for w, path in zip(rows, paths, strict=True):
            full = ()
            for a in path:
                step = rows[a] if a >= 0 else tuple(-b for b in reversed(rows[-1 - a]))
                full = step + full
            assert trace(0, full) == (0, w)


def lift(x):
    n = len(x[0])
    return tuple(
        tuple(
            n * q + (x[k][j] if event(i, k + 1) else j)
            for i, q in enumerate(p)
            for j in range(n)
        )
        for k, p in enumerate(ROLES)
    )


def profile(x, rows):
    y = [mul(*(x[t - 1] if t > 0 else inv(x[-1 - t]) for t in w)) for w in rows]
    n = len(x[0])
    return (
        len(set(parts(range(n), *y).values())),
        sum(len(cycles(p)) for p in y),
        len(cycles(mul(*y))),
    )


def main():
    checks()
    rng = Random(749)
    for n in range(1, 18):
        for _ in range(6):
            x = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            y = lift(x)
            assert [mul(y[0], y[0])[:n], y[1][:n], y[2][:n]] == x
            for rows in R, S:
                o, k, l = profile(x, rows)
                assert profile(y, rows) == (o + 2 * n, k + 22 * n, l + 4 * n)
    print(
        "Verified the role and transport tables, the two lists of based words and 102 orbit comparisons."
    )


if __name__ == "__main__":
    main()
