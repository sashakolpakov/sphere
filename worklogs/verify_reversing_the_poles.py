"""Check the pole reversal and unit increment in free words and over S3."""

from collections import defaultdict
from itertools import permutations, product

from verify_five_site_signed_wires import components, trace
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_three_step_incidences import det, matrix


def back(w):
    return tuple(-x for x in reversed(w))


def times(*args):
    w = []
    for v in args:
        for a in v:
            if w and w[-1] == -a:
                w.pop()
            else:
                w.append(a)
    return tuple(w)


def words():
    b, c, d = (1,), (2,), (3,)
    q = [b, c, d]
    p = [times(b, back(d), b), b, c]
    active = [times(back(p[(j + 1) % 3]), p[j]) for j in range(3)]
    u = [active[0], active[1], back(active[2])]
    o = [times(c, back(d), b), times(d, back(c), b), times(d, back(b), c)]
    for j in range(3):
        k = (j + 1) % 3
        assert o[j] == times(q[k], active[j])
        assert p[k] == times(p[j], back(active[j]))
        assert times(back(q[k]), p[j]) == (u[j - 1] if j != 2 else back(u[j - 1]))
    left = [times(a, back(v)) for a, v in zip(o, q, strict=True)]
    right = [times(back(a), v) for a, v in zip(o, q, strict=True)]
    assert not times(*reversed(left)) and not times(*right)
    f = [(), left[1], back(left[0])]
    g = [(), back(right[0]), right[2]]
    h = [times(back(f[i - 1]), f[i]) for i in range(3)]
    for i in range(3):
        assert times(back(f[i]), o[i], g[i]) == times(back(h[i]) if i == 1 else h[i], b)
        assert times(back(g[(i + 1) % 3]), g[i]) == times(back(b), back(h[i]), b)
    # Unit increment: arbitrary internal X and input V
    x, v = b, c
    pp = times(back(x), v)
    E = F = back(x)
    D = times(back(pp), E)
    assert times(E, back(D)) == pp
    assert times(back(F)) == x
    assert times(x, back(pp)) == times(x, back(v), x)


def matching(rows, m):
    def index(i):
        return abs(i) - 1 + (m if i < 0 else 0)

    edges = [
        (index(-i), index(j))
        for row in rows
        for i, j in zip(row, row[1:] + row[:1], strict=True)
    ]
    used = {i for edge in edges for i in edge}
    return from_cycles(edges + [(i,) for i in range(2 * m) if i not in used])


def rotation(m, opposite):
    return from_cycles(
        [
            tuple(3 * j + k + s * m for k in range(3)[:: -1 if s and opposite else 1])
            for j in range(m // 3)
            for s in range(2)
        ]
    )


def check_local(rows, external, opposite):
    y = matching(rows, 12)
    c = rotation(12, False)
    b = tuple((j + 12) % 24 for j in range(24))
    out = [x - 1 for x in external] + [x + 11 for x in external]
    assert components(y, c) == components(*[y, c, b]) + 1 == 2
    assert trace(mul(c, y), out) == rotation(3, opposite)
    assert len(cycles(mul(c, y))) == 5
    for i in range(24):
        todo = [i]
        seen = {i}
        while todo:
            k = todo.pop()
            for j in [y[k], c[k]]:
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
        assert set(out) & seen


def insert():
    return [(-1, 5, 7), (8, 10, -11), (6, 9, 12)]


def replace():
    return [(-2, 6, 10), (-5, 9, 11), (-8, 3, -12)]


def chart(rows):
    m = len(rows)
    c0 = rotation(3 * m, True)
    y0 = matching(rows, 3 * m)
    assert components(c0, y0) == 1 and len(cycles(mul(c0, y0))) == m + 2

    def external(i):
        j, k = divmod(abs(i) - 1, 3)
        return (12 * j + 3 * k + 1) * (1 if i > 0 else -1)

    new = [tuple(map(external, row)) for row in rows]
    for i in range(m):
        for row in replace():
            new.append(tuple((abs(x) + 12 * i) * (1 if x > 0 else -1) for x in row))
    y = matching(new, 12 * m)
    c = rotation(12 * m, False)
    b = tuple((j + 12 * m) % (24 * m) for j in range(24 * m))
    assert components(c, y) == 1 and len(cycles(mul(c, y))) == 4 * m + 2
    assert all(len(s) == 3 for s in cycles(mul(y, b)))
    signed = [
        [
            sum((1 if x > 0 else -1) for x in row if (abs(x) - 1) // 3 == j)
            for j in range(m)
        ]
        for row in rows
    ]
    assert matrix(b, y, c, mul(y, c))[0] == det(signed) ** 2


group = list(permutations(range(3)))
M = [[group.index(mul(x, y)) for y in group] for x in group]
I = [group.index(inv(x)) for x in group]


def power(x, k):
    t = 0
    for _ in range(abs(k)):
        t = M[t][x if k > 0 else I[x]]
    return t


def read(values, i):
    return values[i - 1] if i > 0 else I[values[-i - 1]]


def local_assignments(inc):
    for q in product(range(6), repeat=3):
        b, c, d = q
        o = [M[M[c][I[d]]][b], M[M[d][I[c]]][b], M[M[d][I[b]]][c]]
        shift = [power(M[a][I[v]], k) for a, v, k in zip(o, q, inc, strict=True)]
        yield (
            tuple(M[t][a] for t, a in zip(shift, o, strict=True)),
            tuple(M[t][v] for t, v in zip(shift, q, strict=True)),
        )


def w_count(rows, inc):
    def valid(o, q):
        return all(
            read(q, j) == I[M[read(o, s)][read(o, t)]]
            for row in rows
            for j, s, t in (row, row[1:] + row[:1], row[2:] + row[:2])
        )

    tables = [list(local_assignments(inc[i : i + 3])) for i in range(0, len(inc), 3)]
    if len(rows) <= 2:
        return sum(
            valid(sum(o, ()), sum(q, ()))
            for o, q in (zip(*t, strict=True) for t in product(*tables))
        )
    # For the three-variable fixture the first two tuples force the
    # predecessor tuple of the third pole, one coordinate per row.
    lookup = defaultdict(list)
    for o, q in tables[-1]:
        lookup[q].append(o)
    n = 0
    for (a, p), (b, v) in product(*tables[:2]):
        o = a + b
        tail = [None] * 3
        for row in rows:
            r = next(j for j, i in enumerate(row) if abs(i) > 6)
            i, j, k = row[r:] + row[:r]
            w = M[read(o, j)][read(o, k)]
            tail[abs(i) - 7] = I[w] if i > 0 else w
        q = tuple(tail)
        n += sum(valid(o + u, p + v + q) for u in lookup[q])
    return n


def reduced_count(rows, inc):
    n = 0
    nonabelian = 0
    m = len(rows)
    for letters in product(range(6), repeat=2 * m):
        x = letters[:m]
        pole = [0] * (3 * m)
        for j, row in enumerate(rows):
            d = letters[m + j]
            ell = 2 + sum((1, -1, 1)[(abs(i) - 1) % 3] + inc[abs(i) - 1] for i in row)
            rhs = power(d, -ell)
            lhs = 0
            for i in row:
                k = abs(i) - 1
                a = x[k // 3] if i > 0 else I[x[k // 3]]
                lhs = M[lhs][a]
                out = M[M[I[a]][d]][a]
                pole[k] = d if i > 0 else I[out]
                d = out
            if lhs != rhs or d != letters[m + j]:
                break
        else:
            if all(
                M[M[pole[i]][pole[i + 1]]][pole[i + 2]] == 0 for i in range(0, 3 * m, 3)
            ):
                n += 1
                nonabelian += any(M[u][v] != M[v][u] for u in letters for v in letters)
    return n, nonabelian


if __name__ == "__main__":
    words()
    check_local(replace(), [1, 4, 7], True)
    check_local(insert(), [4, 2, 3], False)
    noncommuting = 0
    count = 0
    for rows in [
        ((1, 2, -3),),
        ((1, 2, 3),),
        ((1, -2, 4), (3, 5, -6)),
        ((1, 2, 4), (3, 5, -6)),
        ((1, 2, 4), (3, 5, 6)),
        ((1, 4, 7), (2, 5, 8), (3, -9, 6)),
    ]:
        chart(rows)
        for inc in ([0] * (3 * len(rows)), [2, 1, 0] * len(rows)):
            n, w = reduced_count(rows, inc)
            assert n == w_count(rows, inc)
            noncommuting += w
            count += 1
    assert noncommuting
    print(
        "Local free words, rotations and",
        count,
        "S3 comparisons,",
        noncommuting,
        "noncommuting solutions",
    )
