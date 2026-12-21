"""Check the higher root and both failures of plane selection."""

from itertools import combinations
from random import Random

from verify_higher_roots import inverse, orbits, reduce, size, trial, window
from verify_ternary_cubic import cycles, inv, mul, perm


def check_group(x, y):
    # Positions are 0-based, free generators 1-based.
    h = tuple((i + 1,) for i in range(10))
    r = window(h, x, [5] * 10)
    rel = [r[6], r[9]]
    for i, j in cycles(y):
        if i == 6:
            continue
        rel.extend(
            (reduce(h[i], h[j]), reduce(inverse(r[j]), inverse(h[i]), r[i], h[i]))
        )
    for index in (0, 6, 2, 8, 4, 5, 1, 7, 3, 9):
        g = index + 1
        pivots = []
        for row_index, v in enumerate(rel):
            if v.count(g) + v.count(-g) != 1:
                continue
            j = next(j for j, c in enumerate(v) if abs(c) == g)
            out = reduce(v[j + 1 :] + v[:j])
            if v[j] > 0:
                out = inverse(out)
            pivots.append((len(out), row_index, out))
        _, row_index, out = min(pivots)
        rel.pop(row_index)
        shortened = []
        for v in rel:
            word = reduce(
                *(out if c == g else inverse(out) if c == -g else (c,) for c in v)
            )
            while word and word[0] == -word[-1]:
                word = word[1:-1]
            shortened.append(word)
        rel = shortened
    assert not rel


def check_trees(q):
    edges = [(i % 5, j % 5) for j, i in enumerate(inv(q))]
    chords = [tuple(sorted((2 * i + 1, 2 * j))) for j, i in enumerate(inv(q))]

    def crossing(i, j):
        a, b = chords[i]
        c, d = chords[j]
        return a < c < b < d or c < a < d < b

    for subset in combinations(range(10), 4):
        reached = {0}
        for _ in range(4):
            for i in subset:
                if reached.intersection(edges[i]):
                    reached.update(edges[i])
        if len(reached) == 5:
            assert any(crossing(i, j) for i, j in combinations(subset, 2))


def check_chain(x, y, count):
    n = 10 * count
    xx = tuple(x[i % 10] + 10 * (i // 10) for i in range(n))
    yy = tuple((y[i % 10] + 10 * (i // 10 + int(i % 10 == 6))) % n for i in range(n))
    q = mul(yy, xx)
    w = mul(xx, xx, xx, xx, xx)
    p = mul(w, inv(q))
    assert len(orbits(p, q)) == 1
    assert (size(p), size(q), size(w)) == (2 * count + 1, 3 * count + 1, 5 * count)
    assert all(inv(q)[10 * j + 9] == 10 * ((j - 1) % count) + 5 for j in range(count))
    assert size(yy) == 4 * count + 1
    for omitted in cycles(yy):
        a = [i for i in range(n) if i not in omitted]
        t = []
        for i in a:
            j = xx[i]
            while j in omitted:
                j = xx[j]
            t.append(a.index(j))
        u = [a.index(yy[i]) for i in a]
        assert len(a) + 2 * len(orbits(t, u)) - size(t) - size(u) - size(
            mul(t, u)
        ) >= 2 * (count - 1)


def main():
    x = perm(10, tuple(range(10)))
    y = perm(10, (0, 1), (2, 3), (4, 7), (5, 8), (6, 9))
    for count in (1, 2, 3, 7):
        check_chain(x, y, count)
    check_group(x, y)
    check_trees(mul(y, x))
    pairs = list(cycles(y))
    rng = Random(207)
    for deleted in range(5):
        active = [j for j in range(5) if j != deleted]
        assert trial(x, y, [5] * 10, active, rng) == 1
        names = sorted(i for j in active for i in pairs[j])
        t = perm(8, tuple(range(8)))
        u = tuple(names.index(y[i]) for i in names)
        assert size(mul(t, u)) == 3
    print("Free elimination, five bases and all tree choices verified.")


if __name__ == "__main__":
    main()
