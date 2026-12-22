"""Verify the coefficient tree, the leaf elimination and imprimitive lifts."""

from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

from verify_bank_exchange import cycles
from verify_third_permutation_alternating import det
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def y_of(h, z):
    return mul(h, h, h, inv(z), inv(h))


def order(h, z):
    return abs(
        det(
            [
                [
                    int(i == j) + int(h[i] == j) + int(h[h[i]] == j) - int(z[i] == j)
                    for j in h
                ]
                for i in h
            ]
        )
    )


def tree(h, z):
    v = mul(h, h)
    names = {i: q for q, row in enumerate(orbs(z, v)) for i in row}
    (pin,) = [x for x in h if x == h[x]]
    graph = defaultdict(list)
    for row in cycles(h):
        if len(row) == 1:
            continue
        a, b = map(names.get, row[:2])
        assert a != b and all(names[i] == (a, b)[j % 2] for j, i in enumerate(row))
        graph[a].append((b, row[0]))
        graph[b].append((a, row[1]))
    queue = [names[pin]]
    depth = {queue[0]: 0}
    edges = []
    for a in queue:
        for b, i in graph[a]:
            if b in depth:
                continue
            depth[b] = depth[a] + 1
            edges.append((a, b, i))
            queue.append(b)
    assert len(queue) == len(set(names.values())) == len(cycles(h))
    return names, pin, depth, edges


def simplify(h, z, stats):
    assert c(mul(z, h)) == 1
    if len(h) == 1:
        assert h == z == (0,)
        return
    labels, pin, depth, _edges = tree(h, z)
    a = max(h, key=lambda i: depth[labels[i]])
    b = h[a]
    erase = {a, b}
    g = tuple(range(len(h)))
    if h[b] == a:
        assert z[a] == a
        stats["two"] += 1
    else:
        x = h[b]
        d = h[x]
        erase.update([x, d])
        assert {z[a], z[x]} == {a, x}
        if z[a] == a:
            g = cyc(len(h), (b, d))
            stats["four fixed"] += 1
        else:
            stats["four swap"] += 1
    assert pin not in erase
    keep = sorted(set(h) - erase)

    def first(p):
        r = []
        for j in keep:
            x = p[j]
            while x in erase:
                x = p[x]
            r.append(keep.index(x))
        return tuple(r)

    u = mul(z, h)
    for j in erase:
        if labels[j] != labels[a]:
            assert u[u[j]] == z[g[j]]
    ht, zt = first(h), first(mul(z, g))
    assert first(u) == mul(zt, ht)
    assert order(h, z) == order(ht, zt) == 2
    simplify(ht, zt, stats)


def check_lift(h, z, h0, z0, f, stats):
    y = y_of(h, z)
    m = len(h)
    if c(y) + c(z) + c(mul(inv(y), z)) != m + 2 or o(y, z) != 1:
        return
    name, pin, depth, edges = tree(h0, z0)
    v = mul(h, h)
    v0 = mul(h0, h0)
    p = mul(v, inv(z))
    p0 = mul(v0, inv(z0))

    def defect(i, q, q0):
        assert all(q[f * i + j] // f == q0[i] for j in range(f))
        r = []
        for j in range(f):
            x = q[f * i + j]
            while x // f != i:
                x = q[x]
            r.append(x % f)
        return f - c(tuple(r))

    mass = Counter()
    for q, q0 in ((p, p0), (z, z0)):
        for row in cycles(q0):
            i = row[0]
            mass[name[i]] += defect(i, q, q0)
    assert sum(mass.values()) == f - 2 + c(mul(z, inv(y))) <= 2 * (f - 1)
    R = sum((1 + depth[i]) * m for i, m in mass.items())
    cost = defect(pin, v, v0)
    for a, b, i in reversed(edges):
        g = defect(i, v, v0)
        assert g == defect(h0[i], v, v0) <= mass[b]
        cost += g
        mass[a] += mass[b]
    assert cost <= R
    alpha = mul(v, v)
    d = sum(i != j for i, j in enumerate(alpha))
    s = mul(z, h)
    assert d <= 8 * cost and c(mul(s, s)) <= f
    assert mul(s, s) == mul(z, inv(y), alpha)
    stats["lifts"] += 1
    stats["moving fourth"] += d > 0
    if d and order(h, z) == 2:
        stats["det two with movement"] += 1


def main():
    stats = Counter()
    rng = Random(531)
    for n in (1, 3, 5, 7):
        s = cyc(n, tuple(range(n)))
        for h in permutations(range(n)):
            if c(mul(h, h, h, h)) != n:
                continue
            z = mul(s, inv(h))
            if c(z) + c(y_of(h, z)) != n + 1:
                continue
            simplify(h, z, stats)
            stats["bases"] += 1
            if n == 1:
                continue
            for f in (2, 3):
                perms = list(permutations(range(f)))

                def lift(q, rows, f=f, n=n):
                    return tuple(f * q[i] + x for i in range(n) for x in rows[i])

                if n == 3:
                    tables = product(perms, repeat=2 * n)
                else:
                    tables = []
                    for _ in range(30):
                        rows = [perms[0]] * (2 * n)
                        for i in rng.sample(range(2 * n), rng.randrange(1, 5)):
                            rows[i] = rng.choice(perms)
                        tables.append(rows)
                for table in tables:
                    check_lift(lift(h, table[:n]), lift(z, table[n:]), h, z, f, stats)
    assert all(stats[k] for k in ("two", "four fixed", "four swap", "moving fourth"))
    print(stats)


if __name__ == "__main__":
    main()
