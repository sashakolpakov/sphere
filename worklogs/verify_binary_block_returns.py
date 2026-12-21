"""Check lifting, descent and the rank identities in the full-cycle test."""

from random import Random

from verify_one_conjugator_words import count
from verify_register_first_return import hom
from verify_residue_complements import cycles, inv, length, mul
from verify_signed_dual_pair import rank


def matrix(n, rows):
    return [[row.count(j) - row.count(-j) for j in range(1, n + 1)] for row in rows]


def test(b, d, x, seen):
    n = b * d
    D = tuple((i + 1) % n for i in range(n))
    H = mul(x, D, x, inv(D), inv(D))
    if len(cycles(x)) + len(cycles(H)) != n + 1:
        return
    raw = [[j + 1, D[j] + 1, -x[j] - 1] for j in D] + [[j + 1, -H[j] - 1] for j in D]
    bar = tuple(x[i] % b for i in range(b))
    hb = tuple(H[i] % b for i in range(b))
    assert all(x[i] % b == bar[i % b] and H[i] % b == hb[i % b] for i in D)
    if rank(matrix(n, raw), 2) == n:
        assert len(cycles(bar)) + len(cycles(hb)) == b + 1
        assert length(x) - d * length(bar) + length(H) - d * length(hb) == d - 1
        if bar != tuple(range(b)):
            seen.add("quotient")
    if bar != tuple(range(b)):
        return
    layers = [tuple(b * j for j in range(d))]
    hi = inv(H)
    for _ in range(b):
        layers.append(tuple(hi[i] for i in layers[-1]))
    delta = tuple(i // b for i in layers[-1])
    ds = [tuple(layers[i + 1].index(D[j]) for j in layers[i]) for i in range(b)]
    xs = [tuple(L.index(x[j]) for j in L) for L in layers[:b]]
    ts = [mul(inv(p), q) for p, q in zip(xs, ds, strict=True)]
    ts.append(mul(inv(delta), ts[0], delta))
    assert length(delta) + sum(map(length, xs)) == d - 1
    assert length(mul(delta, *reversed(ds))) == d - 1
    for i in range(b):
        assert ts[i + 1] == mul(ds[i], xs[i], inv(ds[i]))
    fixed = [[i + 1, -delta[i] - 1] for i in delta]
    g = [
        [j + 1, q[j] + 1, -p[j] - 1] for p, q in zip(xs, ds, strict=True) for j in delta
    ]
    v = fixed + [[j + 1 for j in c] for t in ts[:b] for c in cycles(t)]
    w = sum(length(p) + length(ts[i]) - d + count(p, ts[i]) for i, p in enumerate(xs))
    r = count(delta, *ts[:b])
    joins = sum(count(ts[i], ts[i + 1]) - count(ts[i], xs[i]) for i in range(b))
    if n <= 8:
        assert hom(n, raw, {}) == hom(d, fixed + g, {})
    for prime in (2, 3, 5):
        null = d - rank(matrix(d, v), prime)
        assert null >= w + joins - r + 1 >= w
        dim = d - rank(matrix(d, v + g), prime)
        assert dim == n - rank(matrix(n, raw), prime)
        if dim == 0:
            assert w == null and joins == r - 1
            if length(delta) > 0:
                seen.add("seam")
            if joins:
                seen.add("tree")
            if w:
                seen.add("local")
        else:
            seen.add("kernel")


def main():
    rng = Random(7321)
    seen = set()
    for b, d in ((1, 5), (2, 3), (3, 4), (4, 2), (5, 3)):
        for _ in range(140):
            x = list(range(b * d))
            for j in range(rng.randrange(d)):
                i = rng.randrange(b)
                a, c = rng.sample(range(d), 2)
                a, c = b * a + i, b * c + i
                x[a], x[c] = x[c], x[a]
            test(b, d, tuple(x), seen)
    test(4, 2, (0, 2, 3, 1, 4, 6, 7, 5), seen)
    assert seen == {"tree", "seam", "kernel", "quotient", "local"}
    print("Verified block transport, return lengths and local rank equalities.")


if __name__ == "__main__":
    main()
