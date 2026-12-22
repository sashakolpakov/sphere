"""Test the reflected coefficient pair and the mixed three-step code."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from random import Random

from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def charts(x, z):
    n = len(x)
    q = mul(x, z)
    y = mul(q, x, inv(q))
    f = mul(y, z)
    a, b = mul(x, z, x), mul(y, x, y)
    mirror = mul(x, inv(z))
    yp = mul(mirror, x, inv(mirror))
    assert mul(yp, z) == mul(inv(q), f, q)
    assert mul(q, yp, inv(q)) == b
    assert mul(q, z, inv(q)) == a
    assert mul(b, a) == f
    assert mul(y, b, f) == mul(b, f, y, b, y)
    assert o(y, z) == o(b, a) == 1
    assert c(y) + c(z) + c(f) == c(b) + c(a) + c(f) == n + 2
    assert mul(y, b, y) == x
    return q, y, b, f


def check(y, b, f, owner, rng, stats):
    n = len(y)
    vertices = orbs(f)
    v = {i: j for j, orb in enumerate(vertices) for i in orb}
    q = len(vertices)

    def edge(i, j):
        return (1 << v[i]) ^ (1 << v[j])

    pi = tuple(rng.sample(range(n), n))
    first = {"Y": y, "B": b, "F": f, "I": inv(f)}
    other = {k: mul(pi, p, inv(pi)) for k, p in first.items() if k != "Y"}
    word = "BIYBYFBY"
    paths = []
    columns = []
    for root in range(n):
        i = root
        by_y = by_b = 0
        walk = []
        for w in word:
            j = first[w][i]
            walk.append((w, i, j))
            if w == "Y":
                by_y ^= edge(i, j)
            if w == "B":
                by_b ^= edge(i, j)
            i = j
        assert i == root and by_y == by_b
        columns.append(by_y)
        if all(owner[u] == owner[t] for w, u, t in walk if w == "Y"):
            paths.append(walk)
    assert rank(columns) == q - 1
    s = sum(owner[i] != owner[j] for i, j in enumerate(y))
    assert len(paths) >= n - 3 * s

    def info(order):
        out = {i: [] for i in order}
        cols = []
        partial = []
        for walk in paths:
            t = max((owner[u] for w, u, j in walk if w == "Y"), key=order.index)
            cuts = {k for k, (w, i, j) in enumerate(walk) if w == "Y" and owner[i] == t}
            row = 0
            for k in cuts:
                i = walk[k][2]
                l = (k + 1) % len(walk)
                seq = []
                while l not in cuts:
                    seq.append(walk[l][0])
                    l = (l + 1) % len(walk)
                j = walk[l][1]
                out[t].append((i, j, tuple(seq)))
                cols.append(edge(i, j))
                row ^= edge(walk[k][1], walk[k][2])
            partial.append(row)
        assert rank(cols) >= rank(partial)
        return rank(cols), rank(partial), out

    parts = sorted(set(owner))
    avg = Fraction(0)
    best = -1
    for k, order in enumerate(permutations(parts), 1):
        r, t, out = info(order)
        avg += t
        if r > best:
            best = r
            choices = out
    assert avg / k >= Fraction(q - 1 - 3 * s, 3)
    known = {}
    rev = {}

    def install(i, j):
        for _ in range(len(vertices[v[i]])):
            assert known.get(i, j) == j
            known[i] = j
            rev[j] = i
            i, j = f[i], other["F"][j]

    for orb in vertices:
        if len({owner[i] for i in orb}) > 1:
            install(orb[0], pi[orb[0]])
    paid = 0
    inverse = {"Y": "Y", "B": "B", "F": "I", "I": "F"}
    for t, batch in choices.items():
        origins = set(known)
        waiting = list(batch)
        while True:
            for k, (i, j, walk) in enumerate(waiting):
                if i not in known and j not in known:
                    continue
                waiting.pop(k)
                back = j in known and (i not in known or rng.randrange(2))
                if back:
                    i, j = j, i
                    walk = [inverse[key] for key in reversed(walk)]
                u = known[i]
                for key in walk:
                    if key == "Y":
                        assert rev[u] in origins and y[rev[u]] in origins
                        u = known[y[rev[u]]]
                    else:
                        u = other[key][u]
                install(j, u)
                stats["walk", bool(back), "Y" in walk] += 1
                break
            else:
                options = [
                    i for i, t1 in enumerate(owner) if t1 == t and i not in known
                ]
                if not options:
                    break
                root = options[0]
                paid += 1
                install(root, pi[root])
        assert not waiting
    assert paid <= q - best
    assert tuple(known[i] for i in range(n)) == pi
    assert mul(inv(pi), other["B"], pi) == b
    stats["partitions"] += 1


def main():
    stats = Counter()
    rng = Random(38691)
    for n in (6, 12, 18, 24, 30):
        z = cyc(n, *(tuple(range(i, i + 3)) for i in range(0, n, 3)))
        hits = 0
        for _ in range(10000):
            r = rng.sample(range(n), n)
            x = cyc(n, *zip(r[::2], r[1::2], strict=True))
            q = mul(x, z)
            y = mul(q, x, inv(q))
            if c(mul(y, z)) != n // 6 + 2 or o(y, z) != 1:
                continue
            unit = [1 << min(i, x[i]) for i in range(n)]
            if rank(unit[i] ^ unit[z[i]] ^ unit[z[x[i]]] for i in range(n)) != n // 2:
                continue
            q, y, b, f = charts(x, z)
            hits += 1
            stats["actions", c(q) == 1] += 1
            for pk in (y, f):
                owner = [0] * n
                for orb in orbs(pk):
                    t = rng.randrange(3)
                    for i in orb:
                        owner[i] = t
                check(y, b, f, owner, rng, stats)
            if hits >= 12:
                break
    assert stats["actions", True] and stats["actions", False]
    assert all(stats["walk", d, t] for d in (True, False) for t in (True, False))
    print(stats)


if __name__ == "__main__":
    main()
