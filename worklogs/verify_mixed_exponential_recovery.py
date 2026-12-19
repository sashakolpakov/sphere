"""Check the lift identities and anonymous component propagation for mixed exchanges."""

from collections import defaultdict

from verify_mixed_column_exchange_rank import (
    RED,
    build,
    contacts,
    counts,
    cycles,
    inv,
    mul,
    orbit,
    perm,
    rank,
    visits,
)


def components(edges):
    groups = {}
    for x, y in edges:
        new = groups.get(x, {x}) | groups.get(y, {y})
        for z in new:
            groups[z] = new
    return groups


def prepare(pairs):
    names, cols, dual = build(pairs)
    n = len(cols[0])
    p, q = inv(cols[1]), inv(cols[2])
    a, c, d = mul(p, p, inv(q)), mul(q, q, inv(p)), mul(p, q)
    va, vb = visits(names, dual, p, a)
    va[n - 1] = vb[0] = 0
    red, letters, data = contacts(names, cols, p, q, c, d)
    u = [1 << va[x] for x in range(n)]
    # All choices of the visit bits simultaneously, over F_2.
    dp = [u[p[x]] ^ (1 << vb[p[x]]) for x in range(n)]
    dq = [dp[z] for z in cols[1]]
    alpha = mul(q, p)
    mate = perm(2 * len(names), *pairs)
    for x in range(n):
        assert dp[x] == (
            (1 << dual[mate[x // 12]]) ^ (1 << mate[x // 12]) if x % 12 == 11 else 0
        )
        assert (u[x] ^ dq[x] ^ dp[q[x]]) == u[d[x]]
        for word, result in (("appp", a), ("apapp", inv(c)), ("iap", d)):
            y, total = x, u[x]
            for step in word:
                if step == "a":
                    y = alpha[y]
                elif step == "i":
                    y = cols[1][y]
                    total ^= dp[y]
                else:
                    total ^= dp[y]
                    y = p[y]
            assert y == result[x] and total == u[y]
        if q[x] not in red:
            assert u[q[x]] ^ dq[x] == u[x]
        else:
            assert dq[x] == 0
        if p[x] in red:
            assert dp[x] == 0
    order = [0]
    while a[order[-1]]:
        order.append(a[order[-1]])
    giant = [x for x in order if x not in red]
    assert all(c[x] == giant[i - 1] for i, x in enumerate(giant))

    # A name, role and one boundary flag locate any incident slot.
    role = {x: k for w in names for k, x in enumerate(w)}
    for getslot, getname, only_giant in (
        (lambda x: x, lambda x: va[x], False),
        (lambda x: p[x], lambda x: vb[p[x]], False),
        (lambda x: q[x], lambda x: va[x], True),
    ):
        used = set()
        for x in range(n):
            z = getslot(x)
            if only_giant and z in red:
                continue
            key = (getname(x), role.get(z), va[z] != getname(x))
            assert key not in used
            used.add(key)
    for w in names:
        for k in RED:
            assert not dq[w[k]] and not dp[alpha[w[k]]]

    def verify(ex):
        assert len({x for s, t, j in ex for x in (s, t)}) == 2 * len(names)
        assert rank((red.get(s), red.get(t)) for s, t, j in ex) == len(names)
        assert rank(
            (letters.get(cols[j][s]), letters.get(cols[j][t])) for s, t, j in ex
        ) == len(names)
        mods = [
            mul(col, perm(n, *[(s, t) for s, t, j in ex if j == h]))
            for h, col in enumerate(cols)
        ]
        ca, cc, cd = counts(mods)
        assert ca + cc + cd == n + 2
        graph = []
        pair_edges = []
        dart_key = set()
        d_anchor = defaultdict(set)
        d_edges = []
        c_edges = []
        for s, t, j in ex:
            sides = []
            vertices = []
            for x in (s, t):
                row = red.get(x)
                letter = letters.get(cols[j][x])
                active = row is not None or letter is not None
                vertices.append(
                    ("pair", row if row is not None else letter)
                    if active
                    else ("root", x)
                )
                raw = va[x] if active else ("root", x)
                shift = vb[p[x]] if active else raw
                ac = ((shift,), (raw, shift), (raw,))[j]
                cx, cy, dx, dy = (
                    (None, q[x], x, p[x]),
                    (x, None, x, None),
                    (x, q[x], None, p[x]),
                )[j]
                slots = [z for z in (cx, cy, dx, dy) if z is not None]
                symbols = list(ac)
                for where, (label, z) in enumerate(zip(data[x, j], slots)):
                    is_d = (
                        (j == 0 and where >= 1)
                        or (j == 1 and where == 1)
                        or (j == 2 and where == 2)
                    )
                    if label is not None:
                        symbols.append(label)
                        key = (label, role[x], j, where)
                        assert key not in dart_key
                        dart_key.add(key)
                        continue
                    is_shift = is_d and z == dy
                    symbols.append(shift if is_shift else raw)
                    if is_d:
                        # Use the active label convention on each ignored D cycle.
                        expected = vb[z] if is_shift else va[x]
                        if not is_shift and z % 12 == 0 and z != 0:
                            expected = dual.index(expected)
                        d_anchor[min(orbit(d, z))].add(expected)
                assert len(symbols) == 4
                sides.append(symbols)
            graph.extend(zip(*sides))
            pair_edges.append(vertices)
            if j in (1, 2):
                c_edges.append((s, t))
            if j in (0, 2):
                c_edges.append((q[s], q[t]))
                d_edges.append((p[s], p[t]))
            if j in (0, 1):
                d_edges.append((s, t))
        assert all(len(g) == 1 for g in d_anchor.values())
        for sigma, edges, after in [(c, c_edges, cc), (d, d_edges, cd)]:
            cls = [min(orbit(sigma, i)) for i in range(n)]
            arcs = [(cls[x], cls[y]) for x, y in edges]
            assert after == cycles(sigma) + len(arcs) - 2 * rank(arcs)
            for cluster in components(arcs).values():
                assert len(cluster - red.keys()) <= 1

        parent = components(pair_edges)
        named = components(graph)
        for i, (s, t) in enumerate(pairs):
            group = named[s]
            assert t in group
            for typ, j in parent["pair", i]:
                if typ == "root":
                    assert (typ, j) in group
                else:
                    assert set(pairs[j]) <= group

    return verify


if __name__ == "__main__":
    check = prepare([(0, 2), (1, 3)])
    # Includes a two-edge cycle, loops, and branches using both kinds of ignored contacts.
    for example in (
        [(6, 21, 0), (17, 5, 1)],
        [(5, 1, 1), (17, 6, 0)],
        [(5, 24, 0), (23, 4, 2)],
        [(31, 1, 0), (44, 14, 0)],
        [(5, 9, 2), (44, 32, 0)],
        [(10, 28, 1), (45, 12, 1)],
        [(33, 30, 0), (45, 15, 2)],
    ):
        check(example)
    prepare([(2, 0), (1, 3)])([(30, 16, 0), (18, 29, 1)])
    for m in (2, 4, 6):
        pairs = [(4 * i + j, 4 * i + j + 2) for i in range(m // 2) for j in (0, 1)]
        check = prepare(pairs)
        check(
            [
                (12 * x + 11, 12 * y + 5, 2) if i % 2 else (12 * y + 9, 12 * x + 3, 2)
                for i, (x, y) in enumerate(pairs)
            ]
        )
    print("Binary lifts, ignored slots and component propagation passed.")
