"""Two subsequences of the current path and the imprimitive six-return action."""

from collections import Counter
from itertools import pairwise
from random import Random

from verify_live_factor_mother import build
from verify_one_walk_free_group import inverse, mul


def splits(nodes, initial, changes):
    direction = dict(initial)
    at = {v: v for v in nodes}

    def path(v):
        result = []
        while v in nodes:
            result.append((at[v], direction[v]))
            v = 2 * v + direction[v]
        return result

    parked = {v: path(2 * v + 1 - direction[v]) for v in nodes}
    out = list(parked.values())
    p = path(1)
    for g, k in enumerate(changes, max(nodes) + 1):
        u = 1
        for _ in range(k):
            u = 2 * u + direction[u]
        assert u in nodes
        suffix = p[k + 1 :]
        out.append(suffix)
        p = p[:k] + [(g, 1 - direction[u])] + parked[u]
        parked[u] = suffix
        at[u] = g
        direction[u] ^= 1
        assert p == path(1)
    return out


def forest(nodes, initial, changes):
    name = [*nodes, *range(max(nodes) + 1, max(nodes) + 1 + len(changes))]
    edges = Counter()
    for p in splits(nodes, initial, changes):
        for side in [0, 1]:
            w = [i for i, b in p if b == side]
            edges.update(pairwise(w if side else w[::-1]))
    assert len(edges) <= len(nodes) + 3 * len(changes)
    root = {v: v for i in name for v in (i, -i)}
    component = {i: i for i in name}
    omitted = 0
    for (u, v), cost in edges.most_common():
        if component[u] == component[v]:
            omitted += cost
            continue
        x, y = component[u], component[v]
        component = {j: x if z == y else z for j, z in component.items()}
        x, y = root[u], root[-v]
        root = {j: x if z == y else z for j, z in root.items()}
    pins = {root[-i] for i in set(component.values())}
    rank = {i: [j] for j, i in enumerate(sorted(set(root.values()) - pins), 1)}
    assert len(rank) == len(name)
    return {
        i: mul(inverse(rank.get(root[-i], [])), rank.get(root[i], [])) for i in name
    }, omitted


def verify(nodes, initial, changes, letters, action=False):
    n = len(letters)
    direction = dict(initial)
    at = {v: v for v in nodes}

    def path(v):
        R, L = [], []
        while v in nodes:
            g = letters[at[v]]
            if direction[v]:
                R = mul(R, g)
            else:
                L = mul(g, L)
            v = 2 * v + direction[v]
        return R, L

    def label(i, R, L):
        return mul(inverse(R), letters[i], inverse(L))

    z = {}
    charges = sum(map(len, letters.values()))
    for v in sorted(nodes, reverse=True):
        R, L = path(2 * v + 1 - direction[v])
        charges += len(R) + len(L)
        z[v] = label(v, R, L)

    def read(row):
        return mul(*(z[i] for i in row))

    def leaves(v):
        if v not in nodes:
            return [], 0
        a, i = leaves(2 * v)
        b, j = leaves(2 * v + 1)
        if direction[v]:
            a.insert(i, at[v])
            pos = len(a) + j
        else:
            b.insert(j, at[v])
            pos = i
        row = a + b
        assert (read(row[:pos]), read(row[pos:])) == path(v)
        return row, pos

    live, c = leaves(1)
    order = {v: i + 1 for i, v in enumerate(live)}
    trace = [(order[v], j) for j, v in enumerate(live)]
    motion = 0
    for i, k in enumerate(changes, max(nodes) + 1):
        v = 1
        for _ in range(k):
            v = 2 * v + direction[v]
        R, L = path(2 * v + direction[v])
        charges += len(R) + len(L)
        z[i] = label(i, R, L)
        order[i] = len(order) + 1
        trace.append((order[i], c))
        live.insert(c, i)
        j = live.index(at[v])
        trace.append((-order[at[v]], j))
        ra, _ = path(2 * v)
        rb, _ = path(2 * v + 1)
        g = letters[at[v] if direction[v] else i]
        step = mul(inverse(ra), g, rb)
        assert read(live[min(c, j) : max(c, j)]) == step
        motion += len(step)
        live.pop(j)
        c = j
        direction[v] ^= 1
        at[v] = i
        assert (live, c) == leaves(1)
    trace.extend((-order[v], 0) for v in live)
    inventory = sum(map(len, z.values()))
    assert inventory <= charges and motion <= 2 * charges
    basis = {order[i]: w for i, w in z.items()}
    if action:
        build(trace, basis, actual=n <= 4)
    return charges


def main():
    rng = Random(3961)
    for nodes in ({1}, {1, 2}, {1, 2, 3}, {1, 2, 4, 5, 10, 20, 21}, set(range(1, 32))):
        for s in (0, 1, 4, 37):
            initial = {v: rng.randrange(2) for v in nodes}
            d = dict(initial)
            changes = []
            for _ in range(s):
                p = []
                v = 1
                while v in nodes:
                    p.append(v)
                    v = 2 * v + d[v]
                k = rng.randrange(len(p))
                d[p[k]] ^= 1
                changes.append(k)
            letters, m = forest(nodes, initial, changes)
            n = len(letters)
            price = verify(nodes, initial, changes, letters, action=n < 10)
            assert price <= 6 * n + 2 * m
            if n > 1:
                for _ in range(n):
                    x, y = rng.sample(list(letters), 2)
                    letters[x] = mul(letters[x], inverse(letters[y]))
                verify(nodes, initial, changes, letters, action=n <= 3)
    print(
        "Path exchanges, free coordinates, costs, forest rank and six-return actions verified."
    )


if __name__ == "__main__":
    main()
