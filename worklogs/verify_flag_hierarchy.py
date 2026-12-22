"""Binary rank, hierarchy identities and actual replay on flag actions."""

from collections import Counter
from random import Random


def mul(p, q):
    return [p[i] for i in q]


def orbit(n, edges):
    p = list(range(n))

    def root(i):
        while i != p[i]:
            i = p[i]
        return i

    for i, j in edges:
        p[root(i)] = root(j)
    return [root(i) for i in range(n)]


def blocks(*perms):
    n = len(perms[0])
    return orbit(n, (edge for p in perms for edge in enumerate(p)))


def count(x):
    return len(set(x))


def pairs(c):
    return [(i, j) for i, j in enumerate(c) if i < j]


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            d = v.bit_length()
            if d not in pivots:
                pivots[d] = v
                break
            v ^= pivots[d]
    return len(pivots)


def mask(indices):
    return sum(1 << i for i in indices)


def bits(indices):
    z = 0
    for i in indices:
        z ^= 1 << i
    return z


def packets(n):
    orders = [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)]
    a, b = [], []
    for k in range(n):
        for i, js in enumerate(orders):
            for j in js:
                a.append(12 * k + 3 * i + (js.index(j) + 1) % 3)
                b.append(12 * k + 3 * j + orders[j].index(i))
    assert count(blocks(a, b)) == n
    assert count(blocks(mul(a, b))) == 4 * n
    return a, b


def action(n, rng):
    a, b = packets(n)
    faces = list(range(4 * n))
    rng.shuffle(faces)
    c = [-1] * (12 * n)
    rows = []
    packet_edges = []
    for f, g in zip(faces[::2], faces[1::2]):
        r = rng.randrange(3)
        for j in range(3):
            i, k = 3 * f + j, 3 * g + (r - j) % 3
            c[i], c[k] = k, i
        rows.append([3 * f + j for j in range(3)])
        packet_edges.append((f // 4, g // 4))
    if count(orbit(n, packet_edges)) != 1:
        return None
    p, q = mul(a, c), mul(b, c)
    pole = blocks(q)
    letter = blocks(b, c)
    joint = blocks(p, q)
    assert count(pole) == 2 * count(letter)
    if count(letter) != n + count(joint):
        return None
    letters = list(set(letter))
    rng.shuffle(letters)
    tree = set()
    edges = []
    for i in letters:
        x, y = joint[i], joint[c[i]]
        root = orbit(len(p), edges)
        if root[x] != root[y]:
            edges.append((x, y))
            tree.add(i)
    free = set(letters) - tree
    assert len(free) == n + 1
    visits = [tuple(letter[i] for i in r if letter[i] in free) for r in rows]
    if rank(map(bits, visits)) != n + 1:
        return None
    assert count(blocks(mul(p, q))) == 4 * n
    return p, q, c, tree, free, visits, packet_edges


def random_tree(vertices, rng):
    tree = {}
    while len(vertices) > 1:
        s, t = rng.sample(vertices, 2)
        vertices.remove(s)
        vertices.remove(t)
        tree[s | t] = (s, t)
        vertices.append(s | t)
    return tree


def replay(p, q, known, tree, record):
    # Only P, Q, the initial tree matches, the hierarchy and the record.
    n = len(p)
    pole = blocks(q)
    sets = list(tree) + [frozenset([v]) for v in set(pole)]

    def size(u):
        return sum(v in u for v in pole)

    order = sorted(sets, key=size)
    c, qi = [-1] * n, [-1] * n
    for i, j in enumerate(q):
        qi[j] = i

    def install(i, j):
        if c[i] >= 0:
            assert c[i] == j
            return False
        start, target = i, j
        while c[i] < 0:
            assert c[j] < 0 and i != j
            c[i], c[j] = j, i
            i, j = q[i], qi[j]
        assert (start, target) == (i, j)
        return True

    for i, j in known:
        install(i, j)
    for i, index in record:
        flags = sorted(
            range(n),
            key=lambda j: next(size(u) for u in order if pole[i] in u and pole[j] in u),
        )
        install(i, flags[index - 1])
    while True:
        changed = False
        for i in range(n):
            if c[i] >= 0 and c[p[c[i]]] >= 0:
                changed |= install(p[c[p[c[i]]]], p[i])
        if not changed:
            return c


def verify(data, rng, stats):
    p, q, c, tree_letters, free, rows, packets_ = data
    n = len(p) // 12
    pole = blocks(q)
    hierarchy = random_tree([frozenset([i]) for i in set(pole)], rng)
    leaves = [frozenset([i]) for i in set(pole)]
    allnodes = leaves + list(hierarchy)
    root = allnodes[-1]
    parent = {v: u for u in hierarchy for v in hierarchy[u]}
    sets, end, size, weight, ell = {}, {}, {}, {}, {}
    deps, part = {}, {}

    def z(rowset):
        return count(orbit(n, (e for i, e in enumerate(packets_) if i not in rowset)))

    def kernel(es, rs):
        return len(es) - rank(mask(es) & bits(rows[i]) for i in rs)

    for u in allnodes:
        es = {i for i in free if pole[i] in u and pole[c[i]] in u}
        rs = {i for i, r in enumerate(rows) if r and set(r) <= es}
        sets[u], end[u] = es, rs
        size[u] = sum(i in u for i in pole)
        weight[u] = size[u] ** 2 + size[u].bit_length()
        ell[u] = kernel(es, rs)
        deps[u] = len(rs) - rank(bits(rows[i]) for i in rs)
        assert deps[u] == z(rs) - 1
        part[u] = {
            sum(1 << j for j in es if mask0 >> j & 1)
            for mask0 in (
                mask(i for j, i in enumerate(sorted(es)) if subset >> j & 1)
                for subset in range(1 << len(es))
            )
            if all((mask0 & bits(rows[i])).bit_count() % 2 == 0 for i in rs)
        }
        assert len(part[u]) == 1 << ell[u]
    assert ell[root] == 0
    assert all(ell[v] == 0 for v in leaves)

    sources = []
    lhs = rhs = upper = 0
    for u, (s, t) in hierarchy.items():
        new = sets[u] - sets[s] - sets[t]
        rs = end[u] - end[s] - end[t]
        x = {i: [j for j in rows[i] if j in new] for i in rs}
        b = Counter(map(len, x.values()))
        for j in range(4):
            stats[f"type{j}"] += b[j]
        cut = sum(
            (pole[i] in s and pole[j] in t) or (pole[j] in s and pole[i] in t)
            for i, j in pairs(p)
        )
        assert b[0] + b[3] <= cut
        if not tree_letters:
            assert b[0] + b[1] + b[3] <= cut
        names = sorted(new)
        index = {v: i + 1 for i, v in enumerate(names)}
        graph = [
            (index[r[0]], index[r[1]] if len(r) == 2 else 0)
            for r in x.values()
            if len(r) in {1, 2}
        ]
        comp = orbit(len(new) + 1, graph)
        p0 = count(comp) - 1
        mu = len(graph) - len(new) + p0
        for v in set(comp) - {comp[0]}:
            i = names[comp.index(v) - 1]
            if rng.randrange(2):
                i = c[i]
            sources.append(i)
        old = mask(sets[s] | sets[t])
        im = {i & old for i in part[u]}
        assert im <= {a | b0 for a in part[s] for b0 in part[t]}
        h = ell[s] + ell[t] - (len(im).bit_length() - 1)
        k = sum(not (i & old) for i in part[u]).bit_length() - 1
        assert k == kernel(new, rs)
        d = p0 - k
        z0 = deps[u] - deps[s] - deps[t]
        exempt = {i for i in rs if len(x[i]) in {0, 3}}
        a = z(end[u] - exempt) - z(end[s]) - z(end[t]) + 1
        assert 0 <= a <= mu and 0 <= z0 - a <= b[0] + b[3]
        assert 0 <= d <= b[3]
        assert h + d == mu + b[0] + b[3] - z0
        assert p0 == ell[u] - ell[s] - ell[t] + h + d
        lhs += weight[u] * p0
        rhs += weight[u] * (mu + b[0] + b[3] - z0)
        upper += weight[u] * (mu - a + cut)
        stats.update({"mu": mu, "a": a, "h": h, "d": d, "p": p0, "ell": ell[u]})
    assert lhs == rhs - sum(
        (weight[parent[u]] - weight[u]) * ell[u] for u in allnodes if u != root
    )
    assert lhs <= upper
    relative = []
    for i in sorted(sources):

        def dist(j, i=i):
            return min(size[u] for u in allnodes if pole[i] in u and pole[j] in u)

        address = 1 + sum((dist(j), j) < (dist(c[i]), c[i]) for j in range(len(p)))
        assert address <= dist(c[i])
        relative.append((i, address))
    matches = [(i, c[i]) for i in tree_letters]
    assert replay(p, q, matches, hierarchy, relative) == c
    stats["multiple" if tree_letters else "single"] += 1
    stats["empty rows"] += sum(not r for r in rows)


def main():
    rng = Random(310391)
    stats = Counter()
    for n in range(1, 6):
        got = 0
        for _ in range(30000):
            data = action(n, rng)
            if data:
                for _ in range(5):
                    verify(data, rng, stats)
                got += 1
                if got == 25:
                    break
        print(n, got)
    print(stats)
    assert all(
        stats[v]
        for v in [
            "mu",
            "h",
            "a",
            "d",
            "p",
            "ell",
            "single",
            "multiple",
            "type0",
            "type1",
            "type2",
            "type3",
        ]
    )


if __name__ == "__main__":
    main()
