"""Check acyclic crossings, exact colour recovery and the full pair matrix."""

from itertools import combinations, permutations
from random import Random

from verify_local_pair_slopes import test_det
from verify_residue_complements import clock, cycles, from_cycles, mul
from verify_transport_folds import connected, folds, graph, incidence_rank, plane


def split(d, red):
    return tuple(d[i] if i in red else i for i in range(len(d)))


def undirected(t):
    d = mul(t, t)

    def chord(i):
        return min(i, d[i])

    return d, {chord(i): chord(j) for i, j in enumerate(t)}


def crossing_order(p, d, mate):
    q = {}
    i = 0
    while i not in q:
        q[i] = len(q)
        i = p[i]
    assert len(q) == len(d)
    digs = {x: set() for x in mate}
    for a, b in combinations(mate, 2):
        i, j = sorted((q[a], q[d[a]]))
        if (i < q[b] < j) ^ (i < q[d[b]] < j):
            digs[a].add(mate[b])
            digs[b].add(mate[a])
    early = []
    left = set(mate)
    while left:
        for a in sorted(left):
            if not any(a in digs[b] for b in left):
                early.append(a)
                left -= {a, mate[a]}
                break
        else:
            return None
    order = early + [mate[a] for a in reversed(early)]
    assert all(order.index(a) < order.index(b) for a in mate for b in digs[a])
    return order


def tests(s, t):
    assert plane(s, mul(t, t))
    d, mate = undirected(t)
    k = len(t) // 4
    folded = len(set(folds(graph(s, t)[0]).values())) == 2
    trees = []
    successful = []
    for r in combinations(mate, len(cycles(s)) - 1):
        red = {i for a in r for i in (a, d[a])}
        a = split(d, red)
        p = mul(s, a)
        if len(cycles(p)) != 1:
            continue
        assert len(cycles(mul(p, a))) == len(r) + 1
        assert len(cycles(mul(p, a, d))) == 2 * k - len(r) + 1
        if all(mate[i] in r for i in r):
            trees.append(a)
            order = crossing_order(p, d, mate)
            if order is not None:
                successful.append((a, p, order))
    assert bool(successful) == folded
    if not folded:
        return False, False
    assert len(trees) == len(successful) == 1
    a, p, order = successful[0]
    late = {i for c in order[k:] for i in (c, d[c])}
    l = split(d, late)
    h = mul(p, l)
    z = mul(l, a, t)
    assert mul(h, z) == mul(s, t) and t == mul(a, l, z)
    assert all(len(c) == 2 for c in cycles(z))
    assert all((i in late) != (j in late) and z[d[i]] == d[j] for i, j in enumerate(z))
    assert len(cycles(h)) == k + 1 and connected(h, z)
    q, r = incidence_rank(s, t)
    assert q <= k + 1 and r == q - 1
    if q == k + 1:
        even = {i for c in cycles(t) for i in c[::2]}
        b = [0] * len(t)
        for c in cycles(t):
            b[c[0]] = 1
        assert test_det(t, s, even, b) == (1, 1, 1)
        assert plane(h, z)
    return True, q == k + 1


def delete(p, a, t, keep):
    n = len(p)

    def restricted(u):
        names = {j: i for i, j in enumerate(sorted(keep))}
        return from_cycles(
            [
                tuple(names[j] for j in c if j in keep)
                for c in cycles(u)
                if keep.intersection(c)
            ]
        )

    active = mul(restricted(p), restricted(a), restricted(t))
    assert len(cycles(active)) >= len(cycles(mul(p, a, t))) - 3 * ((n - len(keep)) // 4)


def examples():
    for q in range(1, 4):
        n = 8 * q
        a = list(range(n))
        for i in range(0, n, 8):
            a[i], a[i + 1] = i + 1, i
            a[i + 2], a[i + 5] = i + 5, i + 2
        t = from_cycles(
            [
                tuple(i + x for x in c)
                for i in range(0, n, 8)
                for c in ((0, 2, 1, 5), (3, 4, 7, 6))
            ]
        )
        p = clock(n)
        s = mul(p, tuple(a))
        assert tests(s, t) == (True, True)
        first = {(0, 1), (2, 5)}
        second = {(3, 7), (4, 6)}
        assert all(
            not any(
                all(
                    not ((i < x < j) ^ (i < y < j))
                    for (i, j), (x, y) in ((a, b), (aa, bb))
                )
                for b in second
                for bb in second - {b}
            )
            for a in first
            for aa in first - {a}
        )


def main():
    examples()
    full = passed = 0
    for n in (4, 8):
        t = from_cycles([tuple(range(i, i + 4)) for i in range(0, n, 4)])
        d = mul(t, t)
        for s in permutations(range(n)):
            if plane(s, d):
                c, v = tests(s, t)
                full += c
                passed += v
    assert full > passed > 0
    rng = Random(41178)
    for k in range(2, 9):
        p = clock(4 * k)
        for _ in range(50):
            red, blue = [], []
            for i in p:
                (red if rng.randrange(2) else blue).append(i)
            if len(red) % 2:
                blue.append(red.pop())

            def nc(u):
                result = []
                u = u[:]
                while u:
                    j = rng.randrange(len(u) - 1)
                    result.append(u[j : j + 2])
                    del u[j : j + 2]
                return result

            aa, bb = nc(sorted(red)), nc(sorted(blue))
            d = from_cycles(aa + bb)
            a = split(d, set(red))
            halves = aa + bb
            rng.shuffle(halves)
            tetrads = []
            for x, y in zip(halves[::2], halves[1::2], strict=True):
                rng.shuffle(y)
                tetrads.append((x[0], y[0], x[1], y[1]))
            t = from_cycles(tetrads)
            assert mul(t, t) == d
            assert plane(mul(p, a), d)
            keep = {j for row in tetrads[: rng.randrange(1, k)] for j in row}
            delete(p, a, t, keep)
            if k <= 4:
                tests(mul(p, a), t)
    print("Verified complete folds and maximal K counts", full, passed)
    print("Colour recovery, quartet deletion and full return matrices passed")


if __name__ == "__main__":
    main()
