"""Verify the one-exchange square presentation in coset permutations."""

from itertools import combinations, permutations, product

from verify_residue_complements import cycles, inv, mul, prefix
from verify_signed_dual_pair import connected, count, cycle_names, plane
from verify_simultaneous_forest import orbits, rank, rows
from verify_three_forests import bits, det
from verify_three_strip_appendix import reduced
from verify_universal_signed_matching import common, encode


def transposition(n, i, j):
    out = list(range(n))
    out[i], out[j] = j, i
    return tuple(out)


def plus(a, b):
    return a + tuple(i + len(a) for i in b)


def coords(R, L, X, Y):
    return mul(X, inv(R)), mul(Y, inv(L)), mul(L, inv(R))


def doubled(R, L, X, Y, j):
    a, b, p = coords(R, L, X, Y)
    r = len(R)
    n = tuple((i + r) % (2 * r) for i in range(2 * r))
    h = transposition(2 * r, j, j + r)
    f, d = mul(plus(Y, X), h), mul(plus(R, L), h)
    assert mul(n, f, n, inv(d)) == plus(a, b)
    assert mul(f, inv(d)) == plus(mul(b, p), mul(a, inv(p)))
    assert mul(d, n, inv(d))[:r] == tuple(i + r for i in p)
    assert plane(f, d) and plane(mul(n, f, n), d)
    return f, d, n


def gradients(R, X, j):
    a = mul(X, inv(R))
    v = cycle_names(a)
    t = [(-1 - v[i], 1 + v[k]) for i, k in enumerate(R)]
    assert all(v[i] == v[k] for i, k in zip(R, X, strict=True))
    for P in R, X:
        for z in cycles(P):
            assert not reduced(*(t[i] for i in z))
    col = {x: i for i, x in enumerate(sorted(set(v) - {v[j]}))}
    return [
        [int(v[k] == s) - int(v[i] == s) for s in col]
        for i, k in enumerate(R)
        if i != j
    ]


def words(ps, j):
    return [w for p in ps for w in rows(p) if not w & (1 << j)]


def check(ps, j):
    R, L, X, Y = ps
    a, b, p = coords(*ps)
    r = len(R)
    assert count(a) + count(b) == count(mul(a, inv(p))) + count(mul(b, p)) == r + 1
    assert all(connected(u, v) for u, v in combinations(ps, 2))
    assert all(plane(u, v) for u, v in product(ps[:2], ps[2:]))
    assert len(set(orbits(a, b, p))) == 1
    doubled(*ps, j)
    x, y = gradients(R, X, j), gradients(L, Y, j)
    v = [u + w for u, w in zip(x, y, strict=True)]
    w = words(ps, j)
    assert len(w) == r - 1
    matrix = [[i for k, i in enumerate(row) if k != j] for row in bits(w, r)]
    assert abs(det(matrix)) == abs(det(v))
    return abs(det(v))


def insert(p, i):
    return p[:i] + (len(p),) + p[i + 1 :] + (p[i],)


def forward(A, B, C, i):
    j = len(A)
    R, L, X, Y = insert(B, i), C + (j,), insert(common(B, C), i), insert(A, i)
    # Change from old names, hats, e,h to old names, e, hats, h.
    w = tuple(range(j)) + (2 * j,) + tuple(range(j, 2 * j)) + (2 * j + 1,)
    assert doubled(R, L, X, Y, j) == tuple(
        mul(inv(w), t, w) for t in encode(A, B, C, i)
    )
    old = mul(Y, inv(R))
    previous = None
    while True:
        a, b, p = coords(R, L, X, Y)
        o = orbits(a, b, p)
        q = len(set(o))
        if previous is not None:
            assert previous == q + 1
        previous = q
        assert count(a) + count(b) == len(R) + q
        assert prefix(old, mul(Y, inv(R)))
        doubled(R, L, X, Y, j)
        if q == 1:
            break
        u = next(t for t, v in enumerate(Y) if o[t] != o[v])
        v = Y[u]
        assert cycle_names(b)[u] != cycle_names(b)[v]
        Y = mul(transposition(len(R), u, v), Y)
        assert cycle_names(mul(Y, inv(L)))[u] == cycle_names(mul(Y, inv(L)))[v]
    assert check((R, L, X, Y), j) == 1


def main():
    for r in range(1, 14):
        m = 2 * r
        A = tuple((i + 1) % m for i in range(m))
        C = tuple(i ^ 1 for i in range(m))
        B = tuple((i + (-1 if i % 2 == 0 else 1)) % m for i in range(m))
        for P, Q in ((A, A), (A, B), (B, A)):
            for i in {0, r, m - 1}:
                forward(P, Q, C, i)
    # Test extra cases outside the full-cycle and matching restrictions.
    for r in (2, 3, 4):
        for ps in product(permutations(range(r)), repeat=4):
            if sum(map(count, ps)) != r + 3:
                continue
            a, b, p = coords(*ps)
            if (
                count(a) + count(b) != r + 1
                or count(mul(a, inv(p))) + count(mul(b, p)) != r + 1
            ):
                continue
            if rank(words(ps, 0)) == r - 1:
                check(ps, 0)
    print(
        "Verified orbit merges, both colour orders, cycle words and absolute determinants."
    )


if __name__ == "__main__":
    main()
