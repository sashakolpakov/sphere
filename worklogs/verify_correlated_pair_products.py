"""Check the adaptive two-matching estimates on finite joint laws."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import e, log, log2
from random import Random

from verify_simultaneous_forest import comp, inv


def entropy(weights):
    z = sum(weights)
    return sum(-w / z * log2(w / z) for w in weights)


def aggregate(law, key):
    out = Counter()
    for pair, weight in law.items():
        out[key(pair)] += weight
    return entropy(out.values())


def probability(law, event):
    s, i, j = event
    return Fraction(
        sum(w for pair, w in law.items() if pair[s][i] == j), sum(law.values())
    )


def psi(p):
    return float(p) / (1 - log(p)) if p else 0.0


def divergence(u, v):
    a = 1 - log(v)
    return psi(u) - psi(v) - (1 / a + 1 / a**2) * float(u - v)


def replay(pair, law, used):
    n = len(pair[0])
    todo = set(range(n))
    totals = [0.0] * 5
    while todo:
        start = min(todo)
        i = start
        history = [law]
        edges = []
        while True:
            s = len(edges) % 2
            j = (inv(pair[1]) if s else pair[0])[i]
            left, right = (j, i) if s else (i, j)
            todo.discard(left)
            edges.append((s, left, right))
            law = {x: w for x, w in law.items() if x[s][left] == right}
            history.append(law)
            i = j
            if s and i == start:
                break
        length = len(edges)
        edges.append(edges[0])
        v = [probability(history[0], x) for x in edges]
        s = [-log2(probability(h, x)) for h, x in zip(history, edges, strict=True)]
        d = m = -log2(max(v))
        assert s[-1] == 0
        payment = 0
        for k in range(1, length + 1):
            r = k + 1
            u = probability(history[k - 1], edges[k])
            t = -log2(u)
            b, c = s[k - 1 : k + 1]
            j = max(t - c, 0)
            totals[1] += t - c
            totals[2] += j
            if d == 0:
                continue
            if d < r:
                payment += length + 1
                used.add("short")
                d = 0
                continue
            if d - t <= 1:
                payment += j + 1
                used.add("adjacent")
            elif d - t + c < 6 * log2(d + 2):
                payment += j + 6 * log2(m + 2)
                used.add("terminal")
                d = 0
                continue
            else:
                used.add("potential")
                div = divergence(u, v[k])
                assert 2 * v[k] <= u and b >= d >= r
                assert div >= float(u) / (32 * (1 + t) ** 2)
                assert d * 2 ** (-b - c) <= 32 * div / (r + 1) ** 3
                totals[3] += d
                payment += d
            d = min(d, c)
        assert d == 0 and payment >= m - 1e-9
        totals[0] += m
        totals[4] += log2(m + 2)
    assert len(law) == 1
    return totals


def audit(law, used, diagonal=False):
    n = len(next(iter(law))[0])
    h = entropy(law.values())
    info = sum(aggregate(law, lambda x, s=s: x[s]) for s in range(2)) - h
    missing = h - aggregate(
        law, lambda x: (comp(inv(x[1]), x[0]), comp(x[1], inv(x[0])))
    )
    initial = sum(
        psi(probability(law, event)) for event in product(range(2), range(n), range(n))
    )
    estimates = [0.0] * 5
    for pair, weight in law.items():
        for i, val in enumerate(replay(pair, law, used)):
            estimates[i] += weight / sum(law.values()) * val
    cost, drift, positive, charge, tail = estimates
    assert -1e-8 <= drift <= info + 1e-8
    assert positive <= info + 2 * n / (e * log(2)) + 1e-8
    assert missing <= cost + 3 * n + 1e-8
    assert charge <= 8 * (2 * n - initial) + 1e-8
    assert cost <= positive + charge + 5 * n + 1e-8 + 6 * tail
    assert tail <= n * log2(2 + cost / n) + 1e-8
    if diagonal:
        assert abs(missing - info) < 1e-8 and abs(info - drift) < 1e-8
    print(
        n,
        len(law),
        "I, lost, positive variation",
        *(round(x, 4) for x in (info, missing, positive)),
    )


if __name__ == "__main__":
    used = set()
    rng = Random(1024)
    four = list(permutations(range(4)))
    audit({(p, p): 1 for p in four}, used, True)
    audit({(p, q): 1 + 99 * (p == q) for p, q in product(four, repeat=2)}, used)
    audit({(p, q): 1 for p, q in product(four, repeat=2) if comp(p, q)[0] == 1}, used)
    for n in [5, 9, 13]:
        pool = [tuple(rng.sample(range(n), n)) for _ in range(17)]
        audit(
            {
                (p, q): rng.randint(1, 99)
                for p, q in product(pool, repeat=2)
                if rng.randrange(3)
            },
            used,
        )
    alt = (2, 3, 0, 1)
    for k in (9, 128):
        audit(
            {
                (q, p): 2 ** (k * ((q == alt) + (p == alt)))
                for q, p in product([(1, 0, 2, 3), alt], [(0, 1, 2, 3), alt])
            },
            used,
        )
    assert used == {"potential", "short", "adjacent", "terminal"}, used
    print(sorted(used))
