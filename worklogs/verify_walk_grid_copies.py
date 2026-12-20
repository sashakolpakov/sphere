"""Check the polygon and bridge rotations in a-grid-of-copies-in-the-walk-mother.md."""

from collections import defaultdict
from itertools import product
from random import Random


def successor(order):
    return dict(zip(order, order[1:] + order[:1], strict=True))


def orbit(step, start):
    values = [start]
    while (x := step[values[-1]]) != start:
        assert len(values) < len(step)
        values.append(x)
    return values


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def compose(x, y):
    return tuple(x[j] for j in y)


def inverse(x):
    return tuple(x.index(i) for i in range(len(x)))


def check(m, n, a, b, rng):
    rows = list(product(range(m), range(a)))
    cols = list(product(range(n), range(b)))
    rho = [
        [(j, l) for j in rng.sample(range(n), n) for l in range(b)] for _ in range(m)
    ]
    tau = [
        [(i, k) for i in rng.sample(range(m), m) for k in range(a)] for _ in range(n)
    ]

    # Last coordinate zero means plus.  First coordinate zero means A.
    def left(r, sign):
        return (0, *r, sign)

    def right(c, sign):
        return (1, *c, sign)

    primary = {}
    for r in rows:
        order = [right(c, t) for c in rho[r[0]] for t in (0, 1)]
        primary[left(r, 0)] = order
        primary[left(r, 1)] = order[::-1]
    for c in cols:
        order = [left(r, t) for r in tau[c[0]] for t in (1, 0)]
        primary[right(c, 1)] = order
        primary[right(c, 0)] = order[::-1]
    after = {v: successor(o) for v, o in primary.items()}
    before = {v: successor(o[::-1]) for v, o in primary.items()}

    squares = []
    bridges = defaultdict(set)

    def square(r, x, s, y):
        return left(r, 0), x, left(s, 1), y

    for r, c in product(rows, cols):
        s = successor(tau[c[0]])[r]
        d = successor(rho[r[0]])[c]
        squares.append(("P", square(r, right(c, 1), s, right(c, 0))))
        squares.append(("P", square(r, right(d, 0), r, right(c, 1))))
        for t in (0, 1):
            x = right(c, t)
            y = after[left(r, 0)][x]
            squares.append(("D", square(r, x, r, y)))
            if r[1] + 1 < a:
                bridges[square(r, x, (r[0], r[1] + 1), y)].add("row")
        if c[1] + 1 < b:
            d1 = (c[0], c[1] + 1)
            bridges[square(r, right(c, 1), s, right(d1, 0))].add("column")

    common = sum(len(types) == 2 for types in bridges.values())
    assert common == (a - 1) * (b - 1) * m * n
    squares.extend(("H", w) for w in bridges)
    assert len(squares) == (6 * a * b - b - 1) * m * n

    links = defaultdict(dict)
    for t, (kind, w) in enumerate(squares):
        for k, v in enumerate(w):
            x, y = w[k - 1], w[(k + 1) % 4]
            assert x != y
            if kind == "P":
                assert after[v][x] == y
            links[v, x][t] = y
            links[v, y][t] = x

    # Rule (3) only at A. The opposite occurrence order is forced at B.
    ends = {}
    for v, x in links:
        if v[0]:
            continue
        entries = {}
        for t, y in links[v, x].items():
            kind = squares[t][0]
            assert y in (before[v][x], after[v][x])
            key = kind + ("+" if y == after[v][x] else "-")
            assert key not in entries
            entries[key] = t
        assert entries.keys() >= {"P-", "P+", "D-", "D+"}
        order = [
            entries[key]
            for key in ("P-", "D-", "D+", "P+", "H+", "H-")
            if key in entries
        ]
        ends[v, x] = order
        ends[x, v] = order[::-1]
        assert set(order) == set(links[x, v])

    gap_bounds = {}
    for v, polygon in primary.items():
        steps = {}
        gaps = {}
        for x in polygon:
            cyc = successor(ends[v, x])
            turns = links[v, x]
            (start,) = [
                t
                for t, y in turns.items()
                if squares[t][0] == "P" and y == before[v][x]
            ]
            o = orbit(cyc, start)
            assert [squares[t][0] for t in o[:4]] == ["P", "D", "D", "P"]
            assert turns[o[3]] == after[v][x]
            bridge = o[4:]
            plus = [t for t in bridge if turns[t] == after[v][x]]
            minus = [t for t in bridge if turns[t] == before[v][x]]
            assert plus + minus == bridge
            # The first slot after the exposed gap names its R J face.
            gaps[x] = (x, minus[0] if minus else start)
            gap_bounds[v, x] = (plus[-1] if plus else o[3], gaps[x][1])
            for t, y in turns.items():
                steps[y, t] = (x, cyc[t])

        # Primary polygon gives connectivity. Test the whole rotation
        # including all parallel and repeated squares, then trace the gaps.
        unseen = set(steps)
        count = 0
        while unseen:
            face = orbit(steps, next(iter(unseen)))
            unseen.difference_update(face)
            count += 1
        assert len(polygon) - len(steps) // 2 + count == 2
        central = orbit(steps, gaps[polygon[0]])
        trace = [x for x, t in central if (x, t) == gaps[x]]
        assert trace in (polygon, [polygon[0]] + polygon[:0:-1])

    # A common insertion needs the very same gap in reverse order.
    usable = 0
    for (v, x), bounds in gap_bounds.items():
        if v[0]:
            continue
        both = bounds == gap_bounds[x, v][::-1]
        row_outer = v[2] == (0 if v[3] else a - 1)
        col_outer = x[2] == (b - 1 if x[3] else 0)
        assert both == (row_outer and col_outer)
        assert both == (len(ends[v, x]) == 4)
        usable += both
    assert usable == 4 * m * n

    # Independent checks of residual rank and label lifting.
    ids = {e: i for i, e in enumerate(e for e in ends if not e[0][0])}
    eye = tuple(range(5))

    def perm():
        return tuple(rng.sample(eye, len(eye)))

    p = {(i, j): perm() for i, j in product(range(m), range(n))}
    gauge = {v: perm() for v in primary}
    labels = {}
    for x, y in ids:
        z = compose(inverse(gauge[x]), compose(p[x[1], y[1]], gauge[y]))
        labels[x, y] = z
        labels[y, x] = inverse(z)

    words = []
    for _, w in squares:
        row = 0
        result = eye
        for x, y in successor(w).items():
            e = (x, y) if x[0] == 0 else (y, x)
            row ^= 1 << ids[e]
            result = compose(result, labels[x, y])
        assert result == eye
        words.append(row)
    assert len(ids) - len(primary) + 1 - rank(words) == (m - 1) * (n - 1)
    return common


def main():
    rng = Random(459343)
    tests = 0
    common = 0
    for m, n in ((2, 2), (2, 3), (3, 5), (5, 4)):
        for a, b in product((1, 2, 3), repeat=2):
            common += check(m, n, a, b, rng)
            tests += 1
    print(
        f"{tests} grids, {common} shared bridges. All rotations, gaps and ranks agree."
    )


if __name__ == "__main__":
    main()
