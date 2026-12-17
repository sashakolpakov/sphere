"""Verify both signed control units, prefix returns and the exact numbered register."""

from random import Random

from verify_alternating_guard_returns import (
    check_rotation,
    cycles,
    guard,
    rotation,
    variable,
)


def make(triples, keep_controls=False):
    m = 2 * sum(map(len, triples))
    n = 4 * m
    h = m // 2
    I = [(i + h) % m for i in range(m)]
    phi = [None] * m
    for t in triples:
        for i, j in zip(t, t[1:] + t[:1]):
            phi[I[i]], phi[j] = j, I[i]
    name = lambda i, u: 4 * i + u or n
    coord = lambda j: divmod(j % n, 4)
    stations = list(range(1, n + 1))
    A = {name(i, 0): name(I[(i - 1) % m], 3) for i in range(m)}
    for i in range(m):
        A[name(i, 1)] = name(I[i], 0)
        A[name(i, 2)] = name(phi[i], 1)
        A[name(i, 3)] = name(phi[i], 2)
    ao = [n]
    while A[ao[-1]] != n:
        ao.append(A[ao[-1]])
    assert len(ao) == n
    a_names = []
    for j in ao:
        i, p = coord(j)
        if p != 3:
            a_names.append(-j if j < n else 0)
        a_names.append(j)
        if p == 0:
            a_names.append(-name((i - 1) % m, 3))
    c_names = [0] + [p for j in stations for p in ((j, -j) if j < n else (j,))]
    assert set(a_names) == set(c_names)
    clock = rotation([[("a", j) for j in a_names], [("c", j) for j in c_names]])
    for i in range(m):
        q, y = ("y", name(i, 1)), ("y", name(i, 3))
        clock[q], clock[y] = y, q

    def physical(phases, active=()):
        moves = {}
        for j in c_names:
            moves.update(variable(j, phases[j]) if j > 0 else guard(j, j in active))
        return {x: clock.get(y, y) for x, y in moves.items()}

    def at(p, x):
        r = [x]
        while p[r[-1]] != x:
            r.append(p[r[-1]])
        return r

    records = []

    def save(tag, rows):
        records.extend((tag, r) for r in rows)

    b = physical(dict.fromkeys(stations, "B"))
    save("B", cycles(b))
    for j in a_names:
        if j:
            predecessor = next(p for p, z in b.items() if z == ("a", j))
            assert predecessor[1] != j
            save("apin", [[("a", j)]])
    hi = physical(dict.fromkeys(stations, "H1"))
    save("last-a", [at(hi, ("a", 0))])
    save("xd", [at(hi, ("x", j)) for j in stations])
    bb, hh, tt = "H2", "H3", "T"
    for nstate, q in enumerate(
        (
            (bb, bb, bb, bb),
            (hh, bb, bb, bb),
            (hh, hh, bb, bb),
            (hh, tt, bb, bb),
            (hh, tt, hh, bb),
            (hh, tt, hh, hh),
        )
    ):
        phases = {j: q[coord(j)[1]] for j in stations}
        p = physical(phases)
        save(str(nstate), cycles(p))
    spent = {g for g in c_names if g <= 0 and coord(abs(g))[1] in (0, 3)}
    cap = physical(phases, spent)
    for i in range(m):
        e = name(i, 0)
        g = -e if e < n else 0
        hguard = -name((i - 1) % m, 3)
        right = at(cap, ("c", g))
        left = at(cap, ("c", e))
        assert right == [("c", g), ("a", e), ("y", e)], right
        assert left == [("c", e), ("x", e), ("d", e), ("a", hguard)], left
        save("ctrl", [right, left])
    active = set(range(m))
    for frontier in range(h, m):
        ph = {
            j: "H3"
            if (coord(j)[1] == 0 and (coord(j)[0] == 0 or coord(j)[0] > frontier))
            or (coord(j)[1] in (2, 3) and coord(j)[0] in active)
            else "T"
            for j in stations
        }
        p = physical(ph)
        ends = [
            at(p, ("c", -name(v, 0) if name(v, 0) < n else 0))
            for v in (phi[frontier], frontier)
        ]
        save("prefix", [min(ends, key=lambda row: sum(l == "c" for l, j in row))])
        active.difference_update((phi[frontier], frontier))
    p = physical(dict.fromkeys(stations, "T"))
    save("ysmall", [at(p, ("a", name(i, 1))) for i in range(m)])
    states = dict.fromkeys(stations, "L1")
    p = physical(states)
    save("ylight", [r for r in cycles(p) if r[0][0] == "y"])
    active = set()
    for l, r in zip(c_names, c_names[1:]):
        if r > 0:
            states[r] = "L2"
        elif r not in spent:
            active.add(r)
        if r > 0 and coord(r)[1] in (2, 3) or r < 0 and r not in spent:
            save("light", [at(physical(states, active), ("c", r))])
        if l > 0:
            states[l] = "L3"
        elif l in active:
            active.remove(l)
    states[n] = "L3"
    save("number", [at(physical(states), ("c", 0))])
    check_rotation([r for t, r in records])
    out = []
    for tag, r in records:
        if tag == "apin" or tag == "last-a":
            z = [r[0]]
        elif tag == "ysmall":
            z = [s for s in r if s[0] == "y" and coord(s[1])[1] == 3]
        elif tag == "ylight":
            z = [s for s in r if coord(s[1])[1] != 3]
        else:
            z = [s for s in r if s[0] not in ("a", "y")]
        if tag != "xd":
            both = {j for role, j in z if role == "x" and ("d", j) in z}
            for j in both:
                k = z.index(("x", j))
                assert ("d", j) in (z[k - 1], z[(k + 1) % len(z)])
            z = [s for s in z if not (s[0] in ("x", "d") and s[1] in both)]
        if tag == "ctrl":
            assert len(z) == 1, (r, z)
        elif not keep_controls:
            z = [s for s in z if not (s[0] == "c" and coord(abs(s[1]))[1] == 0)]
        if z:
            out.append((tag, z))
    check_rotation([r for t, r in out])
    return out


def verify(triples):
    h = sum(map(len, triples))
    m = 2 * h
    table = make(triples)
    assert sum(len(row) for tag, row in table if tag != "prefix") == 78 * m
    heights = {}
    phi = {}
    for tri in triples:
        for j, i in zip(tri, tri[1:] + tri[:1]):
            for station, u, s in ((i, 1 << i, 1 << j), (j + h, 1 << j, 1 << i)):
                for phase, value in enumerate((0, u, s, u)):
                    heights[4 * station + phase or 4 * m] = value
            phi[j + h] = i
            phi[i] = j + h
    for tag, row in table:
        parity = 0
        for role, j in row:
            if role in ("x", "d", "c") and j:
                parity ^= heights[abs(j)]
        assert parity == 0
    (numerical,) = [w for t, w in table if t == "number"]
    assert len(numerical) == 6 * m
    tips = {}
    v = 0
    for role, j in numerical:
        assert role == "c"
        v ^= heights[abs(j)]
        if j > 0:
            tips[divmod(j, 4)] = v
    assert len({tips[j, 1] for j in range(h, m)}) == h
    assert all(tips[i, 2] == tips[phi[i], 1] for i in range(h))

    def arc(i):
        return [
            ("c", 4 * i + 1),
            ("c", -(4 * i + 1)),
            ("c", 4 * i + 2),
            ("c", -(4 * i + 2)),
            ("c", 4 * i + 3),
            ("c", -(4 * i + 3)),
        ]

    def G(i):
        return arc(i)[:3] + arc(phi[i])[-1:]

    words = [w for t, w in table if t == "prefix"]
    for b, row in enumerate(words, h):
        i = phi[b]
        # The row selects one endpoint, then complete active or retired packets.
        ends = [j for j in (i, b) if G(j)[0] in row]
        assert len(ends) == 1
        anchor = ends[0]
        pos = row.index(G(anchor)[0])
        r = row[pos:] + row[:pos]
        assert r[:4] == G(anchor)
        k = 4
        while k < len(r):
            j = r[k][1] // 4
            block = arc(j) if max(j, phi[j]) < b else G(j) + G(phi[j])
            assert r[k : k + len(block)] == block
            k += len(block)
        assert len(r) >= 4 * min(i + 1, b - i)
    return sum(map(len, words))


if __name__ == "__main__":
    random = Random(727)
    for k in (1, 2, 3, 5):
        p = list(range(3 * k))
        random.shuffle(p)
        triples = [p[i : i + 3] for i in range(0, len(p), 3)]
        print(k, "oriented triples, prefix columns", verify(triples))
