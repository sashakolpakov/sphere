"""Check the integral form, and paths after sparse and low rank changes."""

from fractions import Fraction
from random import Random

from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_signed_dual_pair import cycle_names, rank


def tr(m):
    return list(map(list, zip(*m, strict=True)))


def mat(p):
    return [[int(i == j) for j in p] for i in range(len(p))]


def incidence(y):
    return [
        [int(i == a) - int(i == b) for a, b in (t for t in cycles(y) if len(t) == 2)]
        for i in range(len(y))
    ]


def add(a, b, scale=1):
    return [
        [x + scale * y for x, y in zip(u, v, strict=True)]
        for u, v in zip(a, b, strict=True)
    ]


def times(a, b, *rest):
    m = [
        [sum(x * y for x, y in zip(row, col, strict=True)) for col in tr(b)]
        for row in a
    ]
    return times(m, *rest) if rest else m


def inverse(a):
    n = len(a)
    m = [list(map(Fraction, row + e)) for row, e in zip(a, mat(range(n)), strict=True)]
    det = 1
    for i in range(n):
        j = next((j for j in range(i, n) if m[j][i]), None)
        if j is None:
            return None
        if i != j:
            m[i], m[j] = m[j], m[i]
            det = -det
        x = m[i][i]
        det *= x
        m[i] = [y / x for y in m[i]]
        for j in range(n):
            if j != i:
                m[j] = add([m[j]], [m[i]], -m[j][i])[0]
    if abs(det) != 1:
        return None
    return [list(map(int, row[n:])) for row in m]


def correction(z, b, y, w, m, n, rng, ref=None):
    # Add a nontrivial sparse integral matrix of rank at most two.
    size, k = len(w), len(w[0])
    err = times(
        [[rng.randrange(2) for _ in range(2)] for _ in w],
        [[rng.choice([0, 0, -1, 1]) for _ in range(k)] for _ in range(2)],
    )
    e = incidence(y)
    if ref is None:
        w0 = n0 = [[0] * k for _ in w]
    else:
        n0 = times(tr(mat(z)), mat(ref), e)
        w0 = times(n0, inverse(add(mat(range(k)), times(tr(e), n0))))
    U = add(mat(range(size)), times(n0, tr(e)))
    s = times(U, add(add(w, w0, -1), err, -1))
    H = add(add(n, n0, -1), times(s, tr(m)), -1)
    assert H == times(U, err, tr(m))
    V = [[int(i in c) for c in cycles(z)] for i in range(size)]
    assert add(V, times(U, mat(b), V), -1) == add(
        times(s, tr(e), V), times(H, tr(n), V)
    )
    labels = cycle_names(z)
    edges = [c for c in cycles(y) if len(c) > 1]
    lifts = [(inv(z)[b[i]], inv(z)[b[j]]) for i, j in edges]
    for prime in (2, 101):

        def supp(row, prime=prime):
            return [j for j, x in enumerate(row) if x % prime]

        a = rng.randint(1, k + 1)
        light = [i for i in range(size) if len(supp(s[i])) <= a]
        pinned = set()
        rows = []
        for i in light:
            if rank(rows + [H[i]], prime) > len(rows):
                rows.append(H[i])
                pinned.update(supp(H[i]))
        assert len(rows) <= 2 and len(pinned) <= len(rows) * (2 + 3 * a)
        block = list(range(size + 1))
        for i in light:
            r = supp(s[i])
            u = supp(H[i])
            assert set(u) <= pinned and len(u) <= 2 + 3 * len(r)
            pairs = [edges[j] for j in r] + [lifts[j] for j in u]
            comp = list(labels)
            for m1, m2 in pairs:
                comp = [comp[m1] if x == comp[m2] else x for x in comp]
            terminals = [(size, comp[i], 1)] + [
                (j, comp[b[j]], -v) for j, v in enumerate(U[i]) if v
            ]
            for v in {j for _, j, _ in terminals}:
                assert sum(wt for _, j, wt in terminals if v == j) % prime == 0
                meet = {block[t] for t, j, _ in terminals if j == v}
                block = [min(meet) if x in meet else x for x in block]
        free = set(block) - {block[size]}
        assert len(free) <= size - len(light)
        assert all(
            sum(row[j] for j in range(size) if block[j] == c) % prime == 0
            for c in free
            for row in (U[i] for i in light)
        )


def check(z, b, rng, ref=None):
    y = mul(b, z, b, inv(z), b)
    e = incidence(y)
    if not e[0]:
        return False
    n = times(tr(mat(z)), mat(b), e)
    m = add(mat(range(len(e[0]))), times(tr(n), e))
    mi = inverse(m)
    if mi is None:
        return False
    w = times(n, tr(mi))
    q = mat(mul(b, z))
    r = times(e, tr(e))
    assert times(add(q, r), w) == e
    K = add(
        [[3 * j for j in row] for row in mat(range(len(z)))],
        add(add(mat(z), tr(mat(z))), mat(y)),
        -2,
    )
    assert times(tr(w), K, w) == times(tr(e), e)
    V = [[int(i in c) for c in cycles(z)] for i in range(len(z))]
    assert times(w, tr(e), V) == add(V, times(mat(b), V), -1)
    correction(z, b, y, w, m, n, rng, ref)
    return True


def main():
    rng = Random(1982)
    # Two different matchings with a common coefficient pair.
    z = from_cycles([tuple(range(i, i + 3)) for i in range(0, 12, 3)])
    data = [
        (3, 6, 5, 0, 7, 2, 1, 4, 9, 8, 11, 10),
        (1, 0, 3, 2, 11, 6, 5, 9, 10, 7, 8, 4),
    ]
    assert len({mul(b, z, b, inv(z), b) for b in data}) == 1
    for b in data:
        for _ in range(12):
            assert check(z, b, rng, data[1 - data.index(b)])
    for n in (4, 7, 10, 13, 20, 25):

        def perm(choices, n=n):
            unused = rng.sample(range(n), n)
            rows = []
            while unused:
                k = rng.choice(choices)
                rows.append(tuple(unused[:k]))
                unused = unused[k:]
            return from_cycles(rows)

        assert sum(check(perm([2, 3]), perm([1, 1, 2]), rng) for _ in range(50)) > 0
    print(
        "Verified the fixed form, the integral flows and the paths after pinning basis supports."
    )


if __name__ == "__main__":
    main()
