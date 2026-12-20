"""Verify homogeneous spin obstructions and the fixed-site test for cubic comparisons."""

from collections import Counter
from itertools import product
from math import comb

from verify_relative_involutions import (
    binary_rank,
    components,
    compose,
    cycles,
    inverse,
    mixed,
)


def cc(p):
    return len(list(cycles(p)))


def triple(q, k, y, z):
    n = len(q)
    assert compose(y, y) == list(range(n))
    assert len(list(components(y, z))) == 1
    assert cc(y) + cc(z) + cc(compose(y, z)) == n + 2
    for d in (q, k):
        assert compose(d, d) == compose(y, d, z)
    pi = compose(inverse(q), k)
    beta = compose(inverse(q), pi, q)
    gamma = compose(inverse(z), pi, z)
    assert compose(beta, pi) == gamma
    return pi, beta, gamma


def cycle(n, sites):
    p = list(range(n))
    for u, v in zip(sites, sites[1:] + sites[:1]):
        p[u] = v
    return p


def odd(p, length):
    n = 3 * p + length
    a = list(range(p))
    b = list(range(p, 2 * p))
    c = list(range(2 * p, 3 * p))
    h = list(range(3 * p, n))
    j, z, y = (list(range(n)) for _ in range(3))
    pi = compose(cycle(n, a), cycle(n, b))
    for i in range(p):
        j[a[i]], j[b[-i]] = b[-i], a[i]
        z[a[i]], z[c[i]], z[b[i]] = c[(i + 1) % p], b[i], a[i]
        other = h[1] if i == 0 else b[(i + 1) % p]
        y[a[i]], y[other] = other, a[i]
    for i, k in zip([a[0]] + h, h + [c[1]]):
        z[i] = k
    q = compose(z, j)
    k = compose(q, pi)
    assert compose(q, q, j, inverse(q), inverse(q)) == y
    pi2, beta, gamma = triple(q, k, y, z)
    assert pi == pi2
    assert beta == compose(inverse(cycle(n, a)), cycle(n, c))
    assert gamma == compose(cycle(n, b), cycle(n, c))
    assert cc(z) == 1 and cc(y) == 2 * p + length and cc(compose(y, z)) == p + 1
    assert cc(pi) - len(list(components(pi, beta))) == p - 1

    order = next(iter(cycles(z)))
    assert order[0] == a[0]

    def rot(t):
        return [(k + t) % n for k in range(n)]

    y0 = compose(inverse(order), y, order)
    target = cycle(n, [0, 2])
    for i in range(1, p):
        left = 3 * i + length
        target = compose(target, cycle(n, [left, left + 2]))
    assert y0 == target
    delta = compose(y0, rot(3), y0, rot(-3))
    assert delta == compose(cycle(n, [length + 3, length + 5]), cycle(n, [3, 5]))
    if length == 2:
        tour = delta
    else:
        s = length + 2
        other = compose(rot(s), delta, rot(-s))
        tour = compose(delta, other, inverse(delta), inverse(other))
    assert [sorted(x) for x in cycles(tour) if len(x) > 1] == [
        [length + 1, length + 3, length + 5]
        if length == 2
        else [length + 3, length + 5, length + 7]
    ]
    marks = [int(i in a or i in b) for i in range(n)]
    d = q
    for _ in range(p):
        assert compose(d, d) == compose(y, d, z)
        assert binary_rank(d, z) < n
        assert all(marks[i] ^ marks[d[i]] ^ marks[z[i]] == 0 for i in range(n))
        d = compose(d, pi)
    assert d == q
    if p <= 7 and length == 2:
        for sheets in [2, 3, 5]:
            check_lift(j, z, pi, h[0], marks, sheets)
    return pi, beta, gamma


def check_lift(j, z, pi, seam, marks, sheets):
    n = len(j)

    def lift(d, cut=None):
        return [
            d[i] + n * ((s + (i == cut)) % sheets)
            for s in range(sheets)
            for i in range(n)
        ]

    a, l, t = lift(j), lift(z, seam), lift(pi)
    q = compose(l, a)
    k = compose(q, t)
    y = compose(q, q, a, inverse(q), inverse(q))
    assert cc(l) == 1
    triple(q, k, y, l)
    for d in [q, k]:
        assert all(
            marks[i % n] ^ marks[d[i] % n] ^ marks[l[i] % n] == 0
            for i in range(n * sheets)
        )


def rank_mod(d, z, p):
    basis = {}
    for i, j in enumerate(d):
        row = [0] * len(d)
        row[i] += 1
        row[j] += 1
        row[z[i]] -= 1
        for a in range(len(row)):
            if not row[a] % p:
                continue
            if a not in basis:
                basis[a] = [(x * pow(row[a], -1, p)) % p for x in row]
                break
            row = [(x - row[a] * y) % p for x, y in zip(row, basis[a])]
    return len(basis)


def odd_with_extra(p, plane):
    n = 4 * p
    a, b, c, d = (list(range(p * t, p * (t + 1))) for t in range(4))
    j, z = (list(range(n)) for _ in range(2))
    pi = compose(cycle(n, a), cycle(n, b), cycle(n, d))
    for i in range(p):
        j[a[i]], j[b[-i]] = b[-i], a[i]
        j[d[i]] = d[-i]
        dest = 1 - i if plane and i < 2 else i
        z[a[i]], z[c[i]], z[b[i]], z[d[i]] = c[dest], a[i], d[i], b[2 * i % p]
    q = compose(z, j)
    y = compose(q, q, j, inverse(q), inverse(q))
    assert binary_rank(q, z) == n
    if plane:
        assert p == 3 and (cc(y), cc(z), cc(compose(y, z))) == (8, 4, 2)
        _, beta, gamma = triple(q, compose(q, pi), y, z)
        assert [beta[t[0]] - t[0] for t in (a, b, c, d)] == [2, 0, 1, 1]
        assert [gamma[t[0]] - t[0] for t in (a, b, c, d)] == [0, 1, 1, 2]
    root = q
    for _ in range(p):
        assert compose(root, root) == compose(y, root, z)
        assert rank_mod(root, z, p) < n
        root = compose(root, pi)


def symbolic_spin(trio, p):
    """Monomials encode a universal two-state, five-input table."""
    pi, beta, gamma = trio
    words = [list(range(len(pi))), pi, beta, gamma, compose(pi, inverse(beta))]
    for part in components(*trio):
        n = len(part)
        coeffs = Counter()
        for colors in product((0, 1), repeat=n):
            s = dict(zip(part, colors))
            cells = tuple(
                sorted(sum(s[w[i]] << k for k, w in enumerate(words)) for i in part)
            )
            coeffs[cells] += 1
        for j in range(n + 1):
            coeffs[(0,) * (n - j) + (31,) * j] -= comb(n, j)
        assert all(x % p == 0 for x in coeffs.values())


def test_pins(trio, p):
    pi, beta, gamma = trio
    n = len(pi)
    totals = [0] * (1 << n)
    parts = list(cycles(pi))
    for values in product(range(-1, p), repeat=len(parts)):
        s = [0] * n
        for part, v in zip(parts, values):
            for i in part:
                s[i] = v
        if all((s[i] < 0) == (s[gamma[i]] < 0) for i in range(n)):
            totals[sum(1 << i for i in range(n) if s[i] == 0)] += 1
    for i in range(n):
        bit = 1 << i
        for a in range(1 << n):
            if not a & bit:
                totals[a] += totals[a | bit]
    for mask, count in enumerate(totals):

        def meets(part, mask=mask):
            return any(mask >> i & 1 for i in part)

        expected = all(
            not meets(o) or all(meets(c) for c in parts if c[0] in o)
            for o in components(pi, beta)
        )
        assert count % p == expected


def main():
    pairs = 0
    for m in range(1, 5):
        family = {bits: mixed(bits) for bits in product((0, 1), repeat=m)}
        assert len({v[:3] for v in family.values()}) == 1
        for (s, (_, y, z, q)), (t, (_, _, _, k)) in product(family.items(), repeat=2):
            diff = sum(x != v for x, v in zip(s, t))
            tr = triple(list(q), list(k), list(y), list(z))
            pi, beta, _gamma = tr
            assert cc(pi) - len(list(components(pi, beta))) == 2 * diff
            assert (
                sorted(len(o) for o in components(*tr) if len(o) > 1)
                == [2] * (3 * diff) + [4] * diff
            )
            assert compose(pi, pi) == list(range(10 * m))
            if m == 1 and diff and s == (0,):
                test_pins(tr, 2)
            symbolic_spin(tr, 2)
            pairs += 1
    cases = 0
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 31, 61, 101]:
        for length in [2, 4, 6, 8, 10]:
            if length > 2 and p <= length + 2:
                continue
            tr = odd(p, length)
            if p <= 11:
                symbolic_spin(tr, p)
            if p == 3 and length == 2:
                test_pins(tr, 3)
            cases += 1
    for p in [3, 5, 7, 11, 13]:
        odd_with_extra(p, plane=p == 3)
    print(
        f"Checked {pairs} passing comparisons, {cases} odd-prime charts with all power roots, nine sheet lifts, five extra-orbit families, symbolic spin congruences and all seed sets at n=10,11."
    )


if __name__ == "__main__":
    main()
