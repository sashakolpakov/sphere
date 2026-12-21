"""Test involution components and first returns in mixed signed actions."""

from random import Random

from verify_flag_three_strips import count, cycles, inv, mul, parts
from verify_three_strip_appendix import pairings


def test(p):
    m = len(p)
    sites = range(m)
    f = tuple(i if i == m - 1 else i ^ 1 for i in sites)
    L = tuple(0 if i == 0 else 1 + ((i - 1) ^ 1) for i in sites)
    bad = {i for c in cycles(p) if len(c) > 3 for i in c}
    p0 = tuple(i if i in bad else p[i] for i in sites)
    q = mul(p0, p0, p0)
    d0 = mul(q, L)
    s = mul(q, f)
    W = mul(f, d0)
    b = count(s)
    twice = m + 2 - b - count(W) - count(L)
    assert twice >= 0 and twice % 2 == 0
    assert mul(q, q) == tuple(sites)
    assert mul(q, L) == mul(L, q)
    e = twice // 2
    U = [i for i in sites if q[i] == i]

    def induce(P):
        out = []
        for i in U:
            j = P[i]
            while j not in U:
                j = P[j]
            out.append(U.index(j))
        return tuple(out)

    F = induce(s)
    l = induce(L)
    t = induce(p0)
    assert mul(F, F) == mul(l, l) == tuple(range(len(U)))
    assert 2 * count(F) == 2 * count(l) == len(U) + 1
    assert mul(t, l) == mul(l, t)
    assert induce(mul(inv(p0), f)) == mul(inv(t), F)
    gap = b - count(mul(inv(p0), f))
    assert gap == count(F) - count(mul(inv(t), F)) >= 0
    excess = 0
    for orbit in parts(F, t):
        k = sum(c[0] in orbit for c in cycles(t))
        val = sum(c[0] in orbit for c in cycles(F)) - sum(
            c[0] in orbit for c in cycles(mul(inv(t), F))
        )
        assert val >= max(k - 2, 0)
        excess += val
    assert excess == gap
    a = sum(q[i] not in (i, L[i]) for i in sites) // 4

    def circuits(v):
        return sum(all(v[i] != i != f[i] for i in c) for c in parts(f, v))

    assert e == a - circuits(q) - circuits(d0)
    assert len(parts(F, l)) <= 1 + e
    j = sum(len(c) % 2 for c in cycles(W))
    D = mul(inv(p), inv(p), inv(p), L)
    defect = m + 2 - 2 * count(mul(inv(p), f)) - count(mul(f, inv(D), f, D))
    new = m + 2 - 2 * count(mul(inv(p0), f)) - count(mul(W, W))
    assert new == 4 * e + 2 * gap + j - 1
    assert abs(new - defect) <= 4 * len(bad)
    if not defect and not bad:
        assert len(parts(F, l)) == 1 and gap == e == 0
    return e, gap, len(parts(F, l)), defect, len(bad)


if __name__ == "__main__":
    seen = set()
    for n in range(1, 10, 2):
        for p in pairings(n):
            seen.add(test(p))
    rng = Random(3517)
    for d in (7, 12, 17, 25):
        for _ in range(35):
            order = list(range(d))
            rng.shuffle(order)
            v = [0] * d
            while order:
                k = min(len(order), rng.choice([1, 2, 2, 3, 3, 3, 4, 5]))
                c = order[-k:]
                del order[-k:]
                for i, j in zip(c, c[1:] + c[:1], strict=True):
                    v[i] = j
            p = [0]
            for j in v:
                a, b = 2 * j + 1, 2 * j + 2
                p.extend((a, b) if rng.randrange(4) else (b, a))
            seen.add(test(tuple(p)))
    assert any(k > 1 for e, h, k, _, _ in seen)
    assert any(e * h > 0 for e, h, *_ in seen)
    print(
        "Verified signed mixtures, both cycle deficits and the bound on remaining path components."
    )
