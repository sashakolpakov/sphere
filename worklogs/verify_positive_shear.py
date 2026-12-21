"""Deterministic checks for the unequal positive runs in two-unequal-positive-runs-in-the-nielsen-mother.md."""

from collections import Counter
from random import Random


def cycles(p):
    unseen = set(p)
    out = []
    while unseen:
        z = min(unseen)
        c = []
        while z in unseen:
            unseen.remove(z)
            c.append(z)
            z = p[z]
        assert z == c[0]
        out.append(c)
    return out


def count(p):
    return len(cycles(p))


def inv(p):
    return {y: x for x, y in p.items()}


def mul(p, q):
    return {i: p[q[i]] for i in q}


def components(p, q):
    assert set(p) == set(q)
    out = {}
    h = 0
    for i in p:
        if i in out:
            continue
        todo = [i]
        while todo:
            j = todo.pop()
            if j not in out:
                out[j] = h
                todo += [p[j], q[j]]
        h += 1
    return h, out


def first(p, keep):
    out = {}
    for i in keep:
        j = p[i]
        while j not in keep:
            j = p[j]
        out[i] = j
    return out


def full_binary(t, v):
    index = {i: a for a, c in enumerate(cycles(v)) for i in c}
    rows = {}
    for c in cycles(t):
        b = 0
        for i in c:
            b ^= 1 << index[i]
        while b:
            r = b.bit_length()
            if r not in rows:
                rows[r] = b
                break
            b ^= rows[r]
        if b == 0:
            return False
    return True


def test(Y, pi, F, star, a, b):
    ii = sorted(pi)
    n = len(ii)
    S = mul(Y, inv(pi))
    D = mul(Y, mul(F, inv(pi)))
    assert F[star] == pi[star] == star
    assert count(S) == 1
    for p in (F, D):
        assert count(p) + count(mul(S, inv(p))) == n + 1
    base = [(z, i) for i in ii for z in range(2) if not (z and i == star)]
    u = {(z, i): (1 - z, i) if i != star else (z, i) for z, i in base}
    p = {(z, i): (z, (Y, pi)[z][i]) for z, i in base}
    A = {(z, i): (0, D[i]) if z or i == star else (1, inv(F)[i]) for z, i in base}
    d = {(z, i): (a, b)[z][i] for z, i in base}
    g = {p[j]: p[u[j]] for j in base}
    assert count(mul(inv(u), g)) == 1
    k0, k1 = mul(g, inv(A)), mul(inv(u), A)
    assert count(k0) + count(k1) == len(base) + 1
    t, v = {}, {}
    for j in base:
        assert d[j] == d[p[j]]
        for r in range(d[j]):
            t[j, r] = (j, r + 1) if r + 1 < d[j] else (u[j], 0)
            v[j, r] = (p[j], r + 1) if r + 1 < d[j] else (A[p[j]], 0)
    comm = mul(inv(t), mul(v, mul(t, inv(v))))
    assert count(t) == count(v) == n
    h, which = components(t, v)
    one = {j for j in base if d[j] == 1}
    for j in base:
        assert comm[j, 0] == (
            (k1[k0[j]], d[k1[k0[j]]] - 1) if k0[j] in one else (k0[j], 0)
        )
        if d[j] > 1:
            assert comm[j, d[j] - 1] == (k1[j], d[k1[j]] - 1)
        for r in range(1, d[j] - 1):
            assert comm[j, r] == (j, r)
    r0, r1 = first(k0, one), first(k1, one)
    psi = mul(r1, r0)
    p0 = {j: j if j in one else p[j] for j in base}
    ap = mul(A, p)
    r00 = first(mul(p0, mul(u, inv(ap))), one)
    r10 = first(mul(inv(u), mul(ap, inv(p0))), one)
    assert psi == mul(r10, r00)
    delta = mul(r0, inv(r00))
    assert all(p[j] == delta.get(p0[j], p0[j]) for j in base)
    blocks, key = components(r0, r1)
    beta = len(one) - count(r0) - count(r1) + blocks
    assert beta >= h - 1
    ident = {}
    for j in base:
        ident[j] = which[j, 0]
    other = mul(ident, inv(p))
    assert mul(other, k0) == ident
    assert mul(ident, k1) == other
    assert all(ident[j] == other[j] for j in base if j not in one)
    layout = {j: h + key[j] for j in one}
    edges = []
    for c in cycles(psi):
        assert len({ident[j] for j in c}) == 1
        edges.append((ident[c[0]], layout[c[0]]))
    reach = {0}
    while True:
        adj = reach | {x for pair in edges if reach.intersection(pair) for x in pair}
        if len(adj) == len(reach):
            break
        reach = adj
    assert len(reach) == blocks + h
    assert count(comm) == len(t) - 2 * n + 2 + beta + count(psi) - blocks
    assert count(comm) >= len(t) - 2 * n + 2 * h
    binary = full_binary(t, v)
    if binary:
        assert beta == h - 1
        assert count(psi) == blocks + beta
        assert len(edges) == blocks + h - 1
    starts = {((0, Y[i]), 0): i for i in ii}
    idx = {}
    for c in cycles(v):
        nm = [starts[x] for x in c if x in starts]
        assert len(nm) == 1
        idx.update({j: nm[0] for j in c})
    for i in ii:
        z = i
        expected = []
        for _ in range(a[i]):
            z = inv(Y)[z]
            expected.append(z)
        assert z == Y[i]
        if i != star:
            z = i
            for _ in range(b[i]):
                expected.append(F[z])
                z = inv(pi)[z]
        z = ((0, i), 0)
        seq = []
        for _ in expected:
            seq.append(idx[z])
            z = t[z]
        assert z == ((0, i), 0)
        assert expected == seq
    return h, binary, len(t), beta


def disjoint_pairs(k):
    n = 2 * k
    S = {i: (i + 1) % n for i in range(n)}
    Y = {i: i ^ 1 for i in S}
    pi = mul(Y, S)
    F = {i: i for i in S}
    a = {i: 1 for i in S}
    b = {i: (1 if i % 2 else 2) for i in S}
    h, passing, _, beta = test(Y, pi, F, 0, a, b)
    assert passing and h == k and beta == k - 1


def example(n, rng):
    S = {i: (i + 1) % n for i in range(n)}
    pi = {i: i for i in S}
    F = {i: i for i in S}
    block = list(range((n - 1) // 2))
    order = block[:]
    rng.shuffle(order)
    for i, j in zip(block, order):
        for w in range(2):
            pi[2 * i + w] = 2 * j + w
            F[2 * i + w] = 2 * i + 1 - w
    Y = mul(S, pi)
    a, b = {}, {}
    for p, d, e in ((Y, a, -1), (pi, b, 1)):
        for c in cycles(p):
            w = e + len(c) * rng.randint(0, 2)
            while w < 1:
                w += len(c)
            for i in c:
                d[i] = w
    return test(Y, pi, F, n - 1, a, b)


if __name__ == "__main__":
    for k in (1, 2, 4, 8, 11):
        disjoint_pairs(k)
    S = {i: (i + 1) % 5 for i in range(5)}
    pi = dict(enumerate((0, 3, 4, 2, 1)))
    Y = mul(S, pi)
    F = {i: i for i in S}
    a = {i: 2 * len(c) - 1 if len(c) > 1 else 4 for c in cycles(Y) for i in c}
    assert test(Y, pi, F, 0, a, {i: 1 for i in S}) == (2, False, 36, 3)
    rng = Random(37)
    print(
        Counter(
            (h, passing, beta)
            for h, passing, _, beta in [
                example(j, rng) for j in (3, 7, 11, 17) for _ in range(12)
            ]
        )
    )
