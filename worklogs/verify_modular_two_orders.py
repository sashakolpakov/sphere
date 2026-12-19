"""Join PX cycles in the four restrictions of a one-vertex modular core."""

from collections import Counter
from random import Random

from verify_five_directed_returns import orbits, parts, plane
from verify_modular_core import compare, core
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, eliminate, mul, perm, transitive
from verify_universal_order_three_pin import (
    connect,
    flag_matchings,
    regina,
    successor,
    top,
)


def insert_cuts(p, a, colour):
    # Isolate an interval orbit, retain the gaps on both sides,
    # and put its ends inside all previous cuts.
    def rec(row):
        if not row:
            return []
        if len(row) == 1 or all(a[x] == y for x, y in zip(row, row[1:] + row[:1])):
            return [(0, x) for x in row]
        for i, x in enumerate(row):
            run = [x]
            while a[run[-1]] != x:
                run.append(a[run[-1]])
            rot = row[i:] + row[:i]
            if rot[: len(run)] == run:
                result = rec(rot[len(run) :])
                # Insert just before the successor, inside the last gap.
                k = result.index((0, rot[len(run)]))
                new = [(colour, x + 1), *((0, y) for y in run), (colour, -x - 1)]
                return result[:k] + new + result[k:]
        raise AssertionError("Missing interval")

    return rec(list(p))


def gaps(circle):
    start = next(i for i, (c, t) in enumerate(circle) if not c)
    out = {}
    marks = []
    for c, t in circle[start + 1 :] + circle[: start + 1]:
        if c:
            marks.append((c, t))
        else:
            out[t] = marks
            marks = []
    return out


def rotation(circle, colour, n):
    row = [t for t in circle if t[0] in (0, colour)]
    idx = {e: i for i, e in enumerate(row)}

    def next_end(i):
        j = idx[0, i]
        while True:
            c, t = row[(j + 1) % len(row)]
            if not c:
                return t
            j = idx[c, -t]

    a = tuple(next_end(i) for i in range(n))
    assert cycles(a) == 1 + sum(bool(c) for c, t in row) // 2
    return a


def noncrossing(marks):
    stack = []
    for t in marks:
        if stack and stack[-1] == -t:
            stack.pop()
        else:
            stack.append(t)
    assert not stack


def check_vertices(circle, x):
    n = len(x)
    p = successor([t for c, t in circle if not c])
    a, d = [rotation(circle, c, n) for c in (1, 2)]
    f, h = mul(a, x), mul(d, x)
    for l, r in [(a, x), (d, x), (a, d)]:
        assert transitive(l, r) and plane(l, r)
    for c in (1, 2):
        noncrossing([t for k, t in circle if c == k])
    assert plane(f, h)
    assert len(parts(f, h)) == n // 2 + 3 - cycles(a) - cycles(d)
    u = orbits(a)
    v = orbits(d)
    rows = [[u[i] + 1, -u[j] - 1, n + v[i] + 1, -n - v[j] - 1] for i, j in parts(x)]
    assert nullity((perm(2 * n),), rows) == 2 * n - cycles(a) - cycles(d) + 2
    return a, d, p, mul(p, x)


def check_final(circle, x, p, q):
    n = len(x)
    assert cycles(q) == 1 and len(circle) == 2 * n
    g = gaps(circle)
    words = [[1]]
    for c in (1, 2):
        at = {t: i for i, row in g.items() for k, t in row if k == c}
        for order in (p, q):
            noncrossing([t for i in parts(order)[0] for k, t in g[i] if k == c])
        assert len(at) * 2 == n
        words.extend([[i + 1, -at[-t] - 1] for t, i in at.items() if t > 0])
    words.extend([[-i - 1, p[j] + 1, -j - 1, p[i] + 1] for i, j in parts(x)])
    assert nullity((perm(n),), words) == 0
    eliminate(words, n)
    N = len(circle)
    moves = [perm(N)] * 9
    moves[3] = perm(N, tuple(range(N)))
    pos = {e: i for i, e in enumerate(circle)}
    for c, j in [(1, 3), (2, 7)]:
        moves[j - 1] = perm(
            N, *[(v, pos[c, -t]) for (k, t), v in pos.items() if k == c and t > 0]
        )
    moves[0] = perm(N, *[(pos[0, i], pos[0, j]) for i, j in parts(x)])
    rank, order, labels, proj = core(moves)
    assert rank == n and len(order) == 1
    compare(moves, order, labels, proj)


def transfer(a, d, x, rng):
    start = top(a, d)
    x = tuple(x)
    red, blue = [gaps(insert_cuts(start, r, c)) for r, c in ((a, 1), (d, 2))]
    circle = [e for v in start for e in red[v] + blue[v] + [(0, v)]]
    out = Counter()
    ca, cd, p, q = check_vertices(circle, x)
    assert (ca, cd) == (tuple(a), tuple(d))
    init = cycles(q)
    t = len(x) // 2 + 2 - cycles(a) - cycles(d)
    while cycles(q) > 1:
        n = len(x)
        old = cycles(q)
        r = orbits(q)
        pairs = [
            (c, i, j)
            for c, z in [(1, d), (2, a)]
            for w in parts(mul(z, x))
            for i in w
            for j in w
            if r[i] != r[j]
        ]
        if pairs:
            c, i, j = rng.choice(pairs)
            out[c] += 1
            u = circle.index((0, i))
            circle[u:u] = [(c, n + 1), (0, n), (c, -n - 1)]
            circle.insert(circle.index((0, j)), (0, n + 1))
        else:
            i = rng.choice([v for v, j in enumerate(x) if r[v] != r[j]])
            out[3] += 1
            assert all(
                i not in row or x[i] not in row for row in parts(mul(a, x), mul(d, x))
            )
            u = circle.index((0, i))
            circle[u : u + 1] = [
                (2, n + 1),
                (1, n + 1),
                (0, n),
                (1, -n - 1),
                (0, i),
                (2, -n - 1),
                (0, n + 1),
            ]
        x += (n + 1, n)
        a, d, p, q = check_vertices(circle, x)
        assert cycles(q) == old - 1
    assert out.total() == init - 1 and out[3] == t
    check_final(circle, x, p, q)
    return out


def main():
    rng = Random(6048)
    totals = Counter()
    for n in range(1, 11):
        p = tuple(range(2 * n))
        x = perm(2 * n, *zip(p[::2], p[1::2]))
        for s in {0, n // 2, n}:
            a = perm(2 * n, p[s * 2 :] + p[: 2 * s : 2])
            d = successor(list(p))
            totals += transfer(a, d, x, rng)
    for tri in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        totals += transfer(*connect(*flag_matchings(tri)), rng)
    assert set(totals) == {1, 2, 3}
    print(
        "Two orders, three insertions by colour, full words and potential elimination",
        totals,
    )


if __name__ == "__main__":
    main()
