"""Verify the two power assignments on the same connected plane graph."""

from verify_residue_complements import cycles, inv, mul
from verify_reversing_the_poles import chart, matching, rotation


def norm(v):
    a, b, c, d = v
    assert (a * d - b * c) % 11 == 1
    return min(v, tuple(-x % 11 for x in v))


def prod(*items):
    a, b, c, d = 1, 0, 0, 1
    for e, f, g, h in items:
        a, b, c, d = (
            (a * e + b * g) % 11,
            (a * f + b * h) % 11,
            (c * e + d * g) % 11,
            (c * f + d * h) % 11,
        )
    return norm((a, b, c, d))


def back(v):
    a, b, c, d = v
    return norm((d, -b % 11, -c % 11, a))


def conj(v, g):
    return prod(back(g), v, g)


def power(v, n):
    return prod(*([v if n >= 0 else back(v)] * abs(n)))


def verify(x, d, y, b, c, s, ell):
    for i in range(24):
        assert x[i] == x[c[i]] == back(x[b[i]])
        assert d[y[i]] == back(d[i])
        assert d[s[i]] == conj(d[i], x[i])
        assert prod(d[i], d[c[i]], d[c[c[i]]]) == prod()
        assert prod(x[i], x[s[i]], x[s[s[i]]]) == power(d[i], -ell)


def matrices(y, b, c, s, base, rows):
    seeds = [(0, 5, 2, 5), (4, 5, 8, 2), (3, 4, 4, 2), (4, 5, 5, 1)]
    values = [(4, 8, 4, 0), (2, 3, 2, 9), (3, 6, 2, 8), (0, 1, 10, 10)]
    for v in seeds:
        assert all(power(v, n) != prod() for n in range(1, 6)) and power(v, 6) == prod()
    todo = [prod()]
    group = set(todo)
    while todo:
        p = todo.pop()
        for v in values + seeds:
            t = prod(p, v)
            if t not in group:
                group.add(t)
                todo.append(t)
    assert len(group) == 660
    x = [v for v in values for _ in range(3)]
    x += [back(v) for v in x]
    d = [None] * 24
    for row, v in zip(rows, seeds, strict=True):
        for j in row:
            i = abs(j) - 1 + (12 if j < 0 else 0)
            d[i], d[y[i]] = v, back(v)
            v = conj(v, x[i])
    verify(x, d, y, b, c, s, 3)
    # Integrate and interchange the two copies.
    f = {0: prod()}
    while len(f) < 6:
        prev = len(f)
        for i in range(24):
            if base[y[i]] in f:
                f[base[i]] = prod(f[base[y[i]]], d[i])
        assert prev < len(f)
    f = [f[j] for j in base]
    assert all(prod(back(f[y[i]]), f[i]) == d[i] for i in range(24))
    xx = [prod(f[i], x[i], back(f[s[i]])) for i in range(24)]
    dd = [prod(f[i], back(d[i]), back(f[i])) for i in range(24)]
    verify(xx, dd, y, b, c, s, -3)


def fold(edges):
    while True:
        table = {}
        for a, l, b in edges + [(b, -l, a) for a, l, b in edges]:
            p = table.setdefault((a, l), b)
            if p != b:
                edges = [
                    (b if i == p else i, x, b if j == p else j) for i, x, j in edges
                ]
                break
        else:
            return set(edges)


if __name__ == "__main__":
    rows = ((-1, 4, 7), (10, 8, 6), (2, 11, 9), (12, 3, 5))
    chart(rows)
    b = tuple((i + 12) % 24 for i in range(24))
    c = rotation(12, True)
    y = matching(rows, 12)
    z = mul(y, c)
    s = mul(y, b)
    assert tuple(map(len, cycles(z))) == (3, 7, 7, 3, 2, 2)
    base = {v: j for j, row in enumerate(cycles(z)) for v in row}
    base = [base[i] for i in range(24)]
    assert base[:12] == [0, 1, 2, 2, 3, 0, 2, 4, 1, 1, 2, 5]
    for i in range(24):
        assert base[b[c[i]]] == base[s[i]]
        assert base[s[b[c[i]]]] == base[i]
    assert s == inv(mul(b, y))
    matrices(y, b, c, s, base, rows)
    edges = [(base[i], i // 3 + 1, base[s[i]]) for i in range(12)]
    assert len(fold(edges)) == 12
    expanded = edges[:9]
    for j, (a, l, b) in enumerate(edges[9:], 6):
        assert l == 4
        expanded.extend([(j, 2, a), (b, 3, j)])
    loops = fold(expanded)
    assert all(i == j for i, x, j in loops) and len({i for i, x, j in loops}) == 1
    assert {x for i, x, j in loops} == {1, 2, 3}
    weights = [-1 if i in (1, 6, 8) else 0 if i == 10 else 1 for i in range(1, 13)]
    assert [2 + sum(weights[abs(i) - 1] for i in row) for row in rows] == [3, 0, 5, 5]
    print(
        "PSL(2,11) of order 660, sign reversal and one-row free substitution verified"
    )
