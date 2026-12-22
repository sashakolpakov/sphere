"""Check simultaneous fold reconstruction using anonymous edges and bit differences."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random

from verify_erasing_generator_names import (
    complete,
    encode,
    joins,
    long_orders,
    mul,
    roots,
    rows,
)


def offsets(darts, links):
    nb = defaultdict(list)
    for x, y, e in links:
        nb[x].append((y, e))
        nb[y].append((x, e))
    root, d = {}, {}
    for x in darts:
        if x in d:
            continue
        root[x], d[x] = x, 0
        stack = [x]
        while stack:
            u = stack.pop()
            for v, e in nb[u]:
                if v not in d:
                    d[v], root[v] = d[u] ^ e, x
                    stack.append(v)
                assert root[v] == x and d[v] == d[u] ^ e
    return root, d


def indices(labels):
    freq = Counter()
    ids = {}
    for x, label in labels.items():
        ids[x] = freq[label]
        freq[label] += 1
    return ids


def check(data, bits, rng):
    c, pair, r, z = data
    psi = {x: pair[x & ~1] + 1 - x % 2 for x in r}
    alpha = {x + 1: c[x] for x in c}
    alpha.update({y: x for x, y in alpha.items()})
    deg = Counter(z.values())
    bucket = {x: (deg[z[x]] // 2 - 1).bit_length() for x in r}
    levels = range(1 + (len(c) - 1).bit_length())
    dart = {x: tuple(rng.getrandbits(bits) for j in levels) for x in r}
    centre = {
        y: tuple(rng.getrandbits(bits) if 2 << j >= deg[y] else None for j in levels)
        for y in deg
    }
    ci = indices(centre)
    di = indices(dart)
    pi = {x: ci[z[x]] for x in r}
    dr = {x: tuple(a ^ b for a, b in zip(dart[x], dart[y])) for x, y in r.items()}
    succ = {x: di[y] for x, y in r.items()}
    links, spoke = [], []
    for j in levels:
        lo = {x for x in r if bucket[x] <= j}
        hi = set(r) - lo
        b = {x: dart[x][j] ^ centre[z[x]][j] for x in lo}
        spoke.append(b)
        edges = (
            list(alpha.items()) + [(x, psi[x]) for x in hi] + [(x, x ^ 1) for x in lo]
        )
        p = joins(r, edges)
        repairs = []
        for x in sorted(hi):
            if p[x] != p[x ^ 1]:
                repairs.append((x, x ^ 1))
                p = joins(r, edges + repairs)
        assert len(repairs) <= len({abs(z[x]) for x in hi})
        links.append(
            [
                (x, y, dart[x][j] ^ dart[y][j])
                for x, y in list(alpha.items()) + [(x, psi[x]) for x in hi] + repairs
            ]
            + [(x, x ^ 1, b[x] ^ b[x ^ 1]) for x in lo]
        )
    result, steps = decode(
        list(r), psi, alpha, bucket, pi, di, succ, dr, links, spoke, rng
    )
    assert result == r
    return steps, sum(pi.values()) + sum(di.values())


def decode(darts, psi, alpha, bucket, pi, di, succ, dr, links, spoke, rng):
    abstract = list(alpha.items()) + [(x, x ^ 1) for x in darts]
    steps = 0
    while True:
        part = joins(darts, abstract)
        tables = [offsets(darts, e) for e in links]
        assert all(
            part[x] != part[y] or all(root[x] == root[y] for root, d in tables)
            for x, y in combinations(darts, 2)
        )
        if len(set(part.values())) == 1:
            addr = {x: tuple(d[x] for root, d in tables) for x in darts}
            lookup = {(addr[x], di[x]): x for x in darts}
            assert len(lookup) == len(darts)
            return {
                x: lookup[tuple(a ^ b for a, b in zip(addr[x], dr[x])), succ[x]]
                for x in darts
            }, steps
        options = []
        for x, y in combinations(darts, 2):
            if part[x] != part[y] or part[psi[x]] == part[psi[y]]:
                continue
            if (bucket[x], pi[x]) != (bucket[y], pi[y]):
                continue
            if all(
                d[x] ^ d[y] == b[x] ^ b[y]
                for j, ((root, d), b) in enumerate(zip(tables, spoke))
                if j >= bucket[x]
            ):
                options.append((x, y))
        x, y = rng.choice(options)
        u, v = psi[x], psi[y]
        abstract.append((u, v))
        for j, b in enumerate(spoke):
            if j >= bucket[x]:
                links[j].append((u, v, b[u] ^ b[v]))
        steps += 1


def main():
    rng = Random(9835)
    examples = [
        (s, t)
        for t, s in roots()
        if complete(s, t) and len(rows(mul(s, t))) == 1 + len(rows(t))
    ]
    for ds in [[4, 1, 2], [2, 5, 3, 9], [1, 3, 6, 2, 4, 12]]:
        examples.append(long_orders(ds))
    total = steps = collisions = 0
    for s, t in examples:
        data = encode(s, t, rng)
        for bits in (0, 1, 6):
            a, b = check(data, bits, rng)
            total += 1
            steps += a
            collisions += b
    assert steps and collisions
    print(total, "reconstructions,", steps, "folds,", collisions, "index sum")


if __name__ == "__main__":
    main()
