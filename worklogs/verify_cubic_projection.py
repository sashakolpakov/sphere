"""Verify active-pair projection, loop bypass and address inequalities."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb
from random import Random

from verify_four_cycle_kernel import BLOCK, generated, valid
from verify_registration_blocks import rank
from verify_two_hub_rotations import inv, mul, orbs


def graph_check(labels, stats):
    all_links = [x for links in labels.values() for x in links]
    r = rank(all_links)
    d = sum(rank(v) for v in labels.values()) - r
    degrees = Counter(
        i for e in all_links for i in range(e.bit_length()) if e & (1 << i)
    )
    excess = sum(max(t - 6, 0) for t in degrees.values())
    blocks = sorted({b for pair in labels for b in pair})
    n = len(blocks)
    avg = Q(0)
    for j in range(n + 1):
        for earlier in combinations(blocks, j):
            active = rank(
                x
                for (i, l), links in labels.items()
                if i in earlier and l in earlier
                for x in links
            )
            avg += Q(active, (n + 1) * comb(n, j))
    assert avg >= Q(r, 3) + Q(d - excess, 60)
    stats["strict projection gains"] += d > excess
    stats["pair graphs"] += 1
    return r, d, avg


def check(u, v, w, owner, rng, stats):
    n = len(w)
    a = inv(u)
    e = mul(a, v)
    phi = tuple(rng.sample(range(n), n))
    f = mul(phi, e, inv(phi))
    x = mul(phi, a, w, inv(phi))
    q = len(orbs(e))
    assert len(orbs(w)) == q
    p = {i: j for j, orb in enumerate(orbs(e)) for i in orb}
    short = max(Counter(owner).values())
    t = 0
    good = []
    omitted = []
    splits = {j for j, orb in enumerate(orbs(e)) if len({owner[i] for i in orb}) > 1}

    def edge(i):
        return (1 << p[i]) ^ (1 << p[a[i]])

    sums = []
    retained = []
    for c in orbs(w):
        vec = 0
        for i in c:
            vec ^= edge(i)
        sums.append(vec)
        if any(owner[i] != owner[a[i]] for i in c):
            omitted.append(c)
            continue
        elig = [i for i in c if len(c) != 3 or edge(i)]
        if len(c) == 3:
            if len({owner[i] for i in elig}) == 3:
                good.append(c)
            else:
                t += 1
        if elig:
            retained.append((c, elig))
    assert rank(sums) == q - 1
    link_lists = defaultdict(lambda: defaultdict(list))
    multiplicity = Counter()
    for c in good:
        colors = tuple(sorted(owner[i] for i in c))
        multiplicity[colors] += 1
        for i in c:
            col = tuple(b for b in colors if b != owner[i])
            link_lists[owner[i]][col].append(edge(i))
    pairs = len(multiplicity)
    g = len(good)
    b = q - g
    r = d = 0
    gain = Q(0)
    for labels in link_lists.values():
        rr, dd, avg = graph_check(labels, stats)
        r += rr
        d += dd
        gain += avg
    h = sum(max(2 * len(c) - 6, 0) for c in orbs(e))
    assert r >= g - 1
    if q >= 4:
        assert r + d >= g + Q(4 * pairs - g, 3) - 1
    assert gain >= Q(g, 3) + Q(4 * pairs - g - 3 * h, 180) - 1
    stats["good triples"] += g
    parts = sorted(set(owner))
    expected = Q(0)
    sample = tuple(rng.sample(parts, len(parts)))
    for z, order in enumerate(permutations(parts), 1):
        active = []
        for c, elig in retained:
            last = max((owner[i] for i in elig), key=order.index)
            group = {i for i in elig if owner[i] == last}
            vec = 0
            for i in group:
                vec ^= edge(i)
                if sample != order:
                    continue
                j = w[i]
                jumps = []
                while j not in group:
                    if j not in elig and len(orbs_single(e, j)) <= short:
                        steps = 0
                        cur = a[j]
                        while cur != j:
                            cur = e[cur]
                            steps += 1
                            assert steps <= short
                        jumps.append((steps, j))
                        stats["loop jumps"] += 1
                    else:
                        assert (
                            order.index(owner[j]) < order.index(last) or p[j] in splits
                        )
                        jumps.append((None, j))
                    j = w[j]
                for backwards in (False, True):
                    move = inv(x) if backwards else x
                    turn = inv(f) if backwards else f
                    cur = move[phi[a[j] if backwards else i]]
                    walk = jumps[::-1] if backwards else jumps
                    for steps, site in walk:
                        assert cur == phi[site if backwards else a[site]]
                        if steps is not None:
                            for _ in range(steps):
                                cur = turn[cur]
                        else:
                            cur = phi[(a if backwards else u)[inv(phi)[cur]]]
                        cur = move[cur]
                    assert cur == phi[i if backwards else a[j]]
            active.append(vec)
        expected += rank(active)
    cost = sum(Q(1, len(c)) for c in orbs(w))
    assert expected / z >= cost + Q(t, 6) - len(omitted) - 1
    L = n - 3 * q
    uw = cost - Q(2 * q, 3) + Q(n, 9)
    ue = sum(Q((len(c) - 3) ** 2, 9 * len(c)) for c in orbs(e))
    assert b <= 24 * uw + Q(L, 3) + t + len(omitted)
    assert h <= 24 * ue + Q(4 * L, 3)
    stats["systems"] += 1


def orbs_single(e, i):
    c = [i]
    while e[c[-1]] != i:
        c.append(e[c[-1]])
    return c


def arithmetic():
    assert (182 + 65 * 24 + 3 * 24) * 9 == 16326
    for j in range(1, 501):
        z = 24 * Q((j - 3) ** 2, 9 * j)
        assert (j != 3) <= z + Q(j - 3, 3)
        assert max(2 * j - 6, 0) <= z + Q(4 * (j - 3), 3)
    for t in range(1, 81):
        n = 3 * t + 2
        q = t + 1
        L = n - 3 * q
        p = t // 4
        b = t // 5
        h = 2 * t
        g = q - b
        direct = Q(2 * n, 9) - 2 * p - (n - 3 * g)
        active = Q(2 * n, 9) - q + Q(g, 3) + Q(4 * p - g - 3 * h, 180)
        assert 2 * direct + 180 * active == Q(n, 9) + Q(115 * L, 3) - 65 * b - 3 * h


if __name__ == "__main__":
    arithmetic()
    stats = Counter()
    rng = Random(97531)
    for n in range(2, 34):
        for _ in range(4):
            u, v, w = BLOCK[1:] if n == 12 else generated(n, rng)
            for U, V, W in ((u, v, w), (inv(u), mul(inv(u), w), mul(inv(u), v))):
                assert valid(U, V, W)
                k = rng.randrange(3, 6)
                own = [0] * n
                for c in orbs(U):
                    block = rng.randrange(k)
                    for i in c:
                        own[i] = block
                for owner in (own, [0] * n):
                    check(U, V, W, owner, rng, stats)
    for n in range(3, 24):
        for _ in range(10):
            groups = defaultdict(list)
            for v in range(n):
                for s in (1, 2):
                    pair = tuple(sorted(rng.sample(range(6), 2)))
                    groups[pair].append((1 << v) ^ (1 << ((v + s) % n)))
            graph_check(groups, stats)
    assert all(
        stats[x] > 0 for x in ("loop jumps", "good triples", "strict projection gains")
    )
    print(stats)
