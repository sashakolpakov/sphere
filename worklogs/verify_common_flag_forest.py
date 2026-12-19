"""Construct and check common forests of rank-flag permutations."""

from collections import defaultdict
from itertools import combinations

from verify_flag_origami_realization import decode_triangulation, flag_matchings, regina
from verify_universal_order_three_pin import (
    components,
    count,
    cycles,
    iv,
    mul,
    prefix,
    test_pair,
)


def graph(chosen, projection):
    adj = defaultdict(list)
    for e in chosen:
        x, y = e[projection]
        adj[x].append((y, e))
        adj[y].append((x, e))
    return adj


def path(adj, x, y):
    queue = [x]
    paths = {x: []}
    for v in queue:
        if v == y:
            return paths[v]
        for w, e in adj[v]:
            if w not in paths:
                paths[w] = [*paths[v], e]
                queue.append(w)
    return None


def intersect(edges, size):
    """Augment two graphic independent sets using shortest exchange paths."""
    chosen = set()
    while len(chosen) < size:
        left, right = (graph(chosen, k) for k in (1, 2))
        exchange = defaultdict(list)
        queue = []
        for e in edges:
            if e in chosen:
                continue
            p = path(left, *e[1])
            if p is None:
                queue.append(e)
            else:
                for f in p:
                    exchange[f].append(e)
        previous = dict.fromkeys(queue)
        for e in queue:
            neighbours = exchange[e] if e in chosen else path(right, *e[2])
            if neighbours is None:
                while e is not None:
                    chosen.symmetric_difference_update([e])
                    e = previous[e]
                break
            for f in neighbours:
                if f not in previous:
                    previous[f] = e
                    queue.append(f)
        else:
            raise AssertionError("No simultaneous basis")
    return chosen


def inside(row, k, labels):
    """Return noncrossing chords, adding k independent edges in both partitions."""
    row = list(row)
    answer = []
    for _ in range(k):
        n = len(row)

        def distinct(i, j):
            return all(p[i] != p[j] for p in labels)

        size, start = min(
            (d, i)
            for d in range(1, n)
            for i in range(n)
            if distinct(row[i], row[(i + d) % n])
        )
        row = row[start:] + row[:start]
        a, b = row[0], row[size]
        answer.append((a, b))
        for p in labels:
            assert all(p[j] in (p[a], p[b]) for j in row[1:size])
            old = p[b]
            for j in row:
                if p[j] == old:
                    p[j] = p[a]
        row = [a] + row[size + 1 :]
    return answer


def common(rows, vertices):
    n = len(rows[0])
    parts = [components(p) for p in rows]
    lists = {}

    def edge(t, i, j):
        k = t[0]
        return t, (i, j), (k * n + parts[k][i], k * n + parts[k][j])

    for k, p in enumerate(rows):
        for j, word in enumerate(cycles(mul(iv(p), rows[k - 1]))):
            lists[k, j] = word
    edges = [edge(t, i, j) for t, row in lists.items() for i, j in combinations(row, 2)]
    forest = intersect(edges, n - vertices)
    out = [list(range(n)) for _ in rows]
    for t, row in lists.items():
        selected = {e for e in forest if e[0] == t}
        if not selected:
            continue
        forest.difference_update(selected)
        labels = []
        for h in (1, 2):
            adj = graph(forest, h)
            p = {}
            for i in row:
                p[i] = next(
                    (p[j] for j in p if path(adj, *edge(t, i, j)[h]) is not None), i
                )
            labels.append(p)

        new = set()
        for i, j in inside(row, len(selected), labels):
            e = edge(t, i, j)
            for h in (1, 2):
                assert path(graph(forest, h), *e[h]) is None
            forest.add(e)
            new.add(e)
        adj = graph(new, 1)
        for h, i in enumerate(row):
            out[t[0]][i] = next(
                j for j in row[h + 1 :] + row[: h + 1] if path(adj, i, j) is not None
            )
    result = tuple(map(tuple, out))
    assert count(mul(mul(result[0], result[1]), result[2])) == vertices
    assert len(set(components(*result))) == vertices
    assert sum(n - count(p) for p in result) == n - vertices
    return result


def verify(rows, trees):
    for k, p in enumerate(rows):
        q = rows[k - 1]
        o = test_pair(p, q)
        l = mul(p, trees[k])
        assert components(l) == components(p, q) and count(l) == o
        assert prefix(trees[k], mul(iv(p), q)) and prefix(p, l) and prefix(q, l)


def connect(rows, trees):
    result = list(rows)
    verify(result, trees)
    for k in range(3):
        while len(set(d := components(result[k], result[k - 1]))) > 1:
            j = (k + 1) % 3
            u = mul(result[k], iv(mul(result[j], trees[j])))
            a = next(i for i, x in enumerate(u) if d[i] != d[x])
            b = u[a]
            t = list(range(len(u)))
            t[a], t[b] = b, a
            result[k] = mul(t, result[k])
            verify(result, trees)
    assert all(prefix(p, q) for p, q in zip(rows, result))
    assert all(test_pair(x, y) == 1 for x, y in combinations(result, 2))
    return result


def parallel(rows):
    n = len(rows[0])
    return tuple(i + k * n for k, row in enumerate(rows) for i in row)


def check_blocks(rows, trees, vertices):
    from verify_paired_path_differences import block_maps

    v, x = parallel(rows), parallel(trees)
    n, h = len(rows[0]), len(x)
    phi = tuple((i + n) % h for i in range(h))
    a, b, c = block_maps(x, iv(v), iv(phi))
    assert len(set(components(x, phi))) == vertices
    assert count(x) + count(phi) == h + vertices
    assert len(set(components(a, b, c))) == 1
    for p, q in combinations((a, b, c), 2):
        test_pair(p, q)
    assert test_pair(b, c) == vertices
    j = mul(a, iv(b))
    z = mul(j, mul(a, j))[:h]
    r = mul(j, c)[:h]
    assert iv(z) == v and mul(z, r) == iv(phi) and mul(b, b)[:h] == x
    assert all(j[i] == i + h for i in range(h))
    assert all(c[c[i]] == i and c[i] >= h for i in range(h))
    d, u = components(b), components(a)
    for i in range(h):
        assert d[c[phi[i]]] == d[i]
        assert u[c[phi[i]]] == h + components(v)[i]


def main():
    ex = regina.Example3
    for tri in (ex.threeSphere(), ex.lens(5, 2), ex.simplicialSphere()):
        rows = flag_matchings(tri)
        vertices = tri.countVertices()
        trees = common(rows, vertices)
        check_blocks(rows, trees, vertices)
        final = connect(rows, trees)
        assert decode_triangulation(rows).isoSig() == tri.isoSig()
        print(
            "Verified",
            len(rows[0]),
            "sites,",
            vertices,
            "trees, joined counts",
            list(map(count, final)),
        )


if __name__ == "__main__":
    main()
