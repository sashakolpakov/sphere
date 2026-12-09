"""Trace a mixed ear through the two candidate H-side register restorations."""
from verify_extended_owner_ear_fold import extended_page
from verify_forced_switch_port_order import actual, switch_at
from verify_inherited_paired_toggles import temporal_chart
from verify_open_pair_bridge import physical_edge, mate, switch
from verify_doubled_fan_pair_merger import join_named


def check():
    tri, rows, arms, _ = temporal_chart((True, False, True, False), opposite=True)
    for k in (1, 3):
        tri, rows = switch_at(tri, rows, arms, k, marked=True)
    tri, rows, banks, ears = extended_page(tri, rows, arms, 2, pillow_side=(False, True))
    pockets = {}
    for i in banks:
        z = next(iter(set(rows[i]) & set(ears)), None)
        if z is not None:
            e = physical_edge(tri, rows, i, 'V+', z)
            pockets.setdefault(e.index(), []).append(i)
    removed = set()
    for pair in pockets.values():
        original = pair[0]
        z, = set(rows[original]) & set(ears)
        kept = [i for i in range(len(rows)) if i not in removed]
        current = [rows[i] for i in kept]
        e = physical_edge(tri, current, kept.index(original), 'V+', z)
        assert e.degree() == 2 and tri.twoZeroMove(e) and tri.isSphere()
        removed.update(pair)
    rows = [r for i, r in enumerate(rows) if i not in removed]
    sites = (arms[2][0], arms[2][-1])
    corners = actual(tri)
    tips = []
    slots = []
    ends = []
    for j, (z, g) in enumerate(zip(ears, sites)):
        h = 'H'+g
        i, = [i for i, row in enumerate(rows) if set(row) == {z, h, 'A', 'C'}]
        tips.append(i)
        hv = corners[i][rows[i].index(h)]
        clocks = {co[row.index(g)] for co, row in zip(corners, rows) if {g, 'T+'} <= set(row)}
        linked = [(t, row.index(h), row.index(g)) for t, row in enumerate(rows)
                  if {h, g} <= set(row) and corners[t][row.index(h)] == hv]
        assert len(clocks) == 1 and linked
        assert {corners[t][gp] in clocks for t, _, gp in linked} == {j == 1}
        ends.append(linked[0])
        part = []
        for opp in ('C', 'A'):
            first = (i, rows[i].index(opp))
            part.append((first, mate(tri, first)))
        slots.append(part)
    assert len({physical_edge(tri, rows, i, 'A', 'C').index() for i in tips}) == 2
    for part in slots:
        for (i, face), _ in part:
            tri.tetrahedron(i).unjoin(face)
    assert tri.isBall()
    renames = {ears[0]: ears[1], 'H'+sites[0]: 'H'+sites[1]}
    for first, second in zip(*slots):
        for a, b in zip(first, reversed(second)):
            join_named(tri, rows, a, b, renames)
    assert tri.isSphere()
    num = actual(tri)
    hs, = {num[i][h] for i, h, _ in ends}
    assert [physical_edge(tri, rows, i, ears[j], 'H'+sites[j]).degree()
            for j, i in enumerate(tips)] == [3, 3]
    ports = [(i, rows[i].index(ears[j])) for j, i in enumerate(tips)]
    a = num[tips[0]][rows[tips[0]].index('A')]
    switch(tri, num, ports[0], ports[1], hs, a)
    assert tri.isSphere()
    trunk, = {physical_edge(tri, rows, i, 'A', 'C').index() for i in tips}
    after = actual(tri)
    assert len({after[i][h] for i, h, _ in ends}) == 2
    return dict(mixed_source_banks=('outward', 'clock'), crossed_HZ_degrees=(3, 3),
                final_AC_degree=tri.edge(trunk).degree(), final_H_daughters=2)


if __name__ == '__main__':
    print(check())
