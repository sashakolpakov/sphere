"""Rotation, group, recovery and coefficient checks for two signed banks."""

from itertools import permutations, product


def mul(*args):
    a = args[-1]
    for p in reversed(args[:-1]):
        a = tuple(p[i] for i in a)
    return a


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def count(p):
    return len(orbits(p))


def orbits(*moves):
    unused = set(moves[0]) if isinstance(moves[0], dict) else set(range(len(moves[0])))
    parts = []
    while unused:
        start = unused.pop()
        seen = {start}
        queue = [start]
        for j in queue:
            for move in moves:
                i = move[j]
                if i not in seen:
                    unused.remove(i)
                    queue.append(i)
                    seen.add(i)
        parts.append(seen)
    return parts


def signed_chart(p, q):
    m = len(p)
    n = 2 * m
    a = tuple((i + m) % n for i in range(n))
    c = tuple(i // m * m + (i + 1) % m for i in range(n))
    u = p + tuple(i + m for i in q)
    pi = mul(a, inv(u))
    s = inv(pi)
    w = mul(c, a, pi, pi)
    v = mul(u, w)
    assert mul(pi, v, s) == mul(c, pi)
    assert mul(v, s, s) == mul(s, w, s, u)

    # (letter, site, traversal sign), with roles 1,...,5.
    rows = []
    for i in range(n):
        rows.extend(
            [
                (1, (("x", i, 1), ("y", i, 1), ("z", i, 1))),
                (2, (("x", i, 1), ("z", pi[i], 1), ("y", s[i], 1))),
                (3, (("x", i, 1), ("z", pi[u[i]], 1), ("y", w[s[u[i]]], 1))),
                (4, (("z", i, 1), ("y", s[i], -1))),
            ]
        )
    rows.append((5, (("y", 0, 1), ("y", m, 1))))
    assert sum(len(word) for _, word in rows) == 11 * n + 2
    joins = {}
    for role, word in rows:
        for (x, i, e), (y, j, f) in zip(word, word[1:] + word[:1]):
            r = (x, i, e, role)
            t = (y, j, -f, role)
            assert r != t and r not in joins and t not in joins
            joins[r] = t
            joins[t] = r
    turns = {}
    for x, i in product("xyz", range(n)):
        slots = [1]
        if x == "y" and i in (0, m):
            slots.append(5)
        slots.extend([3, 2])
        if x != "x":
            slots.append(4)
        for e in (1, -1):
            order = slots[::e]
            for r, t in zip(order, order[1:] + order[:1]):
                turns[x, i, e, r] = (x, i, e, t)
    assert set(turns) == set(joins)
    faces = {j: turns[joins[j]] for j in turns}
    components = len(orbits(u, w))
    if components == 1:
        assert len(orbits(turns, joins)) == 1
        assert (
            count(faces)
            == len(turns) // 2 - 6 * n + 2 + count(u) + count(v) + count(w) - n - 2
        )

    # Independently trace the three-role chart in reverse rotation.
    original = {j: t for j, t in joins.items() if j[3] <= 3}
    backwards = {}
    for j in original:
        k = turns[j]
        while k not in original:
            k = turns[k]
        backwards[k] = j
    core_faces = {j: backwards[t] for j, t in original.items()}
    assert count(core_faces) == 2 * n + count(u) + count(w) + count(v)
    for i in range(n):
        j = inv(w)[i]
        cycle = [
            ("x", i, 1, 1),
            ("y", i, -1, 3),
            ("z", pi[pi[j]], 1, 1),
            ("x", pi[pi[j]], -1, 3),
            ("y", pi[u[i]], 1, 1),
            ("z", pi[u[i]], -1, 3),
        ]
        assert [core_faces[t] for t in cycle] == cycle[1:] + cycle[:1]

    # Replay the marked recovery without any assigned names for y or z.
    # Tags indexed by the x in row 1.
    bank = {}
    for role, word in rows:
        bank[role, word[0][1]] = word
    names_y = {bank[1, i][1][1]: i for i in range(n)}
    names_z = {bank[1, i][2][1]: i for i in range(n)}
    recovered_pi = tuple(names_z[bank[2, i][1][1]] for i in range(n))
    recovered_u = tuple(inv(recovered_pi)[names_z[bank[3, i][1][1]]] for i in range(n))
    recovered_w = [None] * n
    for i in range(n):
        j = inv(recovered_pi)[recovered_u[i]]
        recovered_w[j] = names_y[bank[3, i][2][1]]
    recovered_c = mul(
        recovered_pi,
        recovered_u,
        tuple(recovered_w),
        inv(recovered_pi),
        inv(recovered_pi),
    )
    assert recovered_c == c and recovered_u == u
    return rows, components, count(u) + count(w) + count(v)


def coefficients(p, q):
    m = len(p)
    c = tuple((i + 1) % m for i in range(m))
    k = mul(c, inv(q))
    d = mul(c, inv(p), inv(c))
    v = mul(c, inv(q), c, inv(p))
    e = mul(k, k, inv(c), inv(k))
    w = mul(c, inv(p), inv(q), c, inv(q), inv(p))
    assert w == mul(d, e, v)
    assert mul(e, k) == mul(k, k, inv(v), k, d)
    assert mul(inv(d), inv(k), v) == c
    assert mul(inv(k), c) == q and mul(inv(c), inv(d), c) == p
    for ids in orbits(d, e, v):
        f = [int(i in ids) for i in range(m)]
        ell = [f[k[i]] - f[i] for i in range(m)]
        for i in range(m):
            assert ell[c[i]] - ell[d[c[i]]] == ell[i] + ell[k[i]]
    if inv(k) == k:
        assert w == mul(d, inv(v), k, d, k, v)
    if len(orbits(d, k)) == 1:
        recover_k(d, v, e, k)
    return sum(map(count, (d, e, v, w))), len(orbits(d, e, v))


def recover_k(d, v, e, k):
    support = {i for i in k if k[k[i]] != i}
    images = {i: k[i] for i in support}
    square = tuple(images[images[i]] if i in images else i for i in range(len(d)))
    f = mul(v, inv(square), e)
    after_f = mul(square, d, inv(square))
    parts = orbits(d, f)
    if not support:
        assert len(parts) <= 2
        for part in parts:
            i = min(part)
            images[i] = k[i]
    else:
        assert all(part & support for part in parts)
    queue = list(images)
    for i in queue:
        for a, b in ((d, f), (f, after_f)):
            if a[i] not in images:
                images[a[i]] = b[images[i]]
                queue.append(a[i])
            assert images[a[i]] == b[images[i]]
    assert tuple(images[i] for i in range(len(d))) == k


def group_check(p, q, rows):
    # After rows 1, 2 and 4, the two banks of y remain. Test the
    # implication on independent choices even before imposing the pin.
    m = len(p)
    n = 2 * m
    a = tuple((j + m) % n for j in range(n))
    u = p + tuple(j + m for j in q)
    s = mul(u, a)
    one = (0, 1, 2)
    elements = tuple(permutations(one))
    passing = 0
    table_mul = [[elements.index(mul(i, j)) for j in elements] for i in elements]
    reverse = [elements.index(inv(i)) for i in elements]
    for y in product(range(6), repeat=n):
        z = tuple(y[s[i]] for i in range(n))
        x = tuple(reverse[table_mul[y[i]][z[i]]] for i in range(n))
        table = {"x": x, "y": y, "z": z}
        bank_ok = all(
            table_mul[table_mul[y[p[i]]][y[(i + 1) % m]]][y[q[i]]] == y[i]
            for i in range(m)
        )
        lifted = bank_ok and all(y[i + m] == reverse[y[i]] for i in range(m))
        chart = True
        for role, word in rows:
            value = 0
            for b, j, t in word:
                g = table[b][j]
                value = table_mul[value][g if t == 1 else reverse[g]]
            ok = value == 0
            if role in (1, 2, 4):
                assert ok
            chart &= ok
        assert lifted == chart
        passing += int(chart)
    return passing


def main():
    for m in (1, 3, 5, 8, 11):
        ident = tuple(range(m))
        c = tuple((i + 1) % m for i in range(m))
        r = tuple((-i) % m for i in range(m))
        t = (1, 0, *range(2, m)) if m > 1 else ident
        for p, q in (
            (ident, ident),
            (ident, mul(c, c)),
            (mul(c, c), ident),
            (c, r),
            (t, mul(t, c)),
            (r, t),
        ):
            rows, components, numerical = signed_chart(p, q)
            total, other = coefficients(p, q)
            assert total == numerical
            special = (
                ident in (p, q) and p in (ident, mul(c, c)) and q in (ident, mul(c, c))
            )
            if special and m % 2:
                assert components == other == 1 and total == 2 * m + 2
            if m <= 3:
                num = group_check(p, q, rows)
                if special:
                    assert num == 4  # Hom(C2,S3)
    # Direct tests of the two-orbit and partially recorded cases.
    for k in ((3, 4, 5, 0, 1, 2), (1, 2, 0, 4, 3, 5)):
        d = (1, 2, 0, 4, 5, 3) if k[0] == 3 else (1, 2, 3, 4, 5, 0)
        assert len(orbits(d, k)) == 1
        v = (2, 1, 3, 4, 0, 5)
        e = mul(k, k, inv(v), k, d, inv(k))
        recover_k(d, v, e, k)
    print("Signed turns, bank recovery, coefficient equations and S3 labels passed.")


if __name__ == "__main__":
    main()
