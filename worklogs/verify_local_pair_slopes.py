"""Exact tests of local-pair-slopes-in-the-cubic-mother.md using integer arithmetic and S3."""

from itertools import permutations, product
from math import prod


def mul(p, q):
    return tuple(p[i] for i in q)


def inverse(p):
    q = list(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def cycles(p):
    seen = set()
    rows = []
    for i in range(len(p)):
        if i not in seen:
            row = []
            while i not in seen:
                seen.add(i)
                row.append(i)
                i = p[i]
            rows.append(row)
    return rows


def permutation(rows):
    p = [None] * sum(map(len, rows))
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1], strict=True):
            assert p[i] is None
            p[i] = j
    return tuple(p)


def plane(s, d):
    if sum(len(cycles(r)) for r in (s, d, mul(s, d))) != len(s) + 2:
        return False
    seen = {0}
    while True:
        more = {r[i] for r in (s, d) for i in seen} - seen
        if not more:
            return len(seen) == len(s)
        seen.update(more)


def roots():
    for n in (2, 4, 6):
        for parts in {(n,), (2,) * (n // 2), (n - 2, 2)}:
            if 0 in parts:
                continue
            rows = []
            j = 0
            for length in parts:
                rows.append(list(range(j, j + length)))
                j += length
            t = permutation(rows)
            d = mul(t, t)
            for s in permutations(range(n)):
                if plane(s, d):
                    yield t, s


def eliminate(matrix, width):
    """Integer row echelon form of the first width columns, tracking operations."""
    a = [row[:] for row in matrix]
    r = 0
    sign = 1
    for j in range(width):
        for i in range(r + 1, len(a)):
            while a[i][j]:
                q = a[r][j] // a[i][j]
                a[r] = [x - q * y for x, y in zip(a[r], a[i], strict=True)]
                a[r], a[i] = a[i], a[r]
                sign *= -1
        if r < len(a) and a[r][j]:
            r += 1
    return a, sign, r


def det(matrix):
    a, sign, rank = eliminate(matrix, len(matrix))
    return 0 if rank < len(a) else sign * prod(row[i] for i, row in enumerate(a))


def original_matrix(t, k, even, b):
    # Columns x, d. Direct cyclic x-products and the two-site transports.
    n = len(t)
    rows = []
    for row in cycles(k):
        for i in row:
            v = [0] * (2 * n)
            v[n + t[i]] += 1
            v[t[i]] -= 1
            v[i] -= 1
            for j in row:
                v[j] += 1
            rows.append(v)
    for i in even:
        v = [0] * (2 * n)
        v[n + i] -= 1
        v[n + t[i]] += 1
        rows.append(v)
        v = [0] * (2 * n)
        v[n + i] += 1 - b[i]
        v[i] += b[i]
        v[t[i]] += b[i]
        rows.append(v)
    return rows


def test_det(t, s, even, b):
    k = mul(s, t)
    kr, tr = cycles(k), cycles(t)
    q, r = len(kr), len(tr)
    l = [[sum((1 if i in even else -1) for i in c if i in a) for a in tr] for c in kr]
    aug = [row + [int(i == j) for j in range(q)] for i, row in enumerate(l)]
    g, _, rank = eliminate(aug, r)
    basis = [row[r:] for row in g[rank:]]
    assert 1 <= len(basis) <= min(len(cycles(s)), len(cycles(mul(k, t))))
    weights = [2 + 2 * sum(b[i] for i in c) - len(c) for c in kr]
    gram = [
        [sum(x * y * z for x, y, z in zip(a, h, weights, strict=True)) for h in basis]
        for a in basis
    ]
    assert all(x % 2 == 0 for row in gram for x in row)
    index = prod(abs(g[i][i]) for i in range(r)) if rank == r else 0
    predicted = index**2 * abs(det([[x // 2 for x in row] for row in gram]))
    observed = abs(det(original_matrix(t, k, even, b)))
    assert predicted == observed, (t, s, b, predicted, observed)
    return len(basis), index, observed


# Finite-group tests use S3, encoded by indices with identity 0.
GROUP = list(permutations(range(3)))
MULT = [[GROUP.index(mul(x, y)) for y in GROUP] for x in GROUP]
INV = [GROUP.index(inverse(x)) for x in GROUP]


def word(*args):
    h = 0
    for x in args:
        h = MULT[h][x]
    return h


def power(x, m):
    return word(*([x] * (m % 6)))


def sums(x, k):
    out = list(x)
    for c in cycles(k):
        for j, i in enumerate(c):
            out[i] = word(*(x[h] for h in c[j:] + c[:j]))
    return out


def pair_test(xi, t, k, b):
    u = [word(xi[i], xi[j]) for i, j in enumerate(t)]
    if not all(u[k[i]] == word(xi[j], xi[i]) for i, j in enumerate(t)):
        return False
    return all(
        word(*(xi[i] for i in c)) == power(u[c[0]], 1 + sum(b[i] for i in c))
        for c in cycles(k)
    )


def original(x, t, k, even, b):
    u = sums(x, k)
    d = [None] * len(t)
    for i, j in enumerate(t):
        d[j] = word(x[j], INV[u[i]], x[i])
    for i in even:
        j = t[i]
        if d[j] != word(INV[x[i]], d[i], x[i]) or d[i] != word(INV[x[j]], d[j], x[j]):
            return False
        if word(power(d[i], 1 - b[i]), power(word(x[i], x[j]), b[i])):
            return False
    return True


def integrate(xi, t, s):
    d = mul(t, t)
    ds = mul(d, s)
    n = len(t)
    h = [xi[i] for i in inverse(t)]
    u = [word(xi[i], xi[t[i]]) for i in range(n)]
    face = {i: j for j, c in enumerate(cycles(ds)) for i in c}
    values = {0: 0}
    # Integrate directly with a rooted tree on DS cycles. Check consistency
    # on all edges and recover every factor in the order used in (4).
    while len(values) < len(set(face.values())):
        old = len(values)
        for i, j in enumerate(d):
            a = word(INV[h[i]], h[j])
            if face[i] in values:
                values[face[j]] = word(values[face[i]], a)
            elif face[j] in values:
                values[face[i]] = word(values[face[j]], INV[a])
        assert len(values) > old
    assert values[0] == 0
    ell = [values[face[i]] for i in range(n)]
    c = [word(h[i], INV[ell[i]]) for i in range(n)]
    e = [word(u[s[i]], INV[ell[i]]) for i in range(n)]
    for i, j in enumerate(t):
        assert c[i] == c[d[i]] and e[i] == e[s[i]], (t, s, xi, u, h, ell, c, e, i)
        assert e[i] == word(c[j], ell[j], c[i])
        assert xi[i] == word(e[i], INV[c[i]])
    if min(len(cycles(s)), len(cycles(ds))) == 1:
        assert len(set(u)) == 1
        assert all(word(u[0], v) == word(v, u[0]) for v in xi)


def triples(x, t, k, even, b):
    n = len(t)
    rows = []
    y = list(x)
    r = list(t)
    split_pairs = []
    for row in cycles(k):
        while len(row) < 3:
            row.append(len(y))
            r.append(len(y))
            y.append(0)
        while len(row) > 3:
            p = len(y)
            left, right = row[:2], row[2:]
            rows.append([*left, p])
            y.extend([word(*(y[i] for i in right)), word(*(y[i] for i in left))])
            r.extend([p + 1, p])
            split_pairs.append(p)
            row = [*right, p + 1]
        rows.append(row)
    kk = permutation(rows)
    z = mul(r, inverse(kk))
    yy = mul(inverse(r), inverse(kk))
    assert mul(kk, kk) == mul(yy, mul(kk, z))
    assert plane(inverse(z), mul(r, r))
    a = list(r)
    for i in even:
        a[t[i]] = i
    cost = lambda u: len(u) - len(cycles(u))
    assert cost(mul(inverse(r), a)) + cost(mul(r, a)) == cost(mul(r, r))
    d = [None] * len(r)
    for j, i in enumerate(z):
        d[i] = word(y[i], INV[y[kk[j]]], INV[y[j]])
    assert all(d[i] == d[i + 1] == 0 for i in split_pairs)
    assert all(d[j] == word(INV[y[i]], d[i], y[i]) for i, j in enumerate(a))
    for i in even:
        assert word(power(d[i], 1 - b[i]), power(word(y[i], y[t[i]]), b[i])) == 0
    assert all(y[i] == 0 for i in range(n, len(r)) if r[i] == i)


def test_group(t, s, even, b):
    k = mul(s, t)
    old, new = set(), set()
    noncomm = False
    for letters in product(range(6), repeat=len(t)):
        if original(letters, t, k, even, b):
            u = sums(letters, k)
            xi = tuple(
                word(power(a, z), x) for a, z, x in zip(u, b, letters, strict=True)
            )
            assert pair_test(xi, t, k, b)
            old.add(xi)
            triples(letters, t, k, even, b)
        if pair_test(letters, t, k, b):
            u = [word(letters[i], letters[j]) for i, j in enumerate(t)]
            x = tuple(
                word(power(a, -z), v) for a, z, v in zip(u, b, letters, strict=True)
            )
            assert original(x, t, k, even, b) and sums(x, k) == u
            integrate(letters, t, s)
            new.add(letters)
            noncomm |= any(word(i, j) != word(j, i) for i in letters for j in letters)
    assert old == new
    return len(old), noncomm


def main():
    cases = finite = count = noncomm = singular = units = 0
    corank = 0
    for t, s in roots():
        n = len(t)
        even = {i for row in cycles(t) for i in row[::2]}
        for offset in (0, 1):
            if offset:
                even = set(range(n)) - even
            b = [((i * 3 + offset + 1) % 5 - 2) if i in even else 0 for i in range(n)]
            if not offset:
                b = [0] * n
                b[min(even)] = 1 + n // 2 - len(cycles(mul(s, t)))
            dim, index, d = test_det(t, s, even, b)
            corank = max(corank, dim)
            units += d == 1
            singular += index == 0
            cases += 1
            if n <= 4 or (n == 6 and s == (1, 2, 3, 4, 5, 0)):
                amount, hit = test_group(t, s, even, b)
                finite += 1
                count += amount
                noncomm += hit
    assert units and singular and corank > 1 and noncomm
    print(
        f"{cases} determinants, {units} units, {singular} deficient L, max ker rank {corank}"
    )
    print(
        f"{finite} S3 tests, {count} assignments, {noncomm} cases with noncommuting labels"
    )


if __name__ == "__main__":
    main()
