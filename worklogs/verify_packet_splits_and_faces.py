"""Check splitting at L slots, root faces, and partial registration recovery."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_five_directed_returns import parts
from verify_modular_edge_phases import rank
from verify_packet_clock_and_steps import chords, reduced, relations, rule
from verify_residue_complements import clock, cycles, from_cycles, inv, mul, prefix
from verify_three_active_roles import ids, two


def blocks(b):
    """Read the local order from the clock record alone, immediately after R."""
    m = len(b) // 2
    for row in cycles(inv(b)):
        rs = [x for x in row if x >= m]
        assert len(rs) <= 1
        if len(row) == 1:
            continue
        if not rs:
            yield row, None
        else:
            k = row.index(rs[0])
            yield row[k + 1 :] + row[:k], rs[0] - m


def cut(s, tips, reverse=False):
    out = list(s)
    si = inv(s)
    for j, a in enumerate(tips):
        out[si[a]] = tips[(j + (1 if reverse else -1)) % len(tips)]
    return tuple(out)


def recover(s, b):
    for tips, _ in reversed(list(blocks(b))):
        s = cut(s, tips, reverse=True)
    return s


def assignments(s, b, v):
    """All S3 solutions with last-in-list pins, enumerating only free B classes."""
    n = len(s)
    p = ids(s)
    free = list(range(n))
    for i, j in enumerate(b):
        a, z = free[i % n], free[j % n]
        free = [z if x == a else x for x in free]
    one = tuple(range(3))
    fixed = {free[row[-1]]: one for row in cycles(s)}
    unpinned = sorted(set(free) - set(fixed))
    out = set()
    for xs in product(permutations(one), repeat=len(unpinned)):
        labels = fixed | dict(zip(unpinned, xs, strict=True))
        a = tuple(labels[f] for f in free)
        d = tuple(mul(a[i], inv(a[(i + 1) % n])) for i in range(n))
        if all(d[i] == d[j] for i, j in enumerate(v)):
            out.add(a)
    assert all(p[i] == p[b[i] % n] for i in range(n))
    return out


def normalize(s, a, pins=()):
    out = list(a)
    for row in cycles(s):
        pivot = next((j for j in row if j in pins), row[-1])
        g = inv(a[pivot])
        for i in row:
            out[i] = mul(g, a[i])
    return tuple(out)


def split(s, b, v, stats, groups=False):
    assert rule(s, b, v)
    n = len(s)

    def full(h, z):
        return rank(relations(h, z, v, [r[-1] for r in cycles(h)])) == n

    good = full(s, b)
    current = s
    links = b
    for tips, r in blocks(b):
        if r is not None and current[r] != tips[0]:
            assert not good
            stats["isolated_gap"] += 1
            return
        if len(tips) == 1:
            continue
        new = cut(current, tips)
        new_b = list(links)
        for j in tips:
            new_b[j] = j
        if r is not None:
            new_b[n + r], new_b[tips[-1]] = tips[-1], n + r
            assert new[r] == tips[-1]
        new_b = tuple(new_b)
        assert rule(new, new_b, v)
        assert len(cycles(new)) == len(cycles(current)) + len(tips) - 1
        assert full(new, new_b) == good
        if groups:
            old_set = assignments(current, links, v)
            new_set = assignments(new, new_b, v)
            assert {normalize(new, a) for a in old_set} == new_set

            def merge(a, current=current, new=new, tips=tips):
                return normalize(current, normalize(new, a, tips))

            assert {merge(a) for a in new_set} == old_set
            assert all(merge(normalize(new, a)) == a for a in old_set)
            assert all(normalize(new, merge(a)) == a for a in new_set)
            stats["gauge_solutions"] += len(old_set)
        current, links = new, new_b
        stats["mixed" if r is not None else "left"] += 1
    assert recover(current, b) == s
    for tips, r in blocks(links):
        assert r is not None and len(tips) == 1 and current[r] == tips[0]

    # A packet without a missing adjacency has one redundant equation.
    cuts = {i for i in range(n) if links[n + i] == n + i}
    for row in cycles(current):
        if cuts.isdisjoint(row):
            cuts.add(row[0])
    u = list(current)
    for row in cycles(current):
        ends = [i for i in row if i in cuts]
        for i, j in enumerate(ends):
            u[j] = current[ends[i - 1]]
    u = tuple(u)
    assert reduced(current, u, v)
    assert full(current, chords(current, u, cuts)) == good
    if good:
        assert len(cycles(u)) + len(cycles(v)) == n + len(cycles(current))
        stats["full"] += 1


def induced(p, names):
    names = tuple(names)
    where = {a: i for i, a in enumerate(names)}
    return tuple(where[p[i]] for i in names)


def faces(s, u, v, l, cuts, stats):
    x = mul(inv(v), l)
    face = ids(x)
    starts = {u[i] for i in cuts}
    iv = inv(v)
    chosen = set()
    for vertex in parts(v, l):
        n = len(vertex)
        base = set(vertex)
        row = next(row for row in cycles(s) if vertex[0] in row)
        index = {a: i for i, a in enumerate(vertex)}
        slots = []
        for i in row:
            if i in base:
                slots.append(index[i])
            if u[i] in base:
                slots.append(n + index[u[i]])
        r = from_cycles([slots])
        a = two(induced(v, vertex), inv(induced(l, vertex)))
        j = tuple((i + n) % (2 * n) for i in range(2 * n))
        w = mul(a, j)
        assert prefix(a, r) and prefix(j, r)
        assert prefix(mul(r, j), w)
        assert len(cycles(w)) == len({face[i] for i in vertex})
        assert all(w[w[i + n]] == n + index[inv(x)[k]] for i, k in enumerate(vertex))
        roots = {face[iv[i]] for i in starts & base}
        if not roots:
            assert len(cycles(w)) == 1
            roots = {face[vertex[0]]}
        assert len(roots) == 1
        root = roots.pop()
        assert {face[i] for i in vertex} - {root} <= {face[i] for i in starts & base}
        chosen.add(root)
        # The dual loops are precisely the marked within-X V arrows.
        loops = list(range(2 * n))
        for i, k in enumerate(vertex):
            if face[k] == face[iv[k]]:
                loops[n + i], loops[i] = i, n + i
        assert prefix(tuple(loops), w)
        stats["vertices"] += 1
    return chosen


def intra(v, x, phi):
    f = ids(x)
    return {(phi[i], phi[j]) for i, j in enumerate(v) if f[i] == f[j]}


def registrations(d, v, l, x, free, rng, stats):
    """Try all completions on up to seven free sites after independent renaming."""
    m = len(d)
    face = ids(x)
    hidden = sorted(i for i in range(m) if face[i] in free)
    if not hidden:
        return
    phi = tuple(rng.sample(range(m), m))
    dd, xx = [mul(phi, a, inv(phi)) for a in (d, x)]
    marked = intra(v, x, phi)
    for perm in permutations(hidden):
        test = list(phi)
        for i, j in zip(hidden, perm, strict=True):
            test[i] = phi[j]
        test = tuple(test)
        if mul(test, x) != mul(xx, test) or intra(v, x, test) != marked:
            continue
        moved = {i for i in range(m) if phi[i] != test[i]}
        other = mul(inv(test), dd, test)
        if moved:
            stats["wrong_registrations"] += 1
            # At least one odd square prevents a second registration.
            assert any(
                len([k for k in (i, v[i], d[i], d[v[i]]) if k in moved]) % 2
                for i in range(m)
            )
        assert (mul(other, v) == mul(l, other)) == (not moved)


def check(s, u, v, cuts, rng, stats):
    assert reduced(s, u, v)
    m = len(s)
    d = mul(u, clock(m))
    l = mul(d, v, inv(d))
    x = mul(inv(v), l)
    roots = faces(s, u, v, l, cuts, stats)
    face = ids(x)
    sizes = Counter(face)
    assert rank(relations(s, chords(s, u, cuts), v, [r[0] for r in cycles(s)])) == m
    o = len(parts(d, v))
    assert len(sizes) - len(roots) <= o - 1
    for component in parts(d, v):
        n = len(component)
        residual = {face[i] for i in component} - roots
        t = len(residual)
        adj = {i: set() for i in residual}
        for i in component:
            a, b = face[i], face[v[i]]
            if a != b and a in residual and b in residual:
                adj[a].add(b)
                adj[b].add(a)
        e = sum(map(len, adj.values())) // 2
        assert e <= n - 2 * t
        singleton = {j for j in residual if sizes[j] == 1}
        assert all(not (adj[i] & singleton) for i in singleton)
        left = set(residual)
        free = set()
        while left:
            k = min(left, key=lambda i: len(adj[i] & left))
            free.add(k)
            left -= {k} | adj[k]
        assert e >= 3 * t - 6 * len(free)
        assert 6 * (t - len(free)) <= n + t
        if free:
            stats["nonroot_faces"] += t
            for trial in (free, singleton):
                chosen = set()
                for j in sorted(trial):
                    if sum(sizes[k] for k in chosen) + sizes[j] <= 7:
                        chosen.add(j)
                registrations(d, v, l, x, chosen, rng, stats)
    # Check simultaneously withholding all nonroot singleton faces across components.
    single = [i for i in sizes if i not in roots and sizes[i] == 1]
    registrations(d, v, l, x, single[:6], rng, stats)
    selected = []
    for f in sorted(set(sizes) - roots):
        if (
            all(face[v[i]] not in selected for i in range(m) if face[i] == f)
            and all(face[v[i]] != f for i in range(m) if face[i] in selected)
            and sizes[f] + sum(sizes[k] for k in selected) <= 6
        ):
            selected.append(f)
    registrations(d, v, l, x, selected, rng, stats)


def split_tests(stats):
    # Generate the two types of local sector cuts on three visits.
    for n in (2, 3):
        for b in permutations(range(2 * n)):
            if any(sum(i >= n for i in row) > 1 for row in cycles(b)):
                continue
            for s in permutations(range(n)):
                for v in permutations(range(n)):
                    if rule(s, b, v):
                        split(s, b, v, stats, groups=True)
    # A mixed block whose right end closes against the last L. A second
    # block is nested inside one of the intervals.
    b = from_cycles([(0, 9, 3), (1, 2)] + [(i,) for i in range(4, 9)])
    split(clock(5), b, tuple(range(5)), stats, groups=True)
    # Many nested cuts on one packet.
    for n in range(4, 25):
        s = clock(n)
        b = from_cycles([tuple(reversed(range(n)))] + [(n + i,) for i in range(n)])
        split(s, b, tuple(range(n)), stats)
        b = from_cycles(
            [(i, n - 1 - i) for i in range(n // 2)]
            + ([(n // 2,)] if n % 2 else [])
            + [(n + i,) for i in range(n)]
        )
        split(s, b, tuple(range(n)), stats)
    # Cross-packet differences with noncommuting labels.
    s = from_cycles([(0, 2, 4, 6), (1, 3, 5, 7)])
    b = from_cycles([(0, 4)] + [(i,) for i in range(16) if i not in (0, 4)])
    v = from_cycles([(0, 2)] + [(i,) for i in range(8) if i not in (0, 2)])
    split(s, b, v, stats, groups=True)
    new = cut(s, (0, 4))
    # An explicit distinction between the allowed left action and
    # right translation with independently chosen packet factors.
    a = next(a for a in assignments(s, b, v) if mul(a[0], a[2]) != mul(a[2], a[0]))
    right = tuple(mul(z, inv(a[2])) if i in (0, 2) else z for i, z in enumerate(a))
    assert mul(right[0], inv(right[1])) != mul(right[2], inv(right[3]))
    left = normalize(new, a)
    assert mul(left[0], inv(left[1])) == mul(left[2], inv(left[3]))


def face_tests(stats, rng):
    good = [
        ((3, 2, 4, 1, 0), (4, 2, 1, 3, 0), (0, 2, 1, 4, 3)),
        ((4, 1, 3, 5, 2, 0), (5, 1, 3, 2, 4, 0), (0, 1, 3, 2, 5, 4)),
        ((2, 1, 3, 0), (0, 1, 3, 2), (0, 1, 3, 2)),
    ]
    for s, u, v in good:
        cuts = {i for i in range(len(s)) if u[i] != s[i] or i == u[i]}
        check(s, u, v, cuts, rng, stats)

    # Check a component in isolation with two nonroot singleton faces.
    # The incidence rows are xxy and xy, and the X root is (0,1,4).
    d = from_cycles([(0, 1, 3), (2, 4)])
    v = from_cycles([(0, 1, 2), (3, 4)])
    l = mul(d, v, inv(d))
    x = mul(inv(v), l)
    assert cycles(x) == ((0, 1, 4), (2,), (3,))
    registrations(d, v, l, x, (2, 3), rng, stats)

    # The growing example from the component-tree note has multiple copies
    # with indistinguishable unmarked X faces.
    for count in (1, 2, 4, 6):

        def block(j, *sites):
            return tuple(8 * j + i for i in sites)

        def triple(*sites, count=count):
            return from_cycles(
                [block(j, *sites) for j in range(count)]
                + [
                    block(j, i)
                    for j in range(count)
                    for i in range(8)
                    if i not in sites
                ]
            )

        d, v = triple(0, 1, 2), triple(2, 1, 3)
        long = tuple(i for j in range(count) for i in block(j, 1, 5))
        u = from_cycles(
            [long]
            + [r for j in range(count) for r in (block(j, 0, 7, 3, 4), block(j, 2, 6))]
        )
        s = from_cycles(
            [
                long
                + tuple(
                    i
                    for j in reversed(range(count))
                    for i in block(j, 3, 4, 0, 7, 6, 2)
                )
            ]
        )
        (order,) = cycles(mul(inv(u), d))
        cuts = {inv(order)[j] for j in range(len(s)) if u[j] != s[j]}
        check(*(mul(inv(order), p, order) for p in (s, u, v)), cuts, rng, stats)


def main():
    stats = Counter()
    split_tests(stats)
    face_tests(stats, Random(456298))
    assert stats["mixed"] and stats["left"] and stats["nonroot_faces"]
    assert stats["wrong_registrations"]
    print(dict(stats))


if __name__ == "__main__":
    main()
