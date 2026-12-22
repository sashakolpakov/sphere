"""Check the bounded-degree projection on original flag actions.

Run using python3 -B worklogs/verify_walk_any_degree.py.
"""

from collections import Counter, defaultdict
from random import Random

from verify_flag_hierarchy import action, bits, blocks, count, mul, pairs, rank


def inverse(p):
    t = [-1] * len(p)
    for i, j in enumerate(p):
        t[j] = i
    return t


def null(cols):
    """Basis for kernel of a binary matrix supplied by columns."""
    pivots = {}
    out = []
    for i, z in enumerate(cols):
        v = 1 << i
        while z:
            h = z.bit_length()
            if h in pivots:
                a, b = pivots[h]
                z ^= a
                v ^= b
            else:
                pivots[h] = z, v
                break
        if not z:
            out.append(v)
    return out


def tour(vertices, edges):
    """Twice per undirected edge counting loops, only on supplied labels."""
    graph = defaultdict(list)
    for i, (x, y) in enumerate(edges):
        graph[vertices[x]].append((i, vertices[y]))
        graph[vertices[y]].append((i, vertices[x]))
    seen = set()

    def dfs(u):
        for i, v in graph[u]:
            if i in seen:
                continue
            seen.add(i)
            yield (u, i, v)
            yield from dfs(v)
            yield (v, i, u)

    walk = list(dfs(vertices[0]))
    assert seen == set(range(len(edges)))
    assert len(walk) == 2 * len(edges)
    assert all(v == walk[(i + 1) % len(walk)][0] for i, (_, _, v) in enumerate(walk))
    return walk


def check(data, stats):
    p, q, c, tree, free, visits, packet_edges = data
    n = len(p) // 12
    a = mul(p, c)
    b = mul(q, c)
    f = mul(p, inverse(q))
    assert mul(a, b) == f
    assert count(blocks(f)) == 4 * n
    vertex = blocks(f)
    packet = blocks(a, b)
    row = blocks(a, c)
    pole = blocks(q)
    e = pairs(p)
    more = [(i, c[i]) for i in sorted(tree)]
    assert len(e) == 6 * n
    assert count(row) == 2 * n
    assert len(more) == count(blocks(p, q)) - 1
    walk = tour(vertex, e + more)
    assert len(walk) <= 20 * n
    names = {}
    for _, i, _ in walk:
        if i < len(e):
            r = row[e[i][0]]
            names.setdefault(r, len(names))
    assert len(names) == 2 * n
    pi = []
    ends = {}
    for x, y in e + more:
        r = names[row[x]]
        assert row[x] == row[y]
        d = tuple(sorted((packet[x], packet[y])))
        assert d == ends.setdefault(r, d)
        pi.append(r)
    assert set(Counter(pi[: len(e)]).values()) == {3}
    for u, i, v in walk:
        assert tuple(sorted((packet[u], packet[v]))) == ends[pi[i]]
    assert list(dict.fromkeys(pi[i] for _, i, _ in walk if i < len(e))) == list(
        range(2 * n)
    )
    z_d = null([bits(ends[i]) for i in range(2 * n)])
    z_g = null([bits((vertex[x], vertex[y])) for x, y in e])
    assert len(z_d) == n + 1 and len(z_g) == 2 * n + count(blocks(p, q))

    def project(z):
        return bits(pi[i] for i in range(len(e)) if z >> i & 1)

    projected = list(map(project, z_g))
    assert rank(projected) == rank(projected + z_d) == n + 1
    gi = {x: i for i, edge in enumerate(e) for x in edge}
    q_cycle = {j: bits(gi[i] for i, h in enumerate(pole) if h == j) for j in set(pole)}
    assert rank(z_g + list(q_cycle.values())) == len(z_g)
    m = {j: project(v) for j, v in q_cycle.items()}
    assert rank(m.values()) == n + 1
    assert all(m[pole[x]] == m[pole[c[x]]] for x in range(len(p)))
    assert rank(m[pole[x]] for x in free) == n + 1
    # Check every row on its native packet and every entry of the matrix on free letters.
    found = []
    for p0, visits0 in zip(packet_edges, visits):
        found.append((tuple(sorted(p0)), bits(visits0)))
    reconstructed = []
    for r, d in ends.items():
        reconstructed.append(
            (tuple(j // 12 for j in d), bits(x for x in free if m[pole[x]] >> r & 1))
        )
    assert sorted(found) == sorted(reconstructed)
    stats.update(
        {
            "multi" if tree else "single": 1,
            "loop": sum(u == v for u, v in ends.values()),
            "parallel": len(ends) - count(ends.values()),
        }
    )


def main():
    rng = Random(75638)
    stats = Counter()
    for n in range(1, 7):
        passed = 0
        for _ in range(12000):
            data = action(n, rng)
            if data:
                check(data, stats)
                passed += 1
                if passed == 15:
                    break
        print(n, passed)
    assert all(stats[x] for x in ["multi", "single", "loop", "parallel"])
    print(stats)


if __name__ == "__main__":
    main()
