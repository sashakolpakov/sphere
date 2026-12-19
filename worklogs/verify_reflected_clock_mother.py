"""Construct the reflection, compare all the groups and decode the face pairing."""

from verify_doubled_triangle_mother import count, inv, mul, orbits
from verify_four_block_matching_tree import noncrossing, rename
from verify_nearly_involutive_three_matching_returns import (
    regina,
    repeat_packets,
    tetrahedron_rows,
)
from verify_two_block_cubic_six_words import filled_group


def boundary(tri):
    p, v, r = tetrahedron_rows(tri)
    n = len(p)
    tree = set()
    seen = {0}
    queue = [0]
    for u in queue:
        for f in range(4):
            triple = range(12 * u + 3 * f, 12 * u + 3 * f + 3)
            j = r[triple[0]] // 12
            if j in seen:
                continue
            tree.update(triple)
            tree.update(r[x] for x in triple)
            seen.add(j)
            queue.append(j)
    assert len(seen) == tri.size()
    remaining = [i for i in range(n) if i not in tree]
    names = {i: j for j, i in enumerate(remaining)}
    vp = []
    for i in remaining:
        j = v[i]
        while j in tree:
            j = v[r[j]]
        vp.append(names[j])
    h = [names[p[i]] for i in remaining]
    f = [names[r[i]] for i in remaining]
    return (h, vp, f), p, v, r, tree


def switches(H, V):
    # Local pairings in a 6-cycle, all rotations.
    base = [(1, 0, 3, 2, 5, 4), (1, 0, 5, 4, 3, 2)]
    out = []
    for a in base:
        for i in range(6):
            b = tuple((a[(j - i) % 6] + i) % 6 for j in range(6))
            if b not in out:
                out.append(b)
    assert len(out) == 5

    circles = list(orbits(H))
    reserved = next(set(c) for c in circles if 0 in c)
    U = [i ^ 1 for i in range(len(H))]
    while True:
        components = list(orbits(U, V))
        if len(components) == 1:
            break
        index = {j: k for k, c in enumerate(components) for j in c}
        i = next(
            i for i, j in enumerate(H) if i not in reserved and index[i] != index[j]
        )
        j = H[i]
        a, b = U[i], U[j]
        U[i], U[j], U[a], U[b] = j, i, b, a
        assert count(U, V) == len(components) - 1
    for circle in circles:
        assert tuple(circle.index(U[i]) for i in circle) in out
    a, b = 0, U[0]
    U[a] = a
    U[b] = b
    assert count(U, V) == 1
    return tuple(U)


def check_epimorphism(H, V, U):
    X = [0]
    for _ in range(5):
        X.append(H[X[-1]])
    n = len(H)
    pos = tuple(range(n))
    d = mul(*([mul(H, U)] * 6))
    assert {i for i in pos if d[i] != i} == {X[i] for i in (0, 1, 3, 5)}
    g = mul(V, H, V)
    e = mul(inv(g), d, g)
    assert {i for i in pos if d[i] != i and e[i] != i} == {X[0]}
    triple = mul(d, e, d, e)
    Y = tuple(i for i in pos if i != triple[i])
    assert set(Y) == {X[i] for i in (0, 3, 4)}
    # The normal closure of the triple has a connected support graph.
    parts = list(pos)
    pending = [(Y[0], Y[1]), (Y[0], Y[2])]
    for i, j in pending:
        if parts[i] != parts[j]:
            parts = [parts[i] if v == parts[j] else v for v in parts]
            pending.extend((a[i], a[j]) for a in (H, U, V))
    assert len(set(parts)) == 1


def check_group(rows, words, tri):
    G = filled_group(rows, words)
    G.simplify()
    assert G.abelianisation() == tri.homology()
    if tri.isSphere():
        assert G.countGenerators() == 0


def check(tri):
    old, p0, _v0, r0, tree = boundary(tri)
    R, T, V = map(tuple, repeat_packets(old, 2))
    H = mul(T, R)
    m = len(H)
    assert m == 12 * (tri.size() + 1)
    assert count(H, V) == 1
    U = switches(H, V)
    check_epimorphism(H, V, U)
    n = 2 * m
    s = tuple((i + m) % n for i in range(n))
    w = V + tuple(m + i for i in U)
    r = R + tuple(m + i for i in T)
    p = mul(s, w)
    start = next(i for i in range(n) if w[i] == i)
    order = [start]
    while p[order[-1]] != start:
        order.append(p[order[-1]])
    assert len(order) == n
    order = tuple(order)
    P, W, S, J = [rename(a, order) for a in (p, w, s, r)]

    assert P == tuple((i + 1) % n for i in range(n))
    assert W == tuple(-i % n for i in range(n))
    assert S == tuple((-1 - i) % n for i in range(n))
    assert all((i - j) % 2 == 0 and j != i and J[j] == i for i, j in enumerate(J))
    assert all(len(c) == 24 for c in orbits(S, J))
    check_group({"r": R, "t": T, "v": V}, ("r", "t", "v", "rt", "rv", "tvr"), tri)
    check_group({"p": P, "w": W, "r": J}, ("p", "w", "r", "pw", "wr", "WPrpR"), tri)
    check_group({"s": S, "w": W, "r": J}, ("s", "w", "r", "sw", "wr", "srswr"), tri)
    reduced_group(S, W, J, tri)
    # Unzip using just the fixed reflection and its two parity classes.
    odd = tuple(range(1, n, 2))

    def restrict(row):
        return tuple(row[i] // 2 for i in odd)

    j = restrict(J)
    h = mul(restrict(mul(S, J, S)), j)
    u = restrict(mul(S, W, S))
    v = restrict(W)
    for c in orbits(h):
        assert len(c) == 6
        assert all(u[i] in c for i in c)
        assert noncrossing(tuple(c.index(u[i]) for i in c), tuple(range(6)))
    # Only one dart image and the tree are needed.
    anchor = odd.index(order.index(0))
    restored = recover(h, v, j, old[0], old[1], anchor)
    free = [i for i in range(len(p0)) if i not in tree]
    result = [r0[i] if i in tree else None for i in range(len(p0))]
    for i, z in enumerate(restored):
        result[free[i]] = free[z]
    assert result == r0


def reduced_group(s, w, r, tri):
    beta = mul(r, s, r)
    n = len(r)
    assert noncrossing(beta, tuple(range(n)))
    x = {}
    k = 0
    for component in orbits(s, beta):
        assert len(component) == 12
        if component[0] not in x:
            k += 1
            for i in component:
                x[i] = k
                x[r[i]] = -k
    assert 24 * k == n
    assert all(x[s[i]] == x[beta[i]] == x[i] == -x[r[i]] for i in range(n))
    G = regina.GroupPresentation(k)
    for circuit in orbits(r, w):
        if any(w[i] == i for i in circuit):
            continue
        row = regina.GroupExpression()
        i = circuit[0]
        while True:
            row.addTermLast(abs(x[i]) - 1, 1 if x[i] > 0 else -1)
            i = w[r[i]]
            if i == circuit[0]:
                break
        G.addRelation(row)
    G.simplify()
    assert G.abelianisation() == tri.homology()
    if tri.isSphere():
        assert G.countGenerators() == 0


def recover(h, v, j, rotation, edge, anchor):
    names = {anchor: 0}
    todo = [anchor]
    for a in todo:
        for b, label in ((h[h[a]], rotation[names[a]]), (v[h[a]], edge[names[a]])):
            if b not in names:
                names[b] = label
                todo.append(b)
            assert names[b] == label
    assert len(names) == len(rotation) == len(set(names.values()))
    assert not set(names).intersection(h[i] for i in names)
    ends = {h[i]: k for i, k in names.items()}
    result = [None] * len(names)
    for i, k in names.items():
        result[k] = ends[j[i]]
    return result


def main():
    examples = [
        regina.Example3.threeSphere(),
        regina.Example3.lens(5, 2),
        regina.Example3.threeTorus(),
        regina.Example3.s2xs1(),
    ]
    for tri in examples:
        tri.orient()
        check(tri)
    print(
        "Verified 4 presentations and the inverse on each of", len(examples), "inputs."
    )


if __name__ == "__main__":
    main()
