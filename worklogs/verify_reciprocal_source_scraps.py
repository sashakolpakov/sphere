"""Occurrence checks for repeated writes that retire one private target packet each."""
from verify_nested_pair_register_reset import (
    ed, faces, getface, hub_at, new_pair, point, rails, ring, split, transfer, word,
)


def cyclically_equal(a, b):
    if not a:
        return not b
    for orient in (b, list(reversed(b))):
        j = orient.index(a[0])
        if a == orient[j:] + orient[:j]:
            return True
    return False


def check(requests, layout=None):
    n = len(requests)
    source = [[s + str(i) for s in ("s", "p", "t", "e")] for i in range(n)]
    packets = [[s + str(i) for s in ("a", "x", "c")] for i in range(n)]
    right = ["R" + str(i) for i in range(n)]
    names = sum(source + packets, []) + right if layout is None else list(layout)
    ports = {name: (2 * i + 1, 0, 1) for i, name in enumerate(names)}
    t = ring(len(names))
    active = (0, 2)
    backing = (0, 3)
    unused = set(names)
    archived = []
    ordered = {name: ports[name] for name in right}
    for stage, (packet, index) in enumerate(requests):
        sour = source[stage]
        left, x, last = packets[packet]
        y = right[index]
        view = word(t, {k: ports[k] for k in sour + [x, y]}, active)
        i = view.index(sour[0])
        view = view[i:] + view[:i]
        if view[1] != sour[1]:
            view = [view[0]] + view[:0:-1]
        assert view[:4] == sour
        earlier, later = view[4:]
        d0, p, q, d1 = [ports[k] for k in sour]
        w1, hubs, _ = split(t, [p, ports[later]], active)
        inside = hub_at(t, q, hubs)
        outside, = [h for h in hubs if point(t, *h) != point(t, *inside)]
        assert point(t, *inside) == point(t, *hub_at(t, ports[earlier], hubs))
        w2, donors, _ = split(t, [q, ports[earlier]], inside)
        candidates = []
        for donor in donors:
            cell, corner = donor
            k, = [j for j in range(4) if point(t, cell, j) == point(t, 0, 0)]
            axis = ed(t, cell, k, corner)
            if faces(t, axis, point(t, *w1)) and faces(t, axis, point(t, *w2)):
                candidates.append((donor, axis))
        (middle, axis), = candidates
        other, = [h for h in donors if point(t, *h) != point(t, *middle)]
        physical_pair = new_pair(t, axis, w1, w2)
        pool, branches, _ = split(t, [d0, d1], backing)
        long = hub_at(t, ports[x], branches)
        transfer(t, d0, pool, outside)
        transfer(t, d1, pool, other)
        active, branches, _ = split(t, [ports[left], ports[last]], long)
        backing = hub_at(t, ports[y], branches)
        short = hub_at(t, ports[x], branches)
        assert point(t, *short) != point(t, *backing)
        tips = [hub_at(t, ports[g], [pool, middle]) for g in (left, last)]
        assert point(t, *tips[0]) != point(t, *tips[1])
        transfer(t, ports[left], active, tips[0])
        transfer(t, ports[last], active, tips[1])
        archived.append((earlier, w2, later, w1, physical_pair, x, short))
        # Old source faces are inserted in target order on the unpillowed pole.
        scraps = sum([[s[1], s[2]] for s in source], []) + right
        rows = chart_rows(t, ports, scraps, (1, 2))
        assert len(rows) == 1
        expected = sum([[s[1], s[2]] for s in source[stage + 1:]], [])
        for target_index, target_name in enumerate(right):
            expected.append(target_name)
            for old_stage, (_, old_target) in enumerate(requests[:stage + 1]):
                if old_target == target_index:
                    expected.extend([source[old_stage][2], source[old_stage][1]])
        assert cyclically_equal(rows[0][1], expected), (stage, rows, expected)
        unused.difference_update(sour + packets[packet] + [y])
        assert len({rails(t, ports[k], active) for k in unused}) <= 1
        assert cyclically_equal(word(t, ordered, backing), right)
        for a, u, b, v, edge, xx, cap in archived:
            getface(t, ports[a], u)
            getface(t, ports[b], v)
            assert {point(t, edge[0], j) for j in edge[1:]} == {point(t, *u), point(t, *v)}
            getface(t, ports[xx], cap)
            assert not faces(t, ed(t, *ports[xx]), point(t, *backing))
    assert t.isValid() and t.isSphere()
    assert t.size() == 2 * len(names) + 18 * n
    return t, ports, source, packets, right, active, backing, archived


def chart_rows(t, ports, labels, axis_slots):
    groups={}
    for name in labels:
        i=ports[name][0]
        ax=ed(t,i,*axis_slots).index()
        tri=t.tetrahedron(i).triangle(3).index()
        groups.setdefault(ax,{}).setdefault(tri,[]).append(name)
    result=[]
    for ax, faceset in groups.items():
        row=[]
        for e in t.edge(ax).embeddings():
            f=e.simplex().triangle(e.vertices()[3]).index()
            if f in faceset: row.extend(faceset[f])
        result.append((ax,row))
    return result

if __name__ == "__main__":
    fixtures = [
        [(2, 4), (0, 1), (3, 2), (4, 0), (1, 3)],
        [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)],
        [(0, 4), (1, 3), (2, 2), (3, 1), (4, 0)],
        [(4, 2), (1, 5), (5, 0), (2, 4), (0, 1), (3, 3)],
    ]
    for requests in fixtures:
        t, *_ = check(requests)
        print(f"{len(requests)} writes, {t.size()} tetrahedra: target-order scrap invariant checked at every stage")

    substitutions = [
        ("s0 p0 t0 e0 A1 A2 a0 x0 c0 B1 B2 R0 C1 C2",
         "s0 A1 A2 a0 B1 B2 R0 t0 c0 x0 e0 p0 C1 C2"),
        ("s0 p0 t0 e0 A1 A2 c0 x0 a0 B1 B2 R0 C1 C2",
         "s0 A1 A2 c0 B1 B2 R0 t0 a0 x0 e0 p0 C1 C2"),
        ("s0 p0 t0 e0 A1 A2 R0 B1 B2 a0 x0 c0 C1 C2",
         "s0 A1 A2 R0 e0 p0 c0 x0 t0 B1 B2 a0 C1 C2"),
        ("s0 p0 t0 e0 A1 A2 R0 B1 B2 c0 x0 a0 C1 C2",
         "s0 A1 A2 R0 e0 p0 a0 x0 t0 B1 B2 c0 C1 C2"),
    ]
    for before, after in substitutions:
        layout = before.split()
        t, ports, *_ = check([(0, 0)], layout)
        rows = chart_rows(t, ports, layout, (1, 2))
        assert len(rows) == 1
        got = rows[0][1]
        start = got.index("s0")
        assert got[start:] + got[:start] == after.split(), (before, got, after)
    print("four local cyclic-word substitutions checked with ordered two-token intervening blocks")
