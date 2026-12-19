"""Check propagation on moved B-pairs in a fixed cubic extension problem."""

from itertools import product

from verify_six_occurrences import binary_rank
from verify_three_block_twisted_square import word_group
from verify_visible_component_pins import cycles, inverse, orbit_labels
from verify_visible_component_pins import product as mul


def components(sites, edges):
    adj = {i: set() for i in sites}
    for _, i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    seen = set()
    parts = []
    for i in sorted(sites):
        if i in seen:
            continue
        reached = {i}
        todo = [i]
        while todo:
            j = todo.pop()
            todo.extend(adj[j] - reached)
            reached.update(adj[j])
        parts.append(sorted(reached))
        seen.update(reached)
    return parts


def image(edges, f):
    return {(j, f[a], f[b]) if j else (0, *sorted((f[a], f[b]))) for j, a, b in edges}


def recover(parts, g0, other, c):
    arrows = {}
    for side, edges in enumerate((g0, other)):
        for kind, x, y in edges:
            for u, v, j in ((x, y, kind), (y, x, -kind)):
                key = (u, side, j)
                assert key not in arrows or arrows[key] == v
                arrows[key] = v
    loc = {v: i for i, part in enumerate(parts) for v in part}
    tau = [loc[c[part[0]]] for part in parts]
    positions = [parts[tau[i]].index(c[part[0]]) for i, part in enumerate(parts)]
    out = {}
    for i, part in enumerate(parts):
        assert tau[tau[i]] == i
        start = part[0]
        out[start] = parts[tau[i]][positions[i]]
        todo = [start]
        while todo:
            u = todo.pop()
            for s, j in product(range(2), (-1, 0, 1)):
                if (u, s, j) not in arrows:
                    continue
                v = arrows[u, s, j]
                f = arrows[out[u], 1 - s, j]
                if v not in out:
                    out[v] = f
                    todo.append(v)
                assert out[v] == f
        assert all(out[x] == c[x] for x in part)


def check(b, c, y, z):
    n = len(b)
    assert all((i == b[i]) == (i == c[i]) for i in range(n))
    iz = inverse(z)
    for u in (b, c):
        assert mul(z, mul(u, iz)) == mul(u, mul(y, u))
    h = mul(b, c)
    t = mul(z, mul(b, iz))
    r = mul(b, mul(z, b))
    beta = mul(t, mul(inverse(h), t))
    gamma = mul(z, mul(h, iz))
    assert gamma == mul(beta, h)
    moved = {i for i in range(n) if i != h[i]}
    pairs = [i for i in range(n) if i < b[i]]
    cols = {x: j for j, i in enumerate(pairs) for x in (i, b[i])}
    rows = []
    g = set()
    g0 = set()
    active = set()
    triples = 0
    for i, j in enumerate(t):
        if j <= i:
            continue
        terms = [i, j, iz[i]]
        row = [0] * len(pairs)
        for x in terms:
            if x in cols:
                row[cols[x]] ^= 1
        rows.append(row)
        hit = [x for x in terms if x in moved]
        assert len(hit) != 1
        edges = {(0, i, j), (1, iz[i], b[j]), (1, iz[j], b[i])}
        edges = {(a, u, v) for a, u, v in edges if u in moved and v in moved}
        assert len(edges) == len(hit) * (len(hit) - 1) // 2
        g.update(edges)
        if len(hit) == 3:
            triples += 1
        if len(hit) == 2:
            g0.update(edges)
            active.add((0, cols[hit[0]], cols[hit[1]]))
    assert binary_rank(rows) == len(pairs)
    assert g == {(0, i, t[i]) for i in moved if i < t[i] and t[i] in moved} | {
        (1, i, r[i]) for i in moved if r[i] in moved
    }
    target = image(g0, h)
    assert target <= g and len(g - target) == 3 * triples
    count = len(components({cols[i] for i in moved}, active))
    assert count <= triples
    assert len(components(moved, g0 | image(g0, b))) <= 2 * count
    other = image(target, b)
    assert image(other, c) == g0
    parts = components(moved, g0 | other)
    assert len(parts) <= 2 * count + 3 * triples
    recover(parts, g0, other, c)
    union = moved | {t[i] for i in moved} | {z[i] for i in moved}
    labels, _ = orbit_labels(h, beta)
    o = len({labels[i] for i in union})
    e = sum(len(f) > 1 for f in cycles(h)) // 2
    genus = triples + o - 3 * e
    assert genus >= 0 and 2 * genus == 3 * (len(moved) - 2 * e) - 2 * len(union) + 2 * o
    return triples, e, genus, len(parts)


def bank_chart(bits):
    # Two banks over independent eight-letter solutions.
    p = (1, 5, 7, 0, 2, 6, 4, 3)
    q = (1, 2, 4, 7, 3, 6, 0, 5)

    def join(arrays):
        return tuple(8 * t + j for t, a in enumerate(arrays) for j in a)

    x = join([p if flag else q for flag in bits])
    y = join([(1, 3, 4, 0, 2, 6, 7, 5)] * len(bits))
    z = join([(2, 1, 0, 3, 5, 4, 6, 7)] * len(bits))
    n = len(x)
    switch = list(range(n))
    for i in range(0, n - 8, 8):
        switch[i + 5], switch[i + 8] = i + 8, i + 5
    y = mul(y, mul(x, mul(switch, inverse(x))))
    z = mul(switch, z)

    def second(u):
        return tuple(n + i for i in u)

    b = second(x) + inverse(x)
    flip = second(range(n)) + tuple(range(n))
    rotation = inverse(z) + second(y)
    assert word_group(2 * n, mul(b, rotation), rotation).countGenerators() == 0
    return b, flip, rotation


def test_linear(bits):
    from verify_ternary_symmetric_fibres import group, perm, r, s, t

    mask = group([(r, [0] * 6), (s, [1, 1, 0, 0, 0, 0])])
    assert len(mask) == 96 and (t, (1,) * 6) in mask
    n = 15 * len(bits)
    y0 = perm(15, (0, 7), (1, 8), (2, 14), (3, 10), (4, 11), (5, 12), (6, 13))
    z0 = perm(15, (0, 1, 14), (2, 3), (7, 9, 8, 11, 12), (10, 13))
    b0 = perm(15, (0, 9), (1, 11), (2, 12), (3, 13), (4, 8), (5, 10), (6, 7))
    b1 = perm(15, (0, 9), (1, 10), (2, 13), (3, 8), (4, 12), (5, 7), (6, 11))

    def combine(u, v):
        return tuple(
            15 * i + j for i, w in enumerate(bits) for j in (v if w else u)
        ) + (n, n + 1)

    y = combine(y0, y0)
    z = mul(combine(z0, z0), perm(n + 2, tuple(range(14, n, 15)) + (n, n + 1)))
    b = combine(b0, b0)
    c = combine(b0, b1)
    ident = tuple(range(n + 2))
    assert orbit_labels(y, z)[1] == 1
    assert sum(len(cycles(p)) for p in (y, z, mul(y, z))) == n + 4
    assert word_group(n + 2, mul(c, z), z).countGenerators() == 0
    assert mul(mul(b, c), mul(mul(b, c), mul(b, c))) == ident
    j = sum(bits)
    assert check(b, c, y, z)[:3] == (4 * j, 2 * j, 2 * j)
    u = next(cycle for cycle in cycles(z) if n in cycle)
    u = perm(n + 2, u)
    v = mul(y, mul(u, y))
    comm = mul(mul(u, v), inverse(mul(v, u)))
    assert comm == perm(n + 2, (n, n + 1), (u[n + 1], v[n + 1]))
    u3 = mul(mul(u, u), u)
    alt = mul(mul(u3, comm), inverse(u3))
    assert sum(i != a for i, a in enumerate(mul(mul(comm, alt), mul(comm, alt)))) == 3


if __name__ == "__main__":
    for flags in product((0, 1), repeat=3):
        test_linear(flags)
    test_linear([1] * 13)
    print(
        "Verified the signed quotient and linear comparison defect on 3 and 13 copies."
    )
    for size in [1, 3]:
        charts = [bank_chart(bits) for bits in product((0, 1), repeat=size)]
        assert len({(y, z) for _, y, z in charts}) == 1
        cases = {check(b, c, y, z) for b, y, z in charts for c, _, _ in charts}
        print(size, sorted(cases))
