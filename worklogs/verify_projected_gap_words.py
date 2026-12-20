"""Check the two gap projection against the raw six-return crossing words."""

from itertools import count, groupby, pairwise
from random import Random

from verify_ancestor_shuffle_products import build, rare
from verify_arbitrary_cut_shuffles import edge, oriented, sample
from verify_permutation_crossing_coordinates import coordinates, inverse, metric, mul


def direct(t, x, a, b, lo, hi):
    """Compute the words from the positions omitted from [lo,hi)."""
    d = mul(*(mul(x[i - 1], inverse(x[i])) for i in range(a + 1, b) if t[i] < lo))
    c = mul(*(mul(inverse(x[i - 1]), x[i]) for i in range(a + 1, b) if t[i] >= hi))
    assert d == mul(x[a], c, inverse(x[b - 1]))
    return d, c


def project(t, x, order, gaps, mid, low):
    """Use only the old words, including both boundary gaps of each run."""
    indices = [i for i, a in enumerate(order) if (t[a] < mid) == low]
    out = {}
    for i, j in pairwise(indices):
        a, b = order[i], order[j]
        w = mul(*(gaps[p, q][0 if low else 1] for p, q in pairwise(order[i : j + 1])))
        if low:
            out[a, b] = w, mul(inverse(x[a]), w, x[b - 1])
        else:
            out[a, b] = mul(x[a], w, inverse(x[b - 1])), w
    return [order[i] for i in indices], out


def single_use(t, x, y, order, gaps, mid, left, right):
    runs = [list(r) for _, r in groupby(order, lambda a: t[a] < mid)]
    low, high = runs[::2], runs[1::2]
    assert len(low) == len(high) and t[low[-1][-1]] == mid - 1 and t[high[0][0]] == mid
    for first, second in pairwise(runs):
        assert first[-1] + 1 == second[0] and gaps[first[-1], second[0]] == ([], [])
    p = [x[l[-1]] for l in low]
    central = p[0]
    for j in range(len(low) - 1):
        a, b = low[j][-1], low[j + 1][0]
        u, v = high[j][-1], high[j + 1][0]
        assert t[a] + 1 == t[b] and t[u] + 1 == t[v]
        r = x[u]  # The time step is descending but x is oriented upwards in value.
        d = mul(*(gaps[i, k][0] for i, k in pairwise(high[j])))
        c = mul(*(gaps[i, k][1] for i, k in pairwise(low[j + 1])))
        g = mul(inverse(p[j]), d, r)
        h = mul(r, c, inverse(p[j + 1]))
        assert left[a, b] == (d, g) and right[u, v] == (h, c)
        assert y[t[a]] == mul(inverse(d), p[j])
        assert y[t[u]] == mul(p[j + 1], inverse(c))
        central = mul(central, g, c)
    assert central == y[mid - 1]


def verify(t, rng, sparse=False):
    chart = sample(t, count(1), rng)
    m = len(t)
    x = [chart.x[edge(a, b)] for a, b in pairwise(t)]
    q = coordinates(t, oriented(t, chart.x), iter([[]] * (m - 1)))[0]
    root = list(range(m)), {(i, i + 1): ([], []) for i in range(m - 1)}

    def visit(lo, hi, order, gaps):
        assert order == [i for i in range(m) if lo <= t[i] < hi]
        for a, b in pairwise(order):
            assert gaps[a, b] == direct(t, x, a, b, lo, hi)
        if hi - lo == 1:
            return
        mid = (lo + hi) // 2 if sparse else rng.randrange(lo + 1, hi)
        # Emit the central pair using only the node's gaps and their ends.
        a, b = sorted((t.index(mid - 1), t.index(mid)))
        d, c = [], []
        for i, j in pairwise(order[order.index(a) : order.index(b) + 1]):
            old_d, old_c = gaps[i, j]
            d = mul(d, old_d)
            c = mul(c, old_c)
            if j < b and t[j] < mid:
                d = mul(d, x[j - 1], inverse(x[j]))
            if j < b and t[j] >= mid:
                c = mul(c, inverse(x[j - 1]), x[j])
        assert (d, c) == direct(t, x, a, b, mid - 1, mid + 1)
        if hi - lo == 2:
            return
        left = project(t, x, order, gaps, mid, True)
        right = project(t, x, order, gaps, mid, False)
        if sparse:
            single_use(t, x, chart.y, order, gaps, mid, left[1], right[1])
        visit(lo, mid, *left)
        visit(mid, hi, *right)

    visit(0, m, *root)

    ds, cs = [], []
    for k, w in enumerate(q):
        a, b = sorted((t.index(k), t.index(k + 1)))
        d, c = direct(t, x, a, b, k, k + 2)
        # Project to overlapping terminal pairs in both orders of restriction.
        for lower_first in (True, False):
            state = root
            for low in (lower_first, not lower_first):
                mid = k + 2 if low else k
                if 0 < mid < m:
                    state = project(t, x, *state, mid, low)
            assert state == ([a, b], {(a, b): (d, c)})
        if t[a] == k:
            assert chart.y[k] == w == mul(inverse(d), x[a]) == mul(x[b - 1], inverse(c))
        else:
            assert chart.y[k] == inverse(w) == mul(d, x[b - 1]) == mul(x[a], c)
        ds.append(len(d))
        cs.append(len(c))
    time = metric(x)
    value = metric(q)
    cost = sum(map(min, ds, cs))
    assert abs(sum(ds) - value) <= 2 * time and abs(sum(cs) - value) <= 2 * time
    assert time + cost <= 3 * (time + value) and time + value <= 5 * (time + cost)
    return m - 1


def main():
    rng = Random(774952)

    def choose(l, h):
        k = rng.randrange(min(len(l), len(h)) + 1)
        return set(rng.sample(sorted(l), k)), set(rng.sample(sorted(h), k))

    terminals = 0
    arbitrary = sparse = 0
    for m in range(2, 22):
        for _ in range(12):
            terminals += verify(rng.sample(range(m), m), rng)
            arbitrary += 1
    for d in range(1, 7):
        for t in [rare(d, rng)[0]] + [build(d, choose)[0] for _ in range(3)]:
            terminals += verify(t, rng, True)
            sparse += 1
    print(
        f"{arbitrary} arbitrary orders, {sparse} single-use orders and {terminals} terminal pairs passed."
    )


if __name__ == "__main__":
    main()
