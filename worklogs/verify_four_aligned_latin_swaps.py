"""Exercise the four aligned swaps on the twisted tables with S_7 labels."""

from collections import defaultdict
from random import Random

from verify_twisted_latin_layers import cycles, minus, tables

ONE = tuple(range(7))


def mul(*args):
    value = ONE
    for p in args:
        value = tuple(p[i] for i in value)
    return value


def inv(p):
    a = list(ONE)
    for i, j in enumerate(p):
        a[j] = i
    return tuple(a)


def sign_class(x):
    return min(x, minus(x))


def check_open_pair(cells, z, w, r, d, rng):
    # Use an unaligned P. Each K and each M matching on W=w has
    # one fixed point, so this one-letter assignment closes.
    generator = (1, 2, 0, 3, 4, 5, 6)
    p = {(u, v): (ONE if u == v else generator) for u, v in cells}

    def solve(equations):
        graph = defaultdict(list)
        for x, y, g in equations:
            graph[x].append((y, g))
            graph[y].append((x, inv(g)))
        out = {}
        for node in graph:
            if node in out:
                continue
            out[node] = tuple(rng.sample(ONE, len(ONE)))
            stack = [node]
            while stack:
                x = stack.pop()
                for y, g in graph[x]:
                    value = mul(inv(g), out[x])
                    if y in out:
                        assert out[y] == value
                    else:
                        out[y] = value
                        stack.append(y)
        return out

    cf = solve(
        ((0, u, t), (1, v, t), p[u, v]) for u, v in cells for t in (w[u, v], w[r[u, v]])
    )
    c = {(i, j): cf[0, i, j] for i, j in cells}
    f = {(i, j): cf[1, i, j] for i, j in cells}
    q = {
        (u, minus(v)): mul(c[u, w[u, v]], inv(c[minus(v), minus(w[u, v])]))
        for u, v in cells
    }
    a = solve(
        ((u, z[u, v]), (minus(y), z[u, v]), q[u, minus(y)])
        for u, v in cells
        for y in (v, d[u, v][1])
    )
    b = {(v, z[u, v]): mul(inv(p[u, v]), a[u, z[u, v]]) for u, v in cells}

    for u, v in cells:
        for i, j in ((u, v), d[u, v]):
            t = w[u, j]
            h = z[u, v]
            assert p[u, v] == mul(c[u, t], inv(f[v, t]))
            assert p[u, v] == mul(a[u, h], inv(b[v, h]))
            assert inv(p[minus(j), minus(i)]) == mul(
                f[minus(i), minus(t)], inv(c[minus(j), minus(t)])
            )
            assert inv(p[minus(j), minus(i)]) == mul(
                b[minus(i), h], inv(a[minus(j), h])
            )
            assert mul(a[u, h], inv(a[minus(j), h])) == mul(
                c[u, t], inv(c[minus(j), minus(t)])
            )
            assert mul(b[minus(i), h], inv(b[v, h])) == mul(
                f[minus(i), minus(t)], inv(f[v, t])
            )


def check(depth):
    names, cells, z, w, r, _col, d = tables(depth)
    n = len(names)
    zero = names[0]
    rng = Random(7125)

    # The two four-element orbits can have fixed points.
    ends = {}
    edges = [{}, {}]
    for s in cells:
        for kind, t in enumerate((s, d[s])):
            h = minus(t[0]), minus(t[1])
            key = kind, min(s, s[::-1], h, h[::-1])
            edges[kind][s] = key
            pair = sign_class(z[s]), sign_class(w[r[s] if kind else s])
            assert ends.setdefault(key, pair) == pair
    m, mp = edges
    assert len(ends) == (n + 1) ** 2 // 2
    assert all(len(set(a.values())) == (n + 1) ** 2 // 4 for a in edges)

    rows = {c[0][0]: c for c in cycles(r)}
    assert len(rows) == n
    words = {}
    incidence = defaultdict(list)
    for u, row in rows.items():
        words[u] = [(mp[s], m[r[s]]) for s in row]
        for positive, negative in words[u]:
            for key in (positive, negative):
                if ends[key][0] == zero:
                    incidence[key].append(u)
    tree = defaultdict(list)
    for key, hits in incidence.items():
        if len(hits) == 2:
            u, v = hits
            assert u != v
            tree[u].append((v, key))
            tree[v].append((u, key))
        else:
            assert len(hits) == 1
    assert sum(map(len, tree.values())) == 2 * n - 2
    pivots = {zero: m[zero, zero]}
    order = [zero]
    for u in order:
        for v, key in tree[u]:
            if v not in pivots:
                pivots[v] = key
                order.append(v)
    assert len(set(pivots.values())) == n

    # Pin a spanning tree of the remaining graph.
    free = 0
    parent = {}

    def root(node):
        while node in parent:
            node = parent[node]
        return node

    labels = {}
    for key in sorted(set(ends) - set(pivots.values())):
        i, j = ends[key]
        a, b = root((0, i)), root((1, j))
        if a != b:
            parent[a] = b
            labels[key] = ONE
        else:
            free += 1
            labels[key] = tuple(rng.sample(ONE, len(ONE)))
    assert len(parent) == n and free == (n - 1) ** 2 // 2

    for u in reversed(order):
        key = pivots[u]
        letters = [e for pair in words[u] for e in pair]
        i = letters.index(key)
        assert letters.count(key) == 1 and key not in labels
        rest = ONE
        for j in list(range(i + 1, len(letters))) + list(range(i)):
            value = labels[letters[j]]
            rest = mul(rest, inv(value) if j % 2 else value)
        labels[key] = rest if i % 2 else inv(rest)

    a, c = {}, {}
    for u, row in rows.items():
        value = ONE
        for s in row:
            a[u, z[s]] = value
            c[u, w[s]] = mul(value, labels[m[s]])
            value = mul(value, labels[mp[s]], inv(labels[m[r[s]]]))
        assert value == ONE
    assert len(a) == len(c) == n**2

    # Use the original (unsigned) A and B names at both ends.
    def edge(side, bit, x, k, t):
        signed = minus(x) if bit else x
        opposite = bit if k else bit ^ side
        return (c if k else a)[signed, minus(t) if opposite else t]

    ab = {}
    sectors = defaultdict(dict)
    for kind in (0, 1):
        for s in cells:
            u, v = s
            p, q = d[s] if kind else s
            block = z[s], w[r[s] if kind else s]
            for i, x in enumerate((u, p)):
                for j, y in enumerate((v, q)):
                    for k, t in enumerate(block):
                        left, right = edge(0, i, x, k, t), edge(1, j, y, k, t)
                        value = mul(left, inv(right))
                        assert ab.setdefault((i, j, x, y), value) == value
                        if i ^ j ^ k:
                            signed = minus(x) if i else x, minus(y) if j else y
                            if signed[0] == signed[1]:
                                assert value == ONE
                            sectors[kind, i, j][signed] = (t, inv(left), inv(right))
    assert len(ab) == 4 * n**2 and len(sectors) == 8
    for sector in sectors.values():
        assert len(sector) == n**2
        for s, (t, left, right) in sector.items():
            assert sector[s[::-1]] == (t, right, left)
    check_open_pair(cells, z, w, r, d, rng)
    print(f"n={n}, row pivots={len(pivots)}, free rank={free}, blocks={2 * n * n}")


if __name__ == "__main__":
    for level in (0, 1):
        check(level)
