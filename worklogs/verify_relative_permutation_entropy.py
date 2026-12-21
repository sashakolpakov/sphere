"""Test cycle decoding, conditional probability changes and matching transports."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import log2
from random import Random

from verify_simultaneous_forest import comp, inv
from verify_ternary_cubic import mul


def marg(law, left, rev=False):
    ans = Counter()
    for p, w in law.items():
        ans[(inv(p) if rev else p)[left]] += w
    return {x: Fraction(t, sum(ans.values())) for x, t in ans.items()}


def posterior(law, left, right):
    return {g: w for g, w in law.items() if g[left] == right}


def potential(laws, n):
    return sum(
        float(a) ** 1.5 for law in laws for j in range(n) for a in marg(law, j).values()
    )


def run(p, q, initial):
    n = len(p)
    x = comp(inv(p), q)
    y = comp(q, inv(p))
    decoded = ([None] * n, [None] * n)
    todo = set(range(n))
    laws = list(initial)
    total = 0
    rare = 0
    while todo:
        start = min(todo)
        edges = []
        costs = []
        probs = []
        old = laws.copy()
        i = start
        while True:
            side = len(edges) % 2
            step = inv(p) if side else q
            j = step[i]
            l, r = (j, i) if side else (i, j)
            edges.append((l, r))
            costs.append(-log2(marg(old[side], l)[r]))
            probs.append(marg(laws[side], i, side)[j])
            laws[side] = posterior(laws[side], l, r)
            i = j
            if side and i == start:
                break
        length = len(edges)
        # Decode both matchings solely from the products, index, and one right name.
        best = min(range(length), key=costs.__getitem__)
        m = costs[best]
        total += m
        left = [start]
        while x[left[-1]] != start:
            left.append(x[left[-1]])
        assert 2 * len(left) == length
        right = edges[best][1]
        for k in range(len(left)):
            ix = (best // 2 + k) % len(left)
            decoded[0][left[ix]] = right
            decoded[1][x[left[ix]]] = right
            right = y[right]
        todo.difference_update(left)
        # Include the first query a second time after closing the alternating cycle.
        probs.append(marg(laws[0], start)[q[start]])
        assert probs[-1] == 1
        if m > 6 * length:
            rare += 1
            r = next(k + 1 for k, s in enumerate(probs) if -log2(s) < m - 2 * k)
            b = -log2(probs[r - 2])
            assert m < 2 * b and b >= 2 * r
            u = probs[r - 1]
            l, right = edges[(r - 1) % length]
            v = marg(old[(r - 1) % 2], l)[right]
            assert 4 * v < u and 4 * probs[r - 2] < u
            # D(u,v) >= u^(3/2)/4 via v/u <= 1/4.
            assert 4 * v / u <= 1
            assert (
                2 * b * float(probs[r - 2]) * float(u)
                <= 24 * 2 ** (-r / 2) * float(u) ** 1.5 / 4
            )
    assert tuple(decoded[0]) == q and tuple(decoded[1]) == p
    return total, rare


def audit(law_q, law_p):
    n = len(next(iter(law_q)))
    start = potential([law_q, law_p], n)
    rare = 0
    average = 0
    products = Counter()
    h = 0
    for q, p in product(law_q, law_p):
        prob = Fraction(law_q[q] * law_p[p], sum(law_q.values()) * sum(law_p.values()))
        products[comp(inv(p), q), comp(p, inv(q))] += prob
        h -= float(prob) * log2(prob)
        cost, rc = run(p, q, [law_q, law_p])
        average += float(prob) * cost
        rare += rc
    leftover = h + sum(float(z) * log2(z) for z in products.values())
    assert leftover <= average + 3 * n + 1e-8
    assert average <= 12 * n + 60 * (2 * n - start) + 1e-8
    print(n, len(law_q) * len(law_p), len(products), round(leftover, 4), rare)
    return rare


def conjugation_check(n):
    identity = tuple(range(n))
    involutions = [p for p in permutations(identity) if inv(p) == p]
    count = 0
    for z in permutations(identity):
        zi = inv(z)
        for b in involutions:
            y = mul(b, z, b, zi, b)
            for c in involutions:
                m = comp(c, b)
                u = mul(z, m, zi)
                v = mul(y, m, y)
                assert mul(b, m, b) == inv(m)
                eq = mul(c, y, c) == mul(z, c, zi)
                assert eq == (mul(b, u, b) == comp(inv(m), v))
                assert eq == (mul(b, v, b) == comp(inv(m), u))
                count += int(eq and b != c)
    print(n, count, "ordered distinct solutions")
    return count


if __name__ == "__main__":
    rng = Random(721)
    all_four = dict.fromkeys(permutations(range(4)), 1)
    audit(all_four, all_four)
    for n in (3, 5, 7, 10):
        samples = [
            {tuple(rng.sample(range(n), n)): rng.randrange(1, 30) for _ in range(20)}
            for _ in range(2)
        ]
        audit(*samples)
    # When both rare alternatives are chosen, the first repeated answer is cheap.
    assert audit(
        {(1, 0, 2, 3): 1, (2, 3, 0, 1): 2**80}, {(0, 1, 2, 3): 1, (2, 3, 0, 1): 2**80}
    )
    assert conjugation_check(5)
