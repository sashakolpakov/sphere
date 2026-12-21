"""Check the square, the signed permutation and the two cycle counts."""

from collections import Counter
from random import Random

from verify_two_hub_rotations import c, cyc, inv, invert, mul, o, orbs


def parity(p):
    return Counter(len(z) % 2 for z in orbs(p))


def defect(p, q):
    return len(p) + 2 * o(p, q) - c(p) - c(q) - c(mul(inv(p), q))


def test(d, z, stats):
    n = len(d)
    names = range(n)
    f = orbs(d)
    assert all(len(b) in (1, 3) for b in f)
    y = mul(d, d, inv(z), inv(d))
    a = mul(z, d)
    w = mul(inv(y), z)
    assert mul(y, d, z) == mul(d, d)
    assert mul(z, w, inv(z)) == mul(a, a)
    assert c(y) == c(mul(inv(z), d))

    l = [3 // len(b) for b in f]
    m = [
        [
            (i == j)
            + (a[i] == j)
            - sum(l[k] for k, v in enumerate(f) if i in v and j in v)
            for j in names
        ]
        for i in names
    ]
    for i in names:
        k = d[i]
        assert m[i] == [(z[k] == j) - (k == j) - (d[k] == j) for j in names]
    mi = invert(m)
    if mi is None:
        stats["nonunit"] += 1
        return
    stats["units"] += 1
    r = [
        [
            2 * (k == h) + l[h] * sum(mi[i][j] for i in v for j in u)
            for h, u in enumerate(f)
        ]
        for k, v in enumerate(f)
    ]
    pi = tuple(row.index(-1) for row in r)
    assert sorted(pi) == list(range(len(f)))
    for k, row in enumerate(r):
        assert sum(map(abs, row)) == 1
        assert l[k] == l[pi[k]]
    assert parity(pi) == parity(a)
    assert c(w) == parity(a)[1] + 2 * parity(a)[0] <= c(d)
    if c(w) < c(d):
        stats["strict"] += 1
    if o(y, z) == 1:
        assert o(z, d) == 1
        assert defect(z, d) - defect(y, z) == c(w) - c(d)
        if defect(y, z) == 0:
            assert defect(z, d) == 0 and pi == inv(pi)
            stats["plane"] += 1
            stats["plane paired"] += int(parity(a)[0] > 0)
            stats["plane mixed"] += int(len(set(map(len, f))) > 1)
            stats["plane fixed-free"] += int(len(f) * 3 == n)


def main():
    stats = Counter()
    # The inequality can be strict off Euler equality.
    test(cyc(9, (0, 1, 2), (3, 4, 5), (6, 7, 8)), (7, 3, 2, 0, 6, 8, 1, 4, 5), stats)
    assert stats["strict"] == 1
    rng = Random(325249)
    for n in (1, 3, 4, 5, 6, 7, 8, 9, 11, 15):
        for _ in range(48):
            r = rng.randrange(n // 3 + 1)
            p = rng.sample(range(n), n)
            d = cyc(n, *(p[i : i + 3] for i in range(0, 3 * r, 3)))
            z = tuple(rng.sample(range(n), n))
            test(d, z, stats)
    print(dict(stats))
    assert min(stats.values()) > 0 and stats["strict"] > 0


if __name__ == "__main__":
    main()
