"""Verify tight-cut costs, positive words, joins and their two inverse prefixes."""

from collections import Counter
from itertools import combinations, permutations
from random import Random

from verify_common_runs import keep
from verify_register_first_return import hom
from verify_residue_complements import cycles, from_cycles, inv, mul, prefix
from verify_two_hub_rotations import c, cyc, o, orbs, plane


def positive(*ps):
    rows = [[i + 1 for i in z] for p in ps for z in cycles(p)]
    return hom(len(ps[0]), rows, {}) == 1


def opposite(p, q, w):
    return mul(inv(p), w), mul(inv(q), w), w


def checks(p, q, w):
    n = len(w)
    assert positive(p, q, w) and positive(*opposite(p, q, w))
    assert all(plane(x, y) for x, y in combinations([p, q, w], 2))
    x, y, _ = opposite(p, q, w)
    assert plane(x, y)
    assert o(x, y) == o(p, q) == o(p, q, w)
    assert c(p) + c(q) + c(w) == n + o(p, w) + o(q, w)


def amalgamate(p, q, w):
    # Join p,w components through q. Track original names through both prefixes.
    checks(p, q, w)
    assert o(p, q) == 1
    n = len(w)
    initial = p, w, q
    blocks = [(i,) for i in range(n)]
    k = o(q, w)
    while o(p, w) > 1:
        z = orbs(p, w)[0]
        i = next(i for i in z if q[i] not in z)
        j = q[i]
        r = [h for h in range(len(q)) if h != j]
        t = cyc(len(q), (i, j))
        before = o(p, w)
        p, q, w = keep(mul(p, t), r), keep(q, r), keep(mul(w, t), r)
        assert o(p, w) == before - 1 and o(q, w) == k
        blocks[i] += blocks[j]
        blocks.pop(j)
        checks(p, q, w)

    def expanded(v):
        return from_cycles([sum((blocks[i] for i in z), ()) for z in cycles(v)])

    for index, (a, v) in enumerate(zip(initial, (p, w, q), strict=True)):
        assert prefix(a, expanded(v))
        assert c(a) - c(v) == (n - len(w)) * (index != 2)
    assert expanded(q) == initial[-1]
    return p, q, w


def factor(a, b, w, s, stats):
    x, y, _ = opposite(a, b, w)
    assert plane(a, b) and plane(x, y) and o(a, b) == o(x, y) == 1
    assert all(i in s or i == j for i, j in enumerate(w))
    p, q, h = (keep(z, s) for z in (a, b, w))
    checks(p, q, h)
    delta = o(p, h) + o(q, h) - 2 * o(p, q)
    assert delta >= 0
    total = 0
    for z in orbs(p, q):
        u, v, g = (keep(t, z) for t in (p, q, h))
        if min(o(u, g), o(v, g)) > 1:
            stats["two rounds"] += 1
        u, v, g = amalgamate(u, v, g)
        v, u, g = amalgamate(v, u, g)
        assert o(u, v) == o(u, g) == o(v, g) == 1
        assert c(u) + c(v) + c(g) == len(g) + 2
        total += len(g)
    assert total == len(s) - delta
    stats["surplus removed"] += delta
    stats["disconnected restrictions"] += o(p, q) > 1
    return total


def dual_cost(a, b, w, sites):
    n = len(a)
    d = mul(inv(a), b)
    z = {i: k for k, row in enumerate(cycles(d)) for i in row}
    ranks = list(range(c(d)))
    fixed = [i for i in range(n) if i not in sites]
    for i in fixed:
        u, v = ranks[z[i]], ranks[z[inv(a)[i]]]
        ranks = [u if x == v else x for x in ranks]
    rank = c(d) - len(set(ranks))
    optimal = n
    for bits in range(1 << len(fixed)):
        r = sites + [i for k, i in enumerate(fixed) if bits >> k & 1]
        p, q, h = (keep(t, r) for t in (a, b, w))
        cost = len(r) - o(p, h) - o(q, h) + 2 * o(p, q)
        assert cost == n - c(w) + c(mul(inv(p), q))
        optimal = min(optimal, cost)
    assert optimal == n - c(w) + c(d) - rank
    return rank, optimal


def verify(a, b, w, t, stats):
    n = len(a)
    assert prefix(t, inv(w))
    assert c(a) + c(b) == c(mul(a, t)) + c(mul(b, t))
    pieces = ((a, b, inv(t)), (mul(a, t), mul(b, t), mul(w, t)))
    s = [[i for i, j in enumerate(p) if i != j] for _, _, p in pieces]
    stats["overlaps"] += not set(s[0]).isdisjoint(s[1])
    for (p, q, v), sites in zip(pieces, s, strict=True):
        factor(p, q, v, sites, stats)
    stats["cuts"] += 1
    if not all(s):
        return
    (r1, l1), (r2, l2) = [
        dual_cost(*piece, r) for piece, r in zip(pieces, s, strict=True)
    ]
    assert l1 + l2 == n + c(w) - r1 - r2
    if set(s[0]).isdisjoint(s[1]):
        assert r1 >= sum(row[0] not in s[0] for row in cycles(w))
        assert r2 >= sum(row[0] not in s[1] for row in cycles(w))
        assert l1 + l2 <= n
        stats["disjoint cuts"] += 1
    if all(len(z) <= 2 for z in cycles(pieces[1][2])) and set(s[0]).isdisjoint(s[1]):
        k = len(s[1]) // 2
        if not k:
            return
        assert o(a, pieces[0][2]) + o(b, pieces[0][2]) == k + 2
        r = sorted(set(range(n)) - set(s[1]))
        d = sum(1 for p in (a, b) for row in cycles(p) if set(row).isdisjoint(r))
        j = o(keep(a, r), keep(b, r))
        h = factor(*pieces[0], r, stats)
        assert h + 2 * k == n - k + d + 2 * (j - 1)
        assert r1 >= 2 * k - d - j + 1
        assert l1 + l2 <= n - k + d + j - 1
        if j == 1 and not d:
            stats["full savings"] += 1


def main():
    stats = Counter()
    rng = Random(123253)
    for n in range(2, 8):
        h = list(permutations(range(n)))
        good = 0
        for _ in range(200000):
            a, b, w = (rng.choice(h) for _ in range(3))
            if c(a) + c(b) + c(w) != n + 2:
                continue
            if not all(
                plane(p, q) and o(p, q) == 1 for p, q in combinations((a, b, w), 2)
            ):
                continue
            if not positive(a, b, w):
                continue
            checks(a, b, w)
            for t in h:
                if prefix(t, inv(w)) and c(a) + c(b) == c(mul(a, t)) + c(mul(b, t)):
                    verify(a, b, w, t, stats)
            good += 1
            if good == 15:
                break
        assert good == 15
    print(dict(stats))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
