"""Test the arbitrary-cut interleaving directly against the crossing products."""

from dataclasses import dataclass
from itertools import count, groupby, pairwise, product
from random import Random

from verify_permutation_crossing_coordinates import inverse, metric, mul, read, row


def edge(i, j):
    return (i, j) if i < j else (j, i)


def crossings(t, x):
    """Go from k to k+1, using the oriented time edge word directly."""
    where = {v: i for i, v in enumerate(t)}
    out = {}
    for k in range(min(t), max(t)):
        start, stop = where[k], where[k + 1]
        step = 1 if start < stop else -1
        w = []
        for i in range(start, stop, step):
            a, b = t[i], t[i + step]
            if a <= k < b:
                w = mul(x[a, b], w)
            if b <= k < a:
                w = mul(inverse(x[b, a]), w)
        out[k] = w
    return out


def oriented(t, x):
    return [x[i, j] if i < j else inverse(x[j, i]) for i, j in pairwise(t)]


def runs_of(t, split):
    return [list(r) for _, r in groupby(t, lambda a: a < split)]


def unshuffle(runs, x, split):
    """Read the two child edge lists and the last parameter from the switches."""
    g = [[]]
    for left, right in pairwise(runs):
        a, b = left[-1], right[0]
        w = x[a, b] if a < b else inverse(x[b, a])
        g.append(mul(w, g[-1]))
    original = {}
    for i, r in enumerate(runs):
        low = r[0] < split
        if 0 < i < len(runs) - 1:
            cut = edge(runs[i - 1][-1], runs[i + 1][0])
            original[cut] = inverse(g[i]) if low else g[i]
        for a, b in pairwise(r):
            e = edge(a, b)
            original[e] = mul(x[e], g[i]) if low else mul(inverse(g[i]), x[e])
    return original, g[-1]


def shuffle(t, split, old, fresh):
    runs = runs_of(t, split)
    g = {a: [] for a in runs[0]} | {a: fresh for a in runs[-1]}
    for i in range(1, len(runs) - 1):
        cut = edge(runs[i - 1][-1], runs[i + 1][0])
        z = old[cut]
        w = inverse(z) if runs[i][0] < split else z
        g.update({a: w for a in runs[i]})

    def new(u, v):
        if v < split:
            return mul(old[u, v], inverse(g[u]))
        if u >= split:
            return mul(g[v], old[u, v])
        return mul(g[v], inverse(g[u]))

    x = {e: new(*e) for e in (edge(*p) for p in pairwise(t))}
    assert unshuffle(runs, x, split) == (old, fresh)
    return x, g


@dataclass
class Chart:
    t: list
    x: dict
    y: dict
    alpha: dict
    beta: dict

    def direct(self):
        return metric(self.x.values()) + metric(self.y.values())

    def triples(self):
        assert not self.alpha[self.t[0]] and not self.beta[self.t[0]]
        assert not self.alpha[min(self.t)] and not self.beta[max(self.t)]
        assert self.y == crossings(self.t, self.x)
        for k, w in self.y.items():
            assert self.beta[k] == mul(self.alpha[k + 1], w)
        tri = {}
        for (i, j), w in self.x.items():
            tri[i, j] = (
                mul(self.alpha[j], inverse(self.alpha[i])),
                mul(self.alpha[j], w, inverse(self.beta[i])),
                mul(self.beta[j], inverse(self.beta[i])),
            )
        return tri


def sample(t, names, rng):
    basis = [[next(names)] for _ in t[1:]]
    if len(basis) > 1:
        for _ in range(len(basis)):
            i, j = rng.sample(range(len(basis)), 2)
            basis[i] = mul(basis[i], inverse(basis[j]))
    x = dict(zip((edge(*p) for p in pairwise(t)), basis, strict=True))
    y = crossings(t, x)
    alpha, beta = {min(t): []}, {max(t): []}
    for k, w in y.items():
        if k == t[0]:
            a = inverse(w)
        elif k + 1 == t[0]:
            a = []
        else:
            a = mul(*rng.choices(basis, k=2))
        alpha[k + 1] = a
        beta[k] = mul(a, w)
    return Chart(t, x, y, alpha, beta)


def verify(t, low, high, fresh):
    split = min(high.t)
    assert [i for i in t if i < split] == low.t
    assert [i for i in t if i >= split] == high.t
    old = low.x | high.x
    x, g = shuffle(t, split, old, fresh)
    y = {}
    for k, w in low.y.items():
        y[k] = mul(w, inverse(g[k]))
    for k, w in high.y.items():
        y[k] = mul(g[k + 1], w)
    y[split - 1] = mul(g[split], inverse(g[split - 1]))
    alpha = low.alpha | {k: mul(a, inverse(g[k])) for k, a in high.alpha.items()}
    beta = high.beta | {k: mul(b, inverse(g[k])) for k, b in low.beta.items()}
    parent = Chart(t, x, y, alpha, beta)
    assert parent.direct() <= low.direct() + high.direct() + 2 * metric(g.values())

    child = low.triples() | high.triples()
    tri = parent.triples()
    price = sum(metric(tr) for e, tr in child.items() if e in tri)
    for (a, b), tr in tri.items():
        if (a, b) in child:
            assert tr == child[a, b]
        else:
            assert a < split <= b
            assert tr == (
                mul(high.alpha[b], inverse(g[b]), inverse(low.alpha[a])),
                mul(high.alpha[b], inverse(low.beta[a])),
                mul(high.beta[b], g[a], inverse(low.beta[a])),
            )
            price += metric(tr)
    assert price == sum(map(metric, tri.values()))

    # Compute the vertical differences again from the actual moving vacancy.
    vertical = []
    for a, b in pairwise(t):
        tr = tri[edge(a, b)]
        vertical.append(tr if a < b else tuple(map(inverse, tr)))
    shifted = [a - min(t) for a in t]
    labels, z, recovered, _ = read(shifted, *row(shifted, vertical))
    assert z == oriented(t, x) and vertical == recovered
    for i, a in enumerate(t):
        assert labels[i, False] == alpha[a] and labels[i, True] == beta[a]

    # Start instead with unrelated formal parent generators.
    free = {e: [j] for j, e in enumerate(x, 1)}
    rec, last = unshuffle(runs_of(t, split), free, split)
    assert shuffle(t, split, rec, last)[0] == free
    return parent


def repeated(t, rng, names):
    if len(t) == 1:
        return sample(t, names, rng)
    split = rng.randrange(min(t) + 1, max(t) + 1)
    a = repeated([i for i in t if i < split], rng, names)
    b = repeated([i for i in t if i >= split], rng, names)
    return verify(t, a, b, [next(names)])


def sparse(k, rng):
    """Reproduce the p and r switch formulas including normalization by P."""
    n = 2 * k + 6
    ids = count(1)
    p = [next(ids)]
    w = [[]] + [[next(ids)] for _ in range(k)]
    v = [[]] + [[next(ids)] for _ in range(k)]

    def child(base, left):
        pairs = list(range(base, base + n, 2))
        seq = [pairs[0], *rng.sample(pairs[1:-1], len(pairs) - 2), pairs[-1]]
        order = [a for i in seq for a in (i, i + 1)]
        x = {edge(a, b): [next(ids)] for a, b in pairwise(order)}
        cuts = set(rng.sample(seq, k))
        blocks = [[]]
        for a in order:
            blocks[-1].append(a)
            if a in cuts:
                j = len(blocks) - 1
                x[a, a + 1] = mul(v[j], p) if left else mul(p, inverse(w[j + 1]))
                blocks.append([])
        return order, x, blocks

    lo, lx, l = child(0, True)
    hi, hx, h = child(n, False)
    ly = crossings(lo, lx)
    hy = crossings(hi, hx)
    adjusted = {e: mul(inverse(p), u) for e, u in hx.items()}
    assert crossings(hi, adjusted) == {i: mul(inverse(p), u) for i, u in hy.items()}
    t = [a for pair in zip(l, h, strict=True) for r in pair for a in r]
    x, _ = shuffle(t, n, lx | adjusted, mul(v[k], p))
    y = crossings(t, x)
    pos = {a: j for j in range(k + 1) for a in l[j] + h[j]}
    for (a, b), u in x.items():
        if b < n:
            assert u == mul(lx[a, b], inverse(w[pos[a]]))
        elif a >= n:
            assert u == mul(v[pos[b]], hx[a, b])
        else:
            assert u == mul(v[pos[b]], p, inverse(w[pos[a]]))
    for i, u in ly.items():
        assert y[i] == mul(u, inverse(w[pos[i]]))
    for i, u in hy.items():
        assert y[i] == mul(v[pos[i + 1]], u)
    assert y[n - 1] == mul(v[0], p, inverse(w[k]))
    for j in range(k):
        assert y[l[j][-1]] == mul(v[j], p, inverse(w[j]))
        assert y[h[j][-1]] == mul(v[j + 1], p, inverse(w[j + 1]))


def main():
    rng = Random(75613)
    total = 0
    for n in range(2, 7):
        for mask in product((False, True), repeat=n):
            split = mask.count(False)
            if split in (0, n):
                continue
            names = count(1)
            low = sample(rng.sample(range(split), split), names, rng)
            high = sample(rng.sample(range(split, n), n - split), names, rng)
            a, b = iter(low.t), iter(high.t)
            t = [next(b if flag else a) for flag in mask]
            verify(t, low, high, [next(names)])
            total += 1
    trials = 0
    for n in (4, 9, 17, 28):
        for _ in range(4):
            repeated(rng.sample(range(n), n), rng, count(1))
            trials += 1
    for k in range(9):
        sparse(k, rng)
    print(
        f"{total} run masks, {trials} recursive orders and 9 sparse comparisons passed."
    )


if __name__ == "__main__":
    main()
