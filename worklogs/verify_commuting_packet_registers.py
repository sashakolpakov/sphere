"""Phase arithmetic, the tree relations and the index-two action."""

from itertools import permutations, product
from random import Random

from verify_five_directed_returns import parts
from verify_individual_cycle_thinning import rotations, signed_test
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def build(r, h, s):
    m = len(r)
    S = range(m)
    p = mul(h, s)
    t = mul(p, r)
    H = mul(t, s)
    K = mul(H, r)
    l = inv(r)
    A, B, C, D, E, F = [list(range(i * m, (i + 1) * m)) for i in range(6)]
    ab = lambda v: [[A[i] for i in c] for c in parts(v)]
    bank = [[v[i] for i in c for v in (B, C)] for c in parts(h)]
    base = [[v[i] for i in c for v in (F, A, E, D)] for c in parts(r)] + bank
    lf = [[F[i], A[i], E[i], D[i]] for i in S] + bank
    rf = [[E[l[i]], D[l[i]], F[i], A[i]] for i in S] + bank
    lj = [[v[i] for i in c for v in (B, D, F, A, E, C)] for c in parts(h)]
    rj = [
        [w for i in c for w in (C[s[i]], D[l[i]], F[i], A[i], E[l[i]], B[p[i]])]
        for c in parts(h)
    ]
    le = [[B[i], D[i], F[i]] for i in S] + [[E[i], C[i]] for i in S] + ab(h)
    re = [[C[s[i]], D[l[i]], F[i]] for i in S] + [[E[l[i]], B[p[i]]] for i in S] + ab(h)
    pin = [[F[0], A[0]], [E[0], D[0]]] + lf[1:]
    ps = list(map(rotations, [base, lf, pin, lf, lj, le, re, rj, rf]))
    return H, K, t, ps


def lifted(ps):
    n = len(ps[0])
    b = len(ps)
    m = n // 6
    M = n * b
    p = tuple((i + n) % M for i in range(M))
    q = tuple(t * n + g[i] for t, g in enumerate(ps) for i in range(n))
    pp = tuple(k * M + j for k in (0, 1) for j in p)
    qq = tuple((k ^ (1 <= j % n // m <= 4)) * M + j for k in (0, 1) for j in q)
    return p, q, pp, qq


def evaluate(seq, identity):
    x = identity
    for g in seq:
        x = mul(x, g)
    return x


def verify_groups(h, H, K, t, ps):
    # All assignments of the free b letters into S3 for small inputs.
    m = len(h)
    identity = perm(3)
    for b in product(permutations(range(3)), repeat=m):
        z = tuple(b[j] for j in t)
        y = tuple(mul(b[i], z[i]) for i in range(m))
        values = y + b + z + z + tuple(map(inv, z)) + tuple(map(inv, y))
        original = all(
            evaluate([values[i] for i in c], identity) == identity
            for phase in ps
            for c in parts(phase)
        )
        collapsed = all(z[i] == z[K[i]] and y[i] == y[H[i]] for i in range(m)) and all(
            evaluate([y[i] for i in c], identity) == identity for c in parts(h)
        )
        assert original == collapsed


def decode(pp, qq, other, marks):
    # Anonymous lifted pair and one block. Propagate it by both generators.
    blocks = [(0, other)]
    paired = {0: other, other: 0}
    for x, y in blocks:
        for g in (pp, qq):
            u, w = g[x], g[y]
            if u not in paired:
                paired[u] = w
                paired[w] = u
                blocks.append((u, w))
            assert paired[u] == w
    assert len(paired) == len(pp)
    pos = {x: i for i, c in enumerate(blocks) for x in c}
    p, q = [tuple(pos[g[x]] for x, _ in blocks) for g in (pp, qq)]
    types = {pos[x]: kind for x, kind in marks.items()}
    own = {}
    for x in types:
        y = x
        for i in range(9):
            own[y] = x
            y = p[y]
        assert y == x

    def step(x, i):
        for _ in range(i):
            x = p[x]
        return own[q[x]]

    m = len(types) // 6
    for root, kind in types.items():
        if kind != 5:
            continue
        f = []
        a = []
        c = []
        x = root
        for _ in range(m):
            f.append(x)
            a.append(step(x, 0))
            c.append(step(step(a[-1], 4), 4))
            for _ in range(4):
                x = step(x, 0)
        hh = []
        for x in a:
            for _ in range(6):
                x = step(x, 4)
            hh.append(a.index(x))
        yield tuple(hh), tuple(c.index(step(x, 6)) for x in f)


def verify(h, s, check_signed=False, check_groups=False):
    assert mul(h, s) == mul(s, h)
    m = len(h)
    r = perm(m, list(range(m)))
    H, K, t, ps = build(r, h, s)
    assert cycles(H) + cycles(K) == m + 1 and transitive(H, K)
    assert [6 * m - cycles(mul(inv(ps[i]), ps[(i + 1) % 9])) for i in range(9)] == [
        m - 1,
        1,
        1,
        m,
        2 * m,
        4 * m - 2,
        2 * m,
        m,
        m - 1,
    ]
    if check_groups:
        verify_groups(h, H, K, t, ps)
    p, q, pp, qq = lifted(ps)
    M = len(p)
    for x, y in (
        (p, pp),
        (q, qq),
        (mul(inv(p), inv(q), p, q), mul(inv(pp), inv(qq), pp, qq)),
    ):
        assert cycles(y) == 2 * cycles(x)
        assert all(y[i] % M == x[i % M] for i in range(2 * M))
    assert cycles(mul(inv(p), inv(q), p, q)) == M + 2 - 12 * m
    assert transitive(pp, qq)
    rho = tuple(Random(m).sample(range(2 * M), 2 * M))
    marks = {rho[i]: i // m for i in range(6 * m)}
    other = rho[(rho.index(0) + M) % (2 * M)]
    assert (h, s) in decode(
        mul(rho, pp, inv(rho)), mul(rho, qq, inv(rho)), other, marks
    )
    if check_signed:
        signed_test(pp, qq)


def main():
    verify((0, 2, 1), (0, 2, 1), True, True)
    verify((0, 1, 2, 4, 3), (1, 2, 0, 3, 4), True)
    for m in (3, 5, 7, 11):
        # H=1, K=r, all h returns are singleton products.
        verify(
            perm(m),
            tuple((i + (m - 1) // 2) % m for i in range(m)),
            check_groups=(m == 3),
        )
    print(
        "Commuting words, tree reduction, index-two returns and anonymous block decoding verified."
    )


if __name__ == "__main__":
    main()
