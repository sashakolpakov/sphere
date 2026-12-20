"""Test mixed polynomial differences, finite palettes and separated terms."""

from collections import Counter
from itertools import product
from math import prod

from verify_common_cubic_return import det
from verify_mixing_two_cubic_extensions import K, Q, Y, Z
from verify_relative_involutions import components, compose, inverse


def value(f, point):
    x, y = point
    return sum(c * x**a * y**b for (a, b), c in f.items())


def partials(f, point):
    x, y = point
    return (
        sum(c * a * x ** (a - 1) * y**b for (a, b), c in f.items() if a),
        sum(c * b * x**a * y ** (b - 1) for (a, b), c in f.items() if b),
    )


def differences(f, origin):
    """First vary y, then x. Exponents are in the two moving coordinates."""
    u, v = origin
    r, s = Counter(), Counter()
    for (a, b), c in f.items():
        for k in range(a):
            r[k, b] += c * u ** (a - k - 1)
        for k in range(b):
            s[0, k] += c * u**a * v ** (b - k - 1)
    assert (value(r, origin), value(s, origin)) == partials(f, origin)
    return r, s


def points(q, y, s):
    return [(s[i], s[q[i]], s[y[i]]) for i in range(len(q))]


def native(d, z):
    return det(
        [
            [int(j == d[i]) + (j == i) - (j == z[i]) for j in range(len(d))]
            for i in range(len(d))
        ]
    )


def compare(q, d, y, z, s, curves, p):
    assert compose(q, q) == compose(y, q, z)
    assert compose(d, d) == compose(y, d, z)
    labels = points(q, y, s)
    w = [s[j] - s[k] for j, k in zip(d, q)]
    matrix = []
    for i, (f, g) in enumerate(curves):
        a, a0 = labels[d[i]][:2], labels[q[i]][:2]
        b, b0 = labels[d[z[i]]][::2], labels[q[z[i]]][::2]
        assert value(f, a) % p == value(f, a0) % p == 0
        assert value(g, b) % p == value(g, b0) % p == 0
        r, h = (value(u, a) % p for u in differences(f, a0))
        t, u = (value(v, b) % p for v in differences(g, b0))
        step = a[1] - a0[1]
        assert (r * w[i] + h * step) % p == 0
        assert b[1] - b0[1] == step + w[d[i]]
        assert (t * w[z[i]] + u * (step + w[d[i]])) % p == 0
        row = [0] * len(q)
        row[d[i]] += h * u
        row[i] -= r * u
        row[z[i]] += h * t
        assert sum(v * x for v, x in zip(row, w)) % p == 0
        matrix.append(row)
    result = det(matrix) % p
    if result:
        assert all(labels[j] == labels[k] for j, k in zip(d, q))
    return result


def increments(q, y, z, s, family):
    def curve(m, i):
        offsets = {s[m[d[i]]] - s[d[i]] for d in family}
        f = {(0, 0): 1}
        for t in offsets:
            out = Counter()
            for (a, b), c in f.items():
                out[a, b + 1] += c
                out[a + 1, b] -= c
                out[a, b] -= t * c
            f = out
        return f

    return [(curve(q, i), curve(y, z[i])) for i in range(len(q))]


def test_palettes(y, z, family, p):
    n = len(y)
    f = {(p, 0): 1, (1, 0): -1, (0, p): -1, (0, 1): 1}
    curves = [(f, f)] * n
    counts = Counter()
    extra = 0
    for qi, q in enumerate(family):
        assert native(q, z) % p != 0
        for di, d in enumerate(family):
            mu = compose(d, inverse(q))
            second = compose(q, mu, inverse(q))
            assert compose(y, mu, inverse(y)) == compose(mu, second)
            orbits = list(components(mu, second))
            for s in product(range(p), repeat=n):
                match = all(s[j] == s[k] for j, k in zip(d, q))
                paired = match and all(s[y[j]] == s[y[k]] for j, k in zip(d, q))
                assert paired == all(len({s[j] for j in part}) == 1 for part in orbits)
                result = compare(q, d, y, z, s, curves, p)
                assert result == native(d, z) * paired % p
                counts[qi, di] += bool(result)
                extra += match and not paired
            assert counts[qi, di] == p ** len(orbits)
    assert extra > 0
    return counts[0, 1], extra


def interpolation(values):
    """The degree at most two polynomial through (j,values[j]) over F_3."""
    c, a, b = values
    return {(0, 0): c, (1, 0): (b - a) % 3, (2, 0): (2 * (a + b - 2 * c)) % 3}


def degree_two_part(m):
    # x y minus the interpolant to j*m(j).
    f = interpolation([-j * k for j, k in enumerate(m)])
    f[1, 1] = 1
    return f


def expansion(q, y, z, curves):
    """Build the reference coefficients indexed by (row choices, alpha)."""
    n = len(q)
    # Each tuple has three exponents per site.
    zero = (0,) * (3 * n)
    coefficients = {((), zero): 1}
    for i, (f, g) in enumerate(curves):
        r, h = differences(f, (q[i], q[q[i]]))
        t, u = differences(g, (q[z[i]], y[q[z[i]]]))
        new = Counter()
        for role, (left, right, sign) in enumerate(((h, u, 1), (r, u, -1), (h, t, 1))):
            for (a, b), c in left.items():
                for (v, w), e in right.items():
                    factor = sign * c * e % 3
                    if not factor:
                        continue
                    for (roles, alpha), old in coefficients.items():
                        exponents = list(alpha)
                        exponents[3 * i] += a
                        exponents[3 * i + 1] += b
                        exponents[3 * z[i]] += v
                        exponents[3 * z[i] + 2] += w
                        new[roles + (role,), tuple(exponents)] += factor * old
        coefficients = {key: c % 3 for key, c in new.items() if c % 3}
    return coefficients


def separated(q, d, y, z, curves, coefficients):
    n = len(q)
    s = range(n)
    labels = points(q, y, s)
    flat = tuple(v for triple in labels for v in triple)
    deg = [max(a + b for f in pair for a, b in f) for pair in curves]
    coordinate = {}
    for roles in product(range(3), repeat=n):
        dest = [(d[i], i, z[i])[r] for i, r in enumerate(roles)]
        coordinate[roles] = det([[int(j == k) for k in range(n)] for j in dest])
    total = 0
    for (roles, alpha), c in coefficients.items():
        mass = [sum(alpha[3 * i : 3 * i + 3]) for i in range(n)]
        assert all(mass[z[i]] <= deg[z[i]] + deg[i] - 2 for i in range(n))
        assert prod(1 + t for t in mass) <= prod(deg) ** 2
        # The only possible beta in the rank-one expansion for this D.
        beta = tuple(alpha[3 * i + h] for i in inverse(d) for h in range(3))
        row_factor = c * prod(x**a for x, a in zip(flat, beta))
        column_factor = coordinate[roles]
        total += row_factor * column_factor
    return total % 3


def test_expansion():
    y = z = [1, 0, 2]
    family = [[0, 1, 2], [1, 2, 0], [2, 0, 1]]
    terms = 0
    for q in family:
        curves = []
        offsets = [(1, 0, 1, 0), (0, 1, 1, 2), (2, 2, 2, 0)]
        for r, h, t, u in offsets:
            f, g = degree_two_part(q), degree_two_part(y)
            for poly, x, v in ((f, r, h), (g, t, u)):
                poly[3, 0] = x
                poly[1, 0] -= x
                poly[0, 3] = v
                poly[0, 1] = -v
            curves.append((f, g))
        coefficients = expansion(q, y, z, curves)
        terms += len(coefficients)
        for d in family:
            actual = compare(q, d, y, z, range(3), curves, 3)
            assert actual == separated(q, d, y, z, curves, coefficients)
            assert bool(actual) == (d == q)
    return terms


def main():
    terms = test_expansion()
    small = (
        [1, 5, 4, 3, 2, 0],
        [0, 2, 3, 4, 5, 1],
        [[2, 0, 4, 1, 5, 3], [4, 3, 5, 0, 2, 1]],
    )
    stats = []
    for y, z, family, p in ((*small, 3), (Y, Z, [Q, K], 2)):
        for q in family:
            s = [(i + 1) ** 2 for i in q]
            curves = increments(q, y, z, s, family)
            for d in family:
                assert bool(compare(q, d, y, z, s, curves, 257)) == (d == q)
        stats.append(test_palettes(y, z, family, p))
    print(
        f"Checked {terms} exponent terms. Palette coincidences and extra exclusions: {stats}."
    )


if __name__ == "__main__":
    main()
