"""Five-turn tests with arbitrary phases, masks and roots of a common cube."""

from random import Random

from verify_higher_roots import cycles, inv, inverse, mul, orbits, perm, reduce, size
from verify_quintic_turns import bare, labels, quintic
from verify_two_full import build


def nullity(words, n, p):
    basis = {}
    for w in words:
        row = {}
        for j in w:
            i = abs(j)
            row[i] = (row.get(i, 0) + (1 if j > 0 else -1)) % p
            if not row[i]:
                del row[i]
        while row:
            i = max(row)
            if i not in basis:
                basis[i] = row
                break
            a = row[i] * pow(basis[i][i], -1, p)
            for j, b in basis[i].items():
                row[j] = (row.get(j, 0) - a * b) % p
                if not row[j]:
                    del row[j]
    return n - len(basis)


def table(pi, sigma, active, phase):
    r = len(pi)
    n = 3 * r
    inds = range(r)
    V = tuple(3 * i for i in inds)
    U = tuple(i + 1 for i in V)
    W = tuple(i + 2 for i in V)
    t = perm(n, *zip(V, U, W, strict=True))
    h = inv(sigma)
    f = perm(n, *[(V[i], U[sigma[i]]) for i in inds if i in active])
    a = perm(n, *[(W[i], V[sigma[i]]) for i in inds if i not in active])
    j = perm(n, *[(W[i], U[sigma[i]]) for i in inds])
    m = mul(j, t, j)
    s = tuple(3 * pi[i] + (k + phase[i]) % 3 for i in inds for k in range(3))
    w = mul(j, s)
    assert mul(w, t) == mul(m, w)
    v, rel = quintic(bare(inv(a)), labels(t), bare(w), bare(f))
    assert v == mul(f, w, f)
    assert size(a) + size(f) + size(mul(a, f)) == 3 * n - 2 * r
    # Check the reduced equations by eliminating the colours modulo three.
    b = [(i + 1,) if h[i] in active else () for i in inds]
    d = [() if i in active else (-sigma[i] - 1,) for i in inds]
    rows = []
    for i in inds:
        rows.extend((b[i], inverse(reduce(d[i], b[i])), d[i]))
    red = [reduce((i + 1,), rows[s[W[h[i]]]], inverse(rows[s[V[i]]])) for i in inds]
    nu = nullity(rel, n, 3)
    assert nu == nullity(red, r, 3) and nu > 0
    comp = len(orbits(w, j))
    q = sum(sum(phase[i] for i in c) % 3 == 0 for c in cycles(pi))
    assert size(s) == size(pi) + 2 * q
    assert nu >= comp - q
    if size(w) == r + 1:
        assert 2 * (comp - q) >= 1 + size(pi)
        assert comp - 1 + 2 * q <= 7 * nu
    if all(p == 1 for p in phase):
        al = mul(pi, sigma)
        be = mul(pi, h, pi)
        assert size(w) == size(al) + size(be)
        if mul(pi, pi, pi) == tuple(inds):
            assert nu >= size(al) - sum(len(c) == 3 for c in cycles(pi))
    return w, rel, nu, len(orbits(w, a, f))


def cube(q, x):
    n = len(q)
    j = mul(q, q, q)
    assert j == mul(x, x, x)
    a = mul(x, inv(q), inv(q))
    b = mul(q, a, inv(q))
    I = tuple(range(n))

    def swap(p, r):
        return tuple(n + i for i in p) + tuple(r)

    def keep(p, r):
        return tuple(p) + tuple(n + i for i in r)

    p = swap(q, mul(q, b, a, q))
    ss = keep(a, b)
    assert mul(p, p) == inv(ss)
    # The outer two banks have twice the cardinality of the inner banks.
    sigma = tuple(range(2 * n, 4 * n)) + ss
    pi = tuple(2 * n + i for i in swap(I, q)) + inv(p)
    w, rows, _, components = table(
        pi, sigma, set(range(2 * n)), [1] * n + [2] * n + [0] * (2 * n)
    )
    assert size(w) == 4 * n and components == size(p)
    blocks = list(cycles(j))

    def quotient(z):
        return tuple(
            next(k for k, c in enumerate(blocks) if z[t[0]] in c) for t in blocks
        )

    xx, qq = quotient(x), quotient(q)
    e = len(blocks) - size(xx) - size(qq) + len(orbits(xx, qq))
    group = [
        (i + 1, -b[i] - 1, -q[b[i]] - 1, -inv(q)[inv(a)[i]] - 1, -inv(a)[i] - 1)
        for i in I
    ]
    for k in (2, 3):
        assert nullity(group, n, k) == nullity(rows, 12 * n, k)
    assert nullity(group, n, 2) >= e
    return e


def main():
    rng = Random(1481)
    seen = set()
    for r in range(1, 17):
        for _ in range(65):
            p, s = (tuple(rng.sample(range(r), r)) for _ in range(2))
            mask = {i for i in range(r) if rng.randrange(2)}
            phase = [rng.randrange(3) for i in range(r)]
            w, *_ = table(p, s, mask, phase)
            if size(w) == r + 1:
                seen.update(phase)
    assert seen == {0, 1, 2}
    for m in range(1, 8):
        pairs = tuple((i, i + m) for i in range(m))
        a, p = build(m, pairs)
        sigma = mul(inv(p), a)
        r = len(a)
        for t in (0, 1):
            mask = {i for i in range(r) if t or rng.randrange(2)}
            w, _, loss, components = table(p, sigma, mask, [1] * r)
            assert loss >= 4 * m and size(w) == r + 1
            if t:
                assert components == 1
    emax = 0
    for l in range(1, 5):
        for k in (3, 6, 9):
            n = l * k
            q = perm(n, *(tuple(range(i, i + 3 * l)) for i in range(0, n, 3 * l)))
            order = rng.sample(range(k), k)
            shuffle = tuple(
                order[i % 3 + 3 * (i // (3 * l))] // 3 * (3 * l)
                + order[i % 3 + 3 * (i // (3 * l))] % 3
                + 3 * ((i // 3) % l)
                for i in range(n)
            )
            x = mul(shuffle, q, inv(shuffle))
            emax = max(emax, cube(q, x))
    assert emax > 0
    print(
        "Five-turn equations, phase dependencies, factorial inputs and common cubes agree."
    )


if __name__ == "__main__":
    main()
