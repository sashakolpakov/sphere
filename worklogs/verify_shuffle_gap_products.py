"""Propagate two gap words and compare all output labels to raw time crossings."""

from itertools import count, pairwise
from random import Random

from verify_ancestor_shuffle_products import build, edge, rare
from verify_permutation_crossing_coordinates import coordinates, inverse, metric, mul


def test(t, use_prefix):
    n = len(t)
    x, y = {}, {}
    labels = count(1)
    total = 0

    def fresh():
        return [next(labels)]

    def solve(seq, a, b, gaps):
        nonlocal total
        if b == a + 2:
            if t.index(a + 1) == t.index(a) + 1:
                x[a, a + 1] = y[a, a + 1] = fresh()
                total += 1
            return
        mid = (a + b) // 2
        parts = [[]]
        for i in seq:
            if parts[-1] and (parts[-1][0] < mid) != (i < mid):
                parts.append([])
            parts[-1].append(i)
        for r, s in pairwise(parts):
            assert gaps[r[-1], s[0]] == ([], [])
        low, high = parts[::2], parts[1::2]
        assert len(low) == len(high)
        k = len(low) - 1
        p0 = fresh()
        p = p0
        total += 1
        A = B = []
        for j in range(k + 1):
            x[low[j][-1], high[j][0]] = p
            if j == k:
                break
            d = mul(*(gaps[u, v][0] for u, v in pairwise(high[j])))
            c = mul(*(gaps[u, v][1] for u, v in pairwise(low[j + 1])))
            if use_prefix:
                an, bn = fresh(), fresh()
                g = mul(inverse(B), bn, inverse(c))
                h = mul(inverse(d), inverse(A), an)
            else:
                g, h = fresh(), fresh()
            gaps[low[j][-1], low[j + 1][0]] = d, g
            gaps[high[j][-1], high[j + 1][0]] = h, c
            r = mul(inverse(d), p, g)
            x[low[j + 1][0], high[j][-1]] = r
            q = mul(inverse(h), r, c)
            assert mul(inverse(p), d, r) == g and mul(r, c, inverse(q)) == h
            y[low[j][-1], low[j + 1][0]] = mul(inverse(d), p)
            y[high[j][-1], high[j + 1][0]] = mul(q, inverse(c))
            A = mul(A, d, h)
            B = mul(B, g, c)
            assert q == mul(inverse(A), p0, B)
            if use_prefix:
                assert A == an and B == bn and len(q) <= 3
            p = q
            total += metric([d, c, g, h, p])
        y[mid - 1, mid] = mul(p0, B)
        solve([i for r in low for i in r], a, mid, gaps)
        solve([i for r in high for i in r], mid, b, gaps)

    solve(t, 0, n, {e: ([], []) for e in pairwise(t)})
    assert next(labels) == n and len(x) == len(y) == n - 1
    z = [x[edge(a, b)] if a < b else inverse(x[edge(a, b)]) for a, b in pairwise(t)]
    q = coordinates(t, z, iter([[]] * (n - 1)))[0]
    for i, u in enumerate(q):
        assert y[i, i + 1] == (u if t.index(i) < t.index(i + 1) else inverse(u))
    assert total <= 8 * metric(z + q) and metric(z + q) <= 8 * total


def main():
    rng = Random(912)

    def choose(l, h):
        k = rng.randint(0, min(len(l), len(h)))
        return set(rng.sample(sorted(l), k)), set(rng.sample(sorted(h), k))

    n = 0
    for d in range(1, 8):
        for t, *_ in [rare(d, rng)] + [build(d, choose) for _ in range(9)]:
            for prefix in [False, True]:
                test(t, prefix)
                n += 1
    print(
        f"Both gap labels, both coordinate systems and direct crossings passed {n} checks."
    )


if __name__ == "__main__":
    main()
