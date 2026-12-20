"""Check face reconstruction, occurrence orders, tree contraction and charge."""

from random import Random


def orbits(p):
    todo = set(p)
    out = []
    while todo:
        start = next(iter(todo))
        c = []
        i = start
        while i in todo:
            todo.remove(i)
            c.append(i)
            i = p[i]
        assert i == start
        out.append(c)
    return out


def cyc(rows):
    return {i: row[(j + 1) % len(row)] for row in rows for j, i in enumerate(row)}


def find(p, i):
    while p[i] != i:
        p[i] = p[p[i]]
        i = p[i]
    return i


def forest(edges, order, n):
    p = list(range(2 * n))
    keep = []
    for e in order:
        i, j = (find(p, v) for v in edges[e])
        if i != j:
            p[j] = i
            keep.append(e)
    assert len(keep) == 2 * n - 1
    return set(keep)


def coeff(n, rs):
    # Signed dart d departs from edges[abs(d)][d<0].
    edges = {}
    rows = []
    for j, r in enumerate([rs[0]] + rs):
        a = []
        for i, y in enumerate(r):
            if j < 2 or rs[j - 2][i] != y:
                e = len(edges) + 1
                edges[e] = (i, n + y)
            else:
                e = rows[-1][i]
            a.append(e)
        rows.append(a)
    adj = [[] for i in range(2 * n)]
    for e, (u, v) in edges.items():
        adj[u].append(e)
        adj[v].insert(0, -e)
    rho = cyc(adj)
    face = orbits({d: rho[-d] for d in rho})
    assert 2 * n + len(face) == 2 + len(edges)
    assert len(edges) <= 6 * n - 4
    return edges, rows, rho, face


def rotation_check(words, occ, orders, omitted, edges, n):
    # Delete all traversals of tree edges. Compute turn graphs directly.
    p = list(range(2 * n))
    for e in omitted:
        i, j = (find(p, v) for v in edges[e])
        assert i != j
        p[i] = j
    at = {
        d: find(p, ends[d < 0])
        for e, ends in edges.items()
        for d in (e, -e)
        if e not in omitted
    }
    match = {}
    for w in words:
        filtered = [u for u in w if abs(occ[u]) not in omitted]
        for i, u in enumerate(filtered):
            v = filtered[(i + 1) % len(filtered)]
            x, y = -occ[u], occ[v]
            assert at[x] == at[y]
            match[x, u] = y, v
            match[y, v] = x, u
    rot = cyc([[(d, u) for u in orders[d]] for d in at])
    assert set(rot) == set(match)
    for d in at:
        for u in orders[d]:
            assert rot[-d, rot[d, u][1]] == (-d, u)
    f = orbits({x: rot[match[x]] for x in rot})
    assert len(at) - len(match) // 2 + len(f) == 2 * len(set(at.values()))
    todo = set(rot)
    count = 0
    while todo:
        q = [next(iter(todo))]
        count += 1
        while q:
            x = q.pop()
            if x in todo:
                todo.remove(x)
                q.extend([rot[x], match[x]])
    assert count == len(set(at.values()))
    return len(match) // 2


def test(rs, g, rng, mode):
    n = len(g)
    edges, rows, rho, faces = coeff(n, rs)
    m = len(edges)
    for i in range(n):
        edges[m + i + 1] = (n + i, g[i])
    words = []
    occ = {}
    by_edge = {e: [] for e in edges}
    face_slot = {}
    for f in faces:
        w = []
        for d in f:
            u = len(occ)
            face_slot[d] = u
            occ[u] = d
            w.append(u)
        words.append(w)
    reg = []
    charge_edges = []
    for time, (r, a) in enumerate(zip([rs[0]] + rs, rows)):
        for c in orbits({i: g[j] for i, j in enumerate(r)}):
            if time and rng.randrange(4) < mode:
                continue
            w = []
            for i in c:
                for e in (a[i], m + r[i] + 1):
                    u = len(occ)
                    occ[u] = e
                    by_edge[e].append(u)
                    w.append(u)
                    if time:
                        charge_edges.append(e)
            words.append(w)
            if not time:
                reg.append([occ[u] for u in w])
    orders = {}
    for e in edges:
        if e <= m:
            orders[e] = [face_slot[e], *by_edge[e], face_slot[-e]]
        else:
            orders[e] = by_edge[e]
        orders[-e] = orders[e][::-1]
    full = rotation_check(words, occ, orders, set(), edges, n)
    assert full == 2 * m + 2 * n + len(charge_edges)
    pool = list(range(n + 1, m + n + 1))
    rng.shuffle(pool)
    if mode in [0, 1]:
        pool.sort(key=lambda x: (x <= m) ^ bool(mode))
    tree = forest(edges, pool, n)
    got = rotation_check(words, occ, orders, tree, edges, n)
    th = sum(e > m for e in tree)
    cost = sum(e not in tree for e in charge_edges)
    assert got == 2 * m - 2 * n + 2 + th + cost <= 11 * n - 6 + cost

    # Compare the rotation read from surviving faces with direct contraction.
    forest_h = {e for e in tree if e <= m}
    psi = dict(rho)
    for e in forest_h:
        i = next(x for x in psi if psi[x] == e)
        j = next(x for x in psi if psi[x] == -e)
        psi[i], psi[j] = psi[-e], psi[e]
        del psi[e], psi[-e]
    ref = cyc([[d for d in f if abs(d) not in tree] for f in faces])
    assert psi == {d: ref[-d] for d in ref}
    # Shuffle edge numbers, identify by a single protected dart.
    new = sorted(e for e in edges if e not in tree)
    rng.shuffle(new)
    rename = {s * e: s * (i + 1) for i, e in enumerate(new) for s in (1, -1)}
    phi = cyc([[rename[d] for d in f if abs(d) not in tree] for f in faces])
    root = rename[1]
    named = {}
    stack = [(root, 1)]
    while stack:
        a, b = stack.pop()
        if a in named:
            assert named[a] == b
            continue
        named[a] = b
        stack.extend([(-a, -b), (phi[-a], psi[b])])
    assert len(named) == len(psi)
    marked = {rename[e] for e in rows[0]}
    result = [None] * n
    for w in reg:
        clean = [rename[e] for e in w if e not in tree]
        c = [named[d] - 1 for d in clean if d in marked]
        for i, j in enumerate(c):
            result[rs[0][j]] = c[(i + 1) % len(c)]
    assert tuple(result) == tuple(g)


def example(n, rng):
    order = list(range(n))
    rng.shuffle(order)
    p = list(range(n))
    for i in range(n - 1):
        p[order[i]] = order[i + 1]
    p[order[-1]] = order[0]

    # Each half goes from identity to p by a shortest path. Deleting a
    # vertex not fixed by p splits it off as a fixed point.
    def backward():
        seq = [p.copy()]
        cur = list(p)
        while any(i != x for i, x in enumerate(cur)):
            i = rng.choice([i for i, x in enumerate(cur) if i != x])
            j = cur.index(i)
            cur[i], cur[j] = i, cur[i]
            seq.append(cur.copy())
        return seq

    bag = backward()[:-1] + backward()[::-1][:-1]
    if n == 1:
        bag = [p]
    # Deleting steps within shortest segments and stuttering are permitted.
    mid = n - 1
    seq = []
    for j, rr in enumerate(bag):
        if j in (0, mid) or rng.choice((False, True)):
            seq += [rr] * rng.choice([1, 1, 1, 2, 5])
    shift = rng.randrange(len(seq))
    g0 = rng.sample(range(n), n)
    return [[g0[i] for i in a] for a in seq[shift:] + seq[:shift]]


def compare_prices(rs, g, rng):
    from verify_minimal_tour import partition
    from verify_shift_four_plane_pairs import rank

    n = len(g)
    edges, arrows, _, _ = coeff(n, rs)
    m = len(edges)
    for i in range(n):
        edges[m + i + 1] = (n + i, g[i])
    q = [[g[k] for k in a] for a in [rs[0]] + rs]
    parts = [partition([a, q[(j + 1) % len(q)]]) for j, a in enumerate(q)]
    gamma = []
    words = []
    visits = []
    for j, a in enumerate(q):
        for c in orbits(dict(enumerate(a))):
            gamma.append((((j - 1) % len(q), parts[j - 1][c[0]]), (j, parts[j][c[0]])))
            words.append([i + 1 for i in c])
            visits.append(
                [e for i in c for e in (arrows[j][i], m + rs[j - 1][i] + 1)]
                if j
                else []
            )
    if rank(words) < n:
        return
    slots = list(range(n + 1, m + n + 1))
    for all_h in (False, True):
        rng.shuffle(slots)
        if all_h:
            slots.sort(key=lambda a: a <= m)
        tree = forest(edges, slots, n)
        if all_h:
            assert set(range(m + 1, m + n + 1)) <= tree
        weight = [sum(e not in tree for e in v) for v in visits]
        order = sorted(range(len(words)), key=weight.__getitem__)
        basis = []
        price = 0
        for i in order:
            if rank(basis + [words[i]]) > len(basis):
                basis.append(words[i])
                price += weight[i]
        vertices = {x for pair in gamma for x in pair}
        p = {x: x for x in vertices}
        retained = []
        for i in reversed(order):
            a, b = (find(p, x) for x in gamma[i])
            if a == b:
                retained.append(i)
            else:
                p[a] = b
        assert len(retained) == n and rank([words[i] for i in retained]) == n
        assert sum(weight[i] for i in retained) == price


def main():
    rng = Random(137)
    count = 0
    for n in list(range(1, 11)) + [15, 25, 60]:
        for _ in range(12):
            rs = example(n, rng)
            for mode in range(5):
                test(rs, rng.sample(range(n), n), rng, mode)
                count += 1
    # Moving quotients with one transposition per phase, generally outside
    # two shortest legs.
    for n in range(2, 18):
        rs = [list(range(n))]
        for i in range(1, n):
            j = rng.randrange(i)
            x = list(range(n))
            x[i], x[j] = x[j], x[i]
            rs.append(x)
        rng.shuffle(rs)
        for mode in range(5):
            test(rs, rng.sample(range(n), n), rng, mode)
            count += 1
    for n in range(1, 10):
        for _ in range(8):
            rs = example(n, rng)
            g = [rs[0].index(i) for i in range(n)]
            compare_prices(rs, g, rng)
            compare_prices(rs, rng.sample(range(n), n), rng)
    print(f"Checked {count} coefficient graphs, arbitrary multipliers and trees.")


if __name__ == "__main__":
    main()
