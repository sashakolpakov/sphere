"""Check the inverse on first-return paths and a prescribed numerical order."""

from collections import Counter
from itertools import permutations
from random import Random


def mul(x, y):
    return tuple(x[j] for j in y)


def inv(x):
    return tuple(map(x.index, range(len(x))))


def names(x):
    found = {}
    for i in range(len(x)):
        j = i
        while j not in found:
            found[j] = i
            j = x[j]
    return found


def rank(rows):
    piv = {}
    for w in rows:
        t = 0
        for i in w:
            t ^= 1 << i
        while t:
            j = t.bit_length()
            if j not in piv:
                piv[j] = t
                break
            t ^= piv[j]
    return len(piv)


def feedback(neighbours):
    seeds = {j for j, ns in neighbours.items() if len(ns) > 1}
    done = set(seeds)
    for j in neighbours:
        chain = set()
        while j not in done:
            if j in chain:
                seeds.add(j)
                break
            chain.add(j)
            if not neighbours[j]:
                break
            j = neighbours[j][0]
        done.update(chain)
    return seeds


def endpoints(alpha, r):
    out = {}
    lab = names(alpha)
    for i in sorted(r):
        out.setdefault(lab[i], i)
    return out


def decode(alpha, gamma, delta, ends, seeds):
    start = {k: i for i, k in delta.items()}
    arrows = {}
    targets = endpoints(alpha, delta)

    def install(i, j):
        while i not in arrows:
            arrows[i] = j
            i, j = gamma[i], alpha[j]
        assert arrows[i] == j

    for i, j in seeds:
        install(i, j)
    while len(arrows) < len(alpha):
        old = len(arrows)
        for k in targets.values():
            i = start[k]
            while i in arrows and i not in ends:
                i = arrows[i]
            if i in ends:
                install(i, k)
        assert len(arrows) > old
    return tuple(arrows[i] for i in range(len(alpha)))


def test(alpha, x, y, stats):
    n = len(x)
    u, d = names(alpha), names(x)
    if rank([n + d[i], u[y[i]], n + d[y[i]]] for i in range(n)) != n:
        return
    r = {i for i, j in enumerate(x) if i != j} or {0}
    q = len({d[i] for i in r})
    delta = {}
    paths = {}
    compressed = []
    for i in r:
        j = y[i]
        row = []
        while j not in r:
            row.append(u[j])
            j = y[j]
        delta[i] = j
        paths[j] = row
        compressed.append([n + d[i], *row, u[j], n + d[j]])
    assert rank(compressed) == len(r)
    out = {j: paths[z] for j, z in endpoints(alpha, r).items()}
    inside = {j: [] for j in out}
    for i, row in out.items():
        for j in row:
            inside[j].append(i)
    b = sum(k >= 3 for k in Counter(u.values()).values())
    l = sum(len(row) >= 2 for row in paths.values())
    yi = inv(y)
    e = {yi[j] for j in r}
    gamma = mul(yi, mul(alpha, y))
    assert len(out) - rank(([i, *row] for i, row in out.items())) < q
    for adj, bound in [(out, l), (inside, b)]:
        marked = feedback(adj)
        assert len(marked) < bound + q
        seeds = [(yi[i], i) for i in marked]
        assert decode(alpha, gamma, delta, e, seeds) == y
    stats["all"] += 1
    stats["many"] += q > 1
    stats["marked"] += bool(feedback(inside) and feedback(out))


def main():
    # The decoding argument itself needs no restriction on gamma or the Euler sum.
    rng = Random(225)
    stats = Counter()
    for n in range(1, 6):
        L = tuple(range(1, n)) + (0,)
        for alpha in permutations(range(n)):
            x = mul(inv(alpha), L)
            if len(set(names(alpha).values())) + len(set(names(x).values())) != n + 1:
                continue
            for y in permutations(range(n)):
                test(alpha, x, y, stats)
    for n in [9, 16, 40, 80]:
        L = tuple(range(1, n)) + (0,)
        for _ in range(100):
            x = list(range(n))
            for i in range(1, n):
                if rng.randrange(2):
                    x[i], x[i - 1] = x[i - 1], x[i]
            alpha = mul(L, inv(x))
            y = tuple(rng.sample(range(n), n))
            test(alpha, x, y, stats)
    assert min(stats[k] for k in ["many", "marked"]) > 0
    print("Exact recoveries", dict(stats))


if __name__ == "__main__":
    main()
