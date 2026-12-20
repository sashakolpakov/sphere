"""Check the two Cartesian trees directly on signed difference bases."""

from collections import Counter
from itertools import combinations, pairwise
from random import Random

from verify_permutation_crossing_coordinates import coordinates, inverse, metric, mul


class Forest:
    def __init__(self, n):
        self.p = list(range(n))

    def root(self, i):
        while self.p[i] != i:
            i = self.p[i]
        return i

    def join(self, i, j):
        i, j = self.root(i), self.root(j)
        if i == j:
            return False
        self.p[j] = i
        return True


def cartesian(t):
    """Interior primal gaps are 1..m-1. The outside dual vertex is m."""
    m = len(t)
    dual = {}
    for high in (False, True):
        tree = Forest(m + 1)

        def visit(a, b, parent, high=high, tree=tree):
            if a == b:
                return
            j = (min if high else max)(range(a, b), key=t.__getitem__)
            assert tree.join(a, b)
            dual[high, a, b] = (parent, j)
            visit(a, j, j)
            visit(j + 1, b, j)

        visit(0, m, m)
    return dual


def differences(words):
    """Contract the links on signed ends before reducing any list."""
    size = 2 * (max(abs(g) for word in words for g in word) + 1)
    links = Forest(size)

    def ends(g):
        tail = 2 * abs(g)
        return (tail, tail + 1) if g > 0 else (tail + 1, tail)

    for word in words:
        for a, b in pairwise(word):
            assert links.join(ends(a)[1], ends(b)[0])

    def image(g):
        a, b = ends(g)
        return [-links.root(a), links.root(b)]

    measuring = Forest(size)
    forest = Forest(size)
    for g in {abs(g) for word in words for g in word}:
        a, b = image(g)
        assert measuring.join(-a, b)
    out = []
    for word in words:
        a, b = mul(*(image(g) for g in word))
        assert a < 0 < b and forest.join(-a, b)
        out.append([a, b])
    return out


def labels(m, dual, weight, rng):
    """Make a difference forest favouring many actual seam cancellations."""
    selected = Forest(m + 1)
    sides = [Forest(m + 1), Forest(m + 1)]
    for high, i, j in sorted(
        dual, key=lambda e: weight[e] + rng.random(), reverse=True
    ):
        if 0 < i < j < m and selected.join(i, j):
            assert sides[high].join(i, j)
    names = {}

    def name(high, i):
        return names.setdefault((high, sides[high].root(i)), len(names) + 1)

    forest = Forest(2 * m + 1)
    x = []
    for i in range(1, m):
        a, b = name(True, i), name(False, i)
        assert forest.join(a, b)
        x.append([-a, b])
    # Pin one vertex. Include mixed sign formats at individual vertices.
    h = rng.choice(list(names.values()))
    flip = {v: rng.choice((-1, 1)) for v in names.values()}
    raw = [[g * flip[abs(g)] for g in u if abs(g) != h] for u in x]
    if rng.randrange(2):
        raw = [[a * rng.choice((-1, 1)) for a in word] for word in raw]
    return raw, differences(raw)


def verify_drawing(t, links):
    n = len(t)
    s = [t.index(k) for k in range(n)]
    for (high, _, _), ((p, j), w) in links.items():
        assert high == (t[p] < t[j])
        proper = 0
        for k, (a, b) in enumerate(pairwise(s)):
            if min(t[p], t[j]) <= k < max(t[p], t[j]) and min(a, b) < j < max(a, b):
                proper += 1
        assert proper == w
    for ((high, _, _), ((p, j), _)), ((other, _, _), ((q, r), _)) in combinations(
        links.items(), 2
    ):
        a, b = sorted((p, j))
        c, d = sorted((q, r))
        if high == other:
            assert not (a < c < b < d or c < a < d < b)
        if p == q:
            assert (j - p) * (r - p) < 0
        if j == r:
            assert (t[p] - t[j]) * (t[q] - t[r]) < 0
        assert not (a < r < b and min(t[q], t[r]) < t[p] < max(t[q], t[r]))
        assert not (c < j < d and min(t[p], t[j]) < t[q] < max(t[p], t[j]))


def verify(t, rng):
    n = len(t)
    dual = cartesian(t)
    weight = Counter()
    lists = []
    for k in range(n - 1):
        a, b = sorted((t.index(k), t.index(k + 1)))
        steps = [i for i in range(b, a, -1) if (t[i - 1] > k) != (t[i] > k)]
        assert steps
        for j, i in pairwise(steps):
            chord = (t[i] > k, i, j)
            assert chord in dual
            weight[chord] += 1
        lists.append(steps)
    raw, x = labels(n, dual, weight, rng)

    def forward(words):
        return [
            u if a < b else inverse(u)
            for (a, b), u in zip(pairwise(t), words, strict=True)
        ]

    z = forward(x)
    ref = coordinates(t, forward(raw), iter([[]] * (n - 1)))[0]
    good = set()
    failed = 0
    for steps, q in zip(lists, ref, strict=True):
        f = 0
        for j, i in pairwise(steps):
            high = t[i] > t[j]
            ok = z[j - 1][1] == -z[i - 1][0]
            assert ok == (x[i - 1][0 if high else 1] == x[j - 1][0 if high else 1])
            if ok:
                good.add((high, i, j))
            else:
                f += 1
        assert len(mul(*(z[i - 1] for i in steps))) == 2 + 2 * f <= 2 * len(q)
        failed += f
    assert failed + n - 1 <= metric(ref)
    assert failed == sum(w for e, w in weight.items() if e not in good)
    primal = Forest(n + 1)
    for _, a, b in good:
        assert primal.join(a, b)
    rest = list(set(dual) - good)
    rng.shuffle(rest)
    complement = Forest(n + 1)
    links = {}
    for e in rest:
        _, a, b = e
        if not primal.join(a, b):
            p, j = dual[e]
            assert complement.join(p, j)
            if p != n:
                links[e] = ((p, j), weight[e])
    assert len({complement.root(i) for i in range(n + 1)}) == 1
    assert n - 2 <= len(links) <= n - 1
    assert sum(w for _, w in links.values()) <= failed
    verify_drawing(
        t, {e: (edge, weight[e]) for e, edge in dual.items() if edge[0] != n}
    )
    return sum(weight.values()) - failed, failed


def triple(length):
    k = (length + 3) // 2
    low = [k - 1, *range(k - 1)]
    high = [*range(k + 1, 2 * k), k]
    t = [v for pair in zip(low, high, strict=True) for v in pair] + [2 * k]
    a, b = 1, 2
    c = list(range(3, 3 + length + 1))
    crossed = [[a, b, c[0]], *([-i, j] for i, j in pairwise(c)), [-c[-1], -b]]
    z = crossed[::-1] + [[b, a]]
    words = coordinates(t, z, iter([[]] * len(z)))[0]
    assert words[k - 1] == [a]
    rec_b = mul(z[-1], inverse(words[k - 1]))
    assert rec_b == [b]
    rec_c = inverse(mul(z[0], rec_b))
    assert rec_c == [c[-1]]
    for w, i in zip(z[1:-2], reversed(c[:-1]), strict=True):
        rec_c = mul(rec_c, inverse(w))
        assert rec_c == [i]
    assert z[-2][:2] == z[-1][::-1]


def main():
    for length in (1, 3, 17, 99):
        triple(length)
    mixed = [[1, -2], [3, -4], [4], [-3, 2], [-1, 5]]
    assert mul(*mixed) == [5]
    lifted = differences(mixed)
    assert all(a[-1] == -b[0] for a, b in pairwise(lifted))
    assert len(mul(*lifted)) == 2
    rng = Random(211593)
    passed = good = failed = 0
    for n in (2, 3, 5, 9, 19, 32, 51):
        lo = list(range(n))
        alternating = [i for pair in zip(lo, lo[::-1]) for i in pair][:n]
        for t in [lo, lo[::-1], alternating] + [rng.sample(lo, n) for _ in range(12)]:
            a, b = verify(t, rng)
            good += a
            failed += b
            passed += 1
    print(f"{passed} orders, {good} cancelled seams and {failed} failed seams passed.")


if __name__ == "__main__":
    main()
