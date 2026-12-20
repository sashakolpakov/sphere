"""Check three-layer character defects by exact rational elimination."""

from collections import Counter
from math import gcd
from random import Random

from verify_commuting_banks import centralizer
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def rank(rows):
    """Signed letters represent integer coefficients, with repetitions retained."""
    basis = {}
    for word in rows:
        row = Counter()
        for x in word:
            row[abs(x)] += 1 if x > 0 else -1
        row = {j: v for j, v in row.items() if v}
        while row:
            i = min(row)
            if i not in basis:
                basis[i] = row
                break
            pivot = basis[i]
            den = gcd(row[i], pivot[i])
            x, y = pivot[i] // den, row[i] // den
            row = {j: x * v for j, v in row.items()}
            for j, v in pivot.items():
                row[j] = row.get(j, 0) - y * v
            den = gcd(*row.values())
            row = {j: v // den for j, v in row.items() if v}
    return len(basis)


def dimensions(a, A, b, B, p):
    n = len(a)
    ia, ib = inv(a), inv(b)
    g, h, r, s = [[i + n * j + 1 for i in range(n)] for j in range(4)]
    # r,s are potentials on the orbits of (a,A),(b,B) respectively.
    pins = [
        [x[orbit[0]]] for gen, x in (((a, A), r), ((b, B), s)) for orbit in parts(*gen)
    ]
    u = list(pins)
    for i in range(n):
        u.extend(
            [
                [h[i], g[A[i]], -g[i], -h[ia[i]]],
                [g[i], h[B[i]], -h[i], -g[ib[i]]],
                [-g[a[A[i]]], r[i], -r[a[i]]],
                [h[A[i]], r[i], -r[A[i]]],
                [-h[i], s[i], -s[b[i]]],
                [g[ib[i]], s[i], -s[B[i]]],
            ]
        )
    dim = 4 * n - rank(u)

    # Test the specific three-block subspace (4) separately as well.
    d = len(p)
    for i, pi in enumerate(p):
        u.extend(
            [
                [g[i], g[d + i]],
                [g[i], g[2 * d + i]],
                [h[i], -g[i], -g[pi]],
                [h[d + i]],
                [h[2 * d + i]],
            ]
        )
    special = 4 * n - rank(u)

    # Independent computation using the actual mixed cycles. After setting
    # the second potential to zero, X is the difference of the two potentials.
    X = list(range(1, n + 1))
    rows = []
    for m, q in ((a, B), (A, b), (mul(a, A), mul(b, B))):
        for orbit in parts(mul(q, m)):
            rows.append([x for i in orbit for x in (-X[i], X[m[i]])])
    direct = n - rank(rows) - len(pins) + 1
    return dim, direct, special


def lattice_dimension(data, mode):
    """Compute the actual b1 with one primitive lattice word per orbit."""
    n = len(data[0])
    rows = []
    for j in (0, 2):
        x, y = data[j : j + 2]
        for i in range(n):
            rows.append(
                [
                    n * j + i + 1,
                    n * (j + 1) + x[i] + 1,
                    -(n * j + y[i] + 1),
                    -(n * (j + 1) + i + 1),
                ]
            )
        for orbit in parts(x, y):
            # A shortest return in either generator, or in their product,
            # is primitive in the lattice since the direction is primitive.
            path = (j, j + 1) if mode == 2 else (j + mode,)
            root = i = orbit[0]
            word = []
            while True:
                for k in path:
                    word.append(n * k + i + 1)
                    i = data[k][i]
                if i == root:
                    break
            rows.append(word)
    for path in ((0, 3), (1, 2), (1, 0, 3, 2)):
        step = mul(*(data[k] for k in reversed(path)))
        for orbit in parts(step):
            word = []
            for site in orbit:
                i = site
                for k in path:
                    word.append(n * k + i + 1)
                    i = data[k][i]
                assert i == step[site]
            rows.append(word)
    return 4 * n - rank(rows) - (n - 1)


def induced(p, e):
    rows = parts(mul(p, p))
    label = {x: i for i, row in enumerate(rows) for x in row}

    def factor(g):
        out = tuple(label[g[row[0]]] for row in rows)
        assert all(label[g[i]] == out[label[i]] for i in range(len(p)))
        return out

    return factor(p), factor(e)


def defects(p, e, f):
    d = len(p)
    D = mul(p, inv(e))
    t = mul(e, f)
    H = mul(p, f)
    assert mul(D, t) == H
    o = len(parts(e, D))
    c = len(parts(D, t))
    l = len(parts(e, D, t))
    beta = cycles(D) + l - o - c
    two_g1 = d + 2 * c - cycles(D) - cycles(t) - cycles(H)
    r, s = induced(p, e)
    assert len(parts(r, s)) == o
    two_g2 = len(r) + 2 * o - cycles(r) - cycles(s) - cycles(mul(r, s))
    assert min(beta, two_g1, two_g2) >= 0
    assert not two_g1 % 2 and not two_g2 % 2
    return beta, two_g1, two_g2, l


def check(p, e, f, j=None, rho=None, mode=0):
    d = len(p)
    t = mul(e, f)
    original = j is None
    if original:
        assert transitive(e, f) and cycles(t) + cycles(e) + cycles(f) == d + 2
        j = rho = perm(d)
    assert transitive(p, e, f, j, rho)
    assert mul(e, p, p) == mul(p, p, e)
    ip = inv(p)
    H, S, K = mul(p, f), mul(p, e), mul(ip, ip)
    q = mul(j, ip)
    X = mul(j, f)
    a = tuple(range(d, 2 * d)) + tuple(range(d)) + tuple(2 * d + i for i in H)
    b = K + tuple(range(2 * d, 3 * d)) + tuple(range(d, 2 * d))
    A = tuple(d + i for i in p) + p + tuple(2 * d + i for i in rho)
    B = S + tuple(2 * d + i for i in q) + tuple(d + i for i in q)
    assert mul(a, A) == mul(A, a) and mul(b, B) == mul(B, b)
    P, Q = mul(b, B, a, inv(b)), mul(b, A)
    assert transitive(a, A, b, B)
    assert cycles(P) == cycles(mul(j, e, X)) and cycles(Q) == cycles(rho)
    assert cycles(mul(P, Q)) == cycles(e) + cycles(j) + cycles(mul(X, rho))
    s = cycles(P) + cycles(Q) + cycles(mul(P, Q))
    r = len(parts(P, Q))
    u, direct, special = dimensions(a, A, b, B, p)
    assert direct >= u - r + 1
    if s == 3 * d + 2 * r:
        assert direct == u - r + 1
    beta, g1, g2, l = defects(p, e, f)
    D = mul(p, inv(e))
    c = len(parts(D, t))
    o = len(parts(D, e))
    dj, dr = d - cycles(j), d - cycles(rho)
    assert u >= special >= cycles(e) - o + g2 - dj - dr - cycles(H) + c
    if not original:
        b1 = lattice_dimension((a, A, b, B), mode)
        assert direct <= b1 and l - 1 <= dj + dr
        assert s >= 3 * d + 1 + r - b1
        assert cycles(e) + cycles(t) >= d + 1 + r - cycles(X) - dj - b1
        assert beta + g1 + g2 <= cycles(X) - 1 + 2 * dj + dr + (l - 1) + 2 * b1
        return r, s == 3 * d + 2 * r, l > 1
    assert transitive(P, Q)
    assert cycles(P) == cycles(t) and cycles(Q) == d
    assert cycles(mul(P, Q)) == d + cycles(e) + cycles(f)
    assert cycles(P) + cycles(Q) + cycles(mul(P, Q)) == 3 * d + 2
    data = beta, g1, g2, cycles(f) - 1
    assert special >= beta + g1 + g2 - data[-1], (p, e, f, data, special)
    return data, u


def partner(e, rng):
    """Build a transitive plane pair, then trade face splits for cycle joins."""
    d = len(e)
    f = perm(d)
    while len(orbits := parts(e, f)) > 1:
        a, b = rng.sample(orbits, 2)
        f = mul(f, perm(d, (rng.choice(a), rng.choice(b))))
    assert cycles(mul(e, f)) == 1
    target = rng.randint(1, cycles(f))
    while cycles(f) > target:
        labels = {j: i for i, row in enumerate(parts(f)) for j in row}
        candidates = [
            (i, j)
            for row in parts(mul(e, f))
            for i in row
            for j in row
            if i < j and labels[i] != labels[j]
        ]
        f = mul(f, perm(d, rng.choice(candidates)))
    return f


def sample(rng, d, k):
    order = rng.sample(range(d), d)
    if k % 3 == 0:
        p = tuple(order)
    elif k % 3 == 1:
        p = perm(d, *(tuple(order[i : i + 2]) for i in range(0, d, 2)))
    else:
        p = perm(d, *(tuple(order[i : i + 4]) for i in range(0, d, 4)))
    g = centralizer(dict(enumerate(mul(p, p))), rng)
    e = tuple(g[i] for i in range(d))
    f = partner(e, rng)
    if k % 2:
        f = inv(mul(e, f))
    return p, e, f


def targeted():
    # Each line attains the lower bound. The first three isolate its summands.
    cases = [
        ((1, 2, 3, 0), (0, 3, 2, 1), (1, 2, 3, 0), (1, 0, 0, 0)),
        ((2, 0, 1), (0, 1, 2), (2, 0, 1), (0, 2, 0, 0)),
        ((1, 0, 3, 2), (3, 2, 0, 1), (2, 3, 1, 0), (0, 0, 2, 0)),
        ((1, 2, 0), (1, 2, 0), (0, 2, 1), (1, 0, 0, 1)),
        ((1, 0, 4, 5, 2, 3), (2, 4, 5, 0, 3, 1), (3, 1, 2, 4, 0, 5), (1, 2, 2, 3)),
        (
            (3, 5, 4, 0, 2, 6, 1),
            (2, 1, 3, 4, 0, 5, 6),
            (6, 3, 5, 1, 2, 4, 0),
            (0, 2, 2, 2),
        ),
    ]
    for p, e, f, expected in cases:
        data, dim = check(p, e, f)
        assert (data, dim) == (expected, sum(expected[:3]) - expected[-1])


def generalized(rng):
    seen = set()
    for d in range(2, 13):
        for k in range(9):
            p, e, _ = sample(rng, d, k)
            if k % 4 == 0:
                p = e = perm(d)
            f = tuple(rng.sample(range(d), d)) if k % 4 else perm(d)
            h = mul(p, f)
            g = centralizer(dict(enumerate(h)), rng)
            rho = tuple(g[i] for i in range(d))
            j = tuple(rng.sample(range(d), d))
            if not transitive(p, e, f, j, rho):
                j = perm(d, tuple(range(d)))
            r, plane, disconnected = check(p, e, f, j, rho, k % 3)
            seen.add((r > 1, plane, disconnected))
    for i in range(3):
        assert {t[i] for t in seen} == {False, True}


if __name__ == "__main__":
    targeted()
    rng = Random(169741)
    for d in range(1, 18):
        for k in range(12):
            check(*sample(rng, d, k))
    print("Six sharp cases and 204 randomized plane pairs passed.")
    generalized(rng)
    print("99 actions with additional transports and primitive words passed.")
