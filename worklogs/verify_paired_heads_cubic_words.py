"""Trace the head switches and the cubic graph inverse in the free mother."""

from random import Random

from verify_all_commuting_registers import based, invariants
from verify_coarsening_square_root import check_redundancy
from verify_fixed_noncrossing_mother import eliminate
from verify_shift_four_plane_pairs import count, cycles, rank
from verify_square_roots_one_return import RETURNS, sample
from verify_uniform_eight_cycle import mul, perm, transitive


def wheel(m):
    root = list(range(m))
    verts = [[m + i, 2 * m + i, 3 * m + (i - 1) % m] for i in root]
    edges = [(i, m + i) for i in root] + [(2 * m + i, 3 * m + i) for i in root]
    return [root[::-1]] + verts, edges


def switch(vertices, edges, pairs):
    n = 2 * len(edges)
    j = perm(n, *vertices)
    a = perm(n, *edges)
    new = []
    z = [0] * n
    for h, (x, y) in enumerate(pairs, 1):
        r, t = edges[x]
        v, w = edges[y]
        new.extend([(r, w), (v, t)])
        z[r] = z[v] = h
        z[t] = z[w] = -h
    b = perm(n, *new)
    assert transitive(j, a)
    assert count(mul(j, a)) + len(vertices) == n // 2 + 2
    assert mul(a, b) == mul(b, a)
    rows = [[z[i] for i in vs] for vs in vertices]
    return j, a, b, rows


def cubic_graph(vertices, edges, pairs):
    m = len(pairs)
    assert m >= 3 and len(vertices) == m + 1 and len(edges) == 2 * m
    # Path vertices 0,...,m-3, then m ordinary vertices and 2m subdivisions.
    groups = (
        [vertices[0]]
        if m == 3
        else [vertices[0][:2]] + [[i] for i in vertices[0][2:-2]] + [vertices[0][-2:]]
    )
    where = {s: i for i, g in enumerate(groups + vertices[1:]) for s in g}
    off = 2 * m - 2
    lines = [(i, i + 1) for i in range(m - 3)]
    lines.extend((where[s], off + i) for i, e in enumerate(edges) for s in e)
    lines.extend((off + x, off + y) for x, y in pairs)
    assert len(lines) == 6 * m - 3
    deg = [0] * (4 * m - 2)
    for i, k in lines:
        deg[i] += 1
        deg[k] += 1
    assert set(deg) == {3}
    # Undo using the listed roles and the original cyclic orders.
    backpairs = [(i - off, k - off) for i, k in lines if i >= off]
    ends = {i: [] for i in range(off)}
    for i, k in lines:
        if i < off <= k:
            ends[i].append(k - off)
    back = [h for i in range(m - 2) for h in ends[i]]
    lookup = {s: j for j, e in enumerate(edges) for s in e}
    assert sorted(back) == sorted(lookup[s] for s in vertices[0])
    assert backpairs == pairs
    for i, c in enumerate(vertices[1:], m - 2):
        assert sorted(ends[i]) == sorted(lookup[s] for s in c)


def check(vertices, edges, pairs, smith=False):
    m = len(pairs)
    j, a, b, r = switch(vertices, edges, pairs)
    assert len(vertices[0]) == m and all(len(row) == 3 for row in r[1:])
    check_redundancy(j, a, vertices[0][0])
    if m >= 3:
        cubic_graph(vertices, edges, pairs)
    if rank(r[1:]) < m:
        return False
    u, v = mul(j, a), mul(j, b)
    assert transitive(u, v) and transitive(j, b)
    if count(v) != m + 1:
        return False
    if smith:
        assert invariants(m, r[1:]) == invariants(12 * m, based((j, a, b), RETURNS))
    return eliminate(r[1:], m)


def padded(rng, k):
    n = 4 * k
    l, w, a, z = sample([2] * k, rng)
    b = mul(a, l, w)
    j = mul(tuple((i + 1) % n for i in range(n)), a, w)
    groups = sorted(cycles(j), key=len, reverse=True)
    if len(groups) != k + 1 or any(len(row) not in (2, 3) for row in groups[1:]):
        return False
    old = [[z[i] for i in row] for row in groups[1:]]
    if not eliminate(old, k) or not any(len(row) == 2 for row in groups[1:]):
        return False
    edges = [(i, a[i]) for i in range(n) if z[i] > 0]
    pairs = [
        tuple(i for i, e in enumerate(edges) if z[e[0]] == h) for h in range(1, k + 1)
    ]
    assert switch(groups, edges, pairs)[:3] == (j, a, b)
    vertices = [g[:] for g in groups]
    for i, g in enumerate(groups[1:], 1):
        if len(g) == 3:
            continue
        x = 4 * len(pairs)
        pairs.append((len(edges), len(edges) + 1))
        edges.extend([(x, x + 1), (x + 2, x + 3)])
        vertices[i].append(x)
        vertices.append([x + 1, x + 2, x + 3])
    _, _, _, rows = switch(vertices, edges, pairs)
    assert [[x for x in r if abs(x) <= k] for r in rows[1 : k + 1]] == old
    assert all(r == [-h, h, -h] for h, r in enumerate(rows[k + 1 :], k + 1))
    assert check(vertices, edges, pairs, True)
    return True


if __name__ == "__main__":
    rng = Random(2026131)
    for m in (3, 4, 5, 7, 9, 13):
        vertices, edges = wheel(m)
        assert check(vertices, edges, [(i, i + m) for i in range(m)], m <= 5)
        for _ in range(20):
            order = rng.sample(range(2 * m), 2 * m)
            check(
                vertices,
                [e if rng.randrange(2) else e[::-1] for e in edges],
                list(zip(order[::2], order[1::2])),
            )
    examples = sum(padded(rng, k) for k in (1, 2, 3, 4) for _ in range(60))
    assert examples > 0
    print(
        "Checked the directed switches, cubic graph and six returns, with",
        examples,
        "padded inputs.",
    )
