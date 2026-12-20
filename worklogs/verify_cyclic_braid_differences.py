"""Check the cyclic lifts, their fibre returns and the universal two-block inverse."""

from verify_all_commuting_registers import based, invariants
from verify_braid_cycle_matching import W, build, u, v, v1
from verify_diagonal_factorizations import s3count
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    reduce_word,
    transitive,
)

# U,V, and UVU(VUV)^(-1) read in traversal order.
WORDS = [(1,), (2,), (-2, -1, -2, 1, 2, 1)]


def lifts(bs):
    d = len(bs[0])
    n = len(bs) * d
    return tuple((j + d) % n for j in range(n)), tuple(
        i * d + x for i, b in enumerate(bs) for x in b
    )


def differences(bs):
    rows = [[x + 1] for x in range(len(bs[0]))]
    for b in reversed(bs):
        rows = [reduce_word(w + inverse(rows[b[x]])) for x, w in enumerate(rows)]
    return [reduce_word([-x - 1] + w) for x, w in enumerate(rows)]


def layer_words(m):
    # One W step carries B_i B_(i-1)^-1 B_i^-1.
    ret = tuple(j for i in range(m) for j in (-(i + 1), -((i - 1) % m + 1), i + 1))
    return [(i + 1,) for i in range(m)] + [ret]


def verify(bs, *, solve=False):
    m, d = len(bs), len(bs[0])
    n = m * d
    one = perm(d)
    U, V = lifts(bs)
    w = W(U, V)
    ps = tuple(mul(b, bs[i - 1], inv(b)) for i, b in enumerate(bs))
    s = [one]
    for p in ps:
        s.append(mul(s[-1], p))
    pi = s[-1]
    cs = tuple(mul(s[i], b, inv(s[i])) for i, b in enumerate(bs))
    assert mul(*reversed(cs)) == pi
    assert transitive(U, w) == transitive(*ps)
    assert transitive(V, w) == transitive(*cs)
    assert cycles(U) == d and cycles(w) == cycles(pi)
    assert cycles(V) == sum(map(cycles, ps))
    for j in range(n):
        i, x = divmod(j, d)
        assert w[j] == ((i + 1) % m) * d + inv(ps[i])[x]
        y = divmod(w[j], d)[1]
        assert s[(i + 1) % m][y] == (s[i][x] if i < m - 1 else inv(pi)[s[i][x]])
    assert mul(*([w] * m))[:d] == inv(pi)
    assert sum(d - cycles(p) for p in (*ps, pi)) == 2 * d - 2
    assert transitive(*ps) and transitive(*bs)
    assert cycles(U) + cycles(V) + cycles(w) == n + 2
    # A relabelling of the entire second tuple supplies the inverse registration.
    sigma = perm(d, list(range(d)))
    c0 = tuple(mul(inv(sigma), c, sigma) for c in cs)
    assert mul(sigma, *reversed(c0)) == mul(pi, sigma)
    assert (
        tuple(mul(inv(s[i]), sigma, c, inv(sigma), s[i]) for i, c in enumerate(c0))
        == bs
    )
    rec = list(bs)
    for i in range(m - 1, -1, -1):
        rec[i - 1] = mul(inv(rec[i]), ps[i], rec[i])
    assert tuple(rec) == bs
    # Native returns, base stabilizer, and d nonabelian difference rows.
    native = based((U, V), WORDS)
    small = based(bs, layer_words(m))
    diff = differences(bs)
    result = invariants(d, diff)
    assert result == invariants(m * d, small) == invariants(2 * n, native)
    if result[0] == 0:
        assert transitive(*cs)
    # Compare against the W-cycle potential formula when available.
    if d <= 4 and transitive(*cs):
        names = {}
        for x in range(n):
            if x in names:
                continue
            k = len(set(names.values()))
            while x not in names:
                names[x] = k
                x = w[x]
        q = [[-names[x], names[V[x]], -names[U[V[x]]]] for x in range(n)]
        rows = [[a for a in q[x] + inverse(q[U[x]]) if a] for x in range(n)]
        assert s3count(d, diff) == s3count(cycles(w) - 1, rows)
    if m == 2:
        b, c = bs
        M = mul(b, inv(c))
        Q, P = ps
        assert mul(M, M) == mul(inv(Q), M, P)
        assert mul(P, inv(M)) == c and mul(M, c) == b
        for x in range(d):
            # After left cancellation we have Cx^-1 CBx Bx^-1.
            # Move to the inverse relator and rotate to the cubic order.
            j = c[x]
            assert diff[x] == reduce_word([-j - 1, P[j] + 1, -M[j] - 1])
    if solve:
        eliminate(diff, d)
        assert result == (0, [])
    return result


def from_square(a, b, solve=False):
    M = mul(b, a)
    y = mul(inv(W(a, b)), a)
    assert mul(M, M) == mul(y, M, a)
    c = mul(a, inv(M))
    B = mul(M, c)
    assert mul(c, B, inv(c)) == a and mul(B, c, inv(B)) == inv(y)
    return verify((B, c), solve=solve)


def main():
    for d in (1, 2, 5):
        for m in (2, 3, 5):
            verify((perm(d, list(range(d))),) + (perm(d),) * (m - 1), solve=True)
    x, y, z = (perm(3, pair) for pair in ((0, 1), (1, 2), (0, 2)))
    checks = [
        verify(bs) for bs in ((x, y, z), (x, x, y), (x, y, x), (x, y, perm(3), z))
    ]
    assert any(rank or torsion for rank, torsion in checks)
    assert from_square(u, v) == from_square(u, v1) == (0, [7])
    a, b, _ = build((1, 0))
    from_square(a, b, solve=True)
    print(
        "Cyclic lifts, exact defects, both tables, difference products and the two-block inverse checked."
    )


if __name__ == "__main__":
    main()
