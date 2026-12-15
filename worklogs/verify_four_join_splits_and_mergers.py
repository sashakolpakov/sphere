"""Replay four port pairings on a four-edge join, and compare the exact sphere signatures."""

from collections import defaultdict
from itertools import permutations

from verify_synchronized_temporal_writes import (
    R,
    edges_of,
    insert_cone,
    lift_banks,
    seed,
)
from verify_two_sweep_lens_collision import unique_face, vertex


def facet(tet_index, corners):
    opposite, = set(range(4)) - set(corners)
    return tet_index, opposite, corners


def rails(table, columns, site):
    return tuple(table.tetrahedron(columns[p, site]).edge(0, 1).index() for p in range(4))


def open_station_disk(table, columns, guards):
    """The two copies of the temporal path have opposite orientations."""
    first, second = guards
    assert rails(table, columns, first) == rails(table, columns, second)
    polygon, faces = [], []
    for p in range(3):
        for site, ends in ((first, (0, 1)), (second, (1, 0))):
            polygon.append((p + ends[0], p + ends[1], ('station', site)))
            faces.append(facet(columns[p, site], (*ends, 2)))
    return insert_cone(table, polygon, faces)


def glue_page_boundaries(table, columns, selected):
    """Glue the two ball boundaries and transport old tetrahedron indices."""
    cells = [[columns[p, site] for p in range(3)] for site in selected]
    deleted = set(cells[0] + cells[1])
    assert len(deleted) == 6
    materials = [{table.tetrahedron(c).vertex(v).index() for c in page for v in range(4)}
                 for page in cells]
    assert all(len(group) == 6 for group in materials)
    common = materials[0] & materials[1]
    assert common == {vertex(table, (cells[0][0], 0)), vertex(table, (cells[0][2], 1))}

    shores = []
    for bank, page in enumerate(cells):
        exposed = {}
        for p, c in enumerate(page):
            cell = table.tetrahedron(c)
            # Reversing the second spatial edge makes the boundary gluing orientable.
            labels = [p, p+1, 4+bank, 5-bank]
            for f in range(4):
                peer = cell.adjacentTetrahedron(f)
                if peer.index() in page:
                    continue
                key = tuple(sorted(labels[:f] + labels[f+1:]))
                assert key not in exposed
                gluing = cell.adjacentGluing(f)
                exposed[key] = peer.index(), [gluing[labels.index(q)] for q in key] + [gluing[f]]
        assert len(exposed) == 8
        shores.append(exposed)
    assert shores[0].keys() == shores[1].keys()
    for key, (left, a) in shores[0].items():
        right, b = shores[1][key]
        c, d = table.tetrahedron(left), table.tetrahedron(right)
        c.unjoin(a[3])
        d.unjoin(b[3])
        c.join(a[3], d, R.Perm4(*(b[a.index(i)] for i in range(4))))
    for c in sorted(deleted, reverse=True):
        table.removeSimplexAt(c)
    assert table.isValid() and table.isConnected() and table.isOrientable()
    def transport(c):
        return c - sum(h < c for h in deleted)

    return ({flag: transport(c) for flag, c in columns.items() if c not in deleted}, transport)


def merge_page_balls(table, columns, selected):
    columns, transport = glue_page_boundaries(table, columns, selected)
    assert table.countBoundaryComponents() == 2
    assert all(v.linkEulerChar() == 0 for v in table.vertices() if v.isIdeal())
    assert sum(v.isIdeal() for v in table.vertices()) == 2
    homology_check = R.Triangulation3(table)
    homology_check.simplifyToLocalMinimum()
    assert homology_check.homology().isFree(2)

    return columns, transport


def coupled_caps(table, surface):
    counts, incidences = edges_of(table, surface)
    assert len(counts) == 9 and set(counts.values()) == {2}
    assert all(len(group) == 1 for group in incidences.values())
    banks = lift_banks(table, surface)
    for (c, corners), _ in banks:
        table.tetrahedron(c).unjoin(corners[3])
    assert table.isConnected()
    assert sorted((b.eulerChar(), b.countTriangles()) for b in table.boundaryComponents()) == [(2, 6)]*2
    for side in (0, 1):
        cells = [table.newTetrahedron() for _ in range(3)]
        for i, cell in enumerate(cells):
            cell.join(2, cells[(i+1) % 3], R.Perm4(2, 3))
            for half in (0, 1):
                c, (z, x, y, f) = banks[2*i+half][side]
                perm = R.Perm4(z, f, x, y) if half == 0 else R.Perm4(f, z, y, x)
                cell.join(1-half, table.tetrahedron(c), perm)
    assert table.isValid() and table.isConnected() and table.isClosed() and table.isSphere()


def verify_matched_ports(table, columns, jobs):
    for left, right in jobs:
        c, d = columns[3, left], columns[3, right]
        # The original outside tetrahedra never belong to a deleted three-tetrahedron page.
        assert vertex(table, (c, 2)) == vertex(table, (d, 3))
        assert vertex(table, (c, 3)) == vertex(table, (d, 2))
        assert table.tetrahedron(c).edge(2, 3) == table.tetrahedron(d).edge(2, 3)


def construct(partners):
    blocks = 2 * len(partners)
    sites = 4*blocks + 2
    columns = {(p, i): p*sites+i for p in range(4) for i in range(sites)}
    table = seed(4, sites)
    assert table.isSphere()
    guards = 0, 2*blocks+1
    start = [1 + 4*b + int(b >= blocks//2) for b in range(blocks)]
    live = set(range(blocks))
    jobs = []
    for left, right in enumerate(partners):
        before = table.size()
        cone = open_station_disk(table, columns, guards)
        sides = [{rails(table, columns, start[b]+1)[:3] for b in live if (b < blocks//2) == bank}
                 for bank in (True, False)]
        assert len(sides[0]) == len(sides[1]) == 1
        first, = sides[0]
        second, = sides[1]
        assert all(a != b for a, b in zip(first, second, strict=True))

        a = guards[0]
        h = vertex(table, cone)
        k = vertex(table, (columns[0, a], 0))
        ell = vertex(table, (columns[2, a], 1))
        stations = [vertex(table, (columns[1, site], 2)) for site in guards]
        panels = [unique_face(table, (z, x, y)) for x, y in ((k, h), (h, ell)) for z in stations]
        # Two distinct outside rails can have the same material endpoints.
        panels.extend(facet(columns[3, site], (2, 0, 1)) for site in guards)
        selected = start[left]+1, start[right]+1
        columns, transport = merge_page_balls(table, columns, selected)
        surface = [(transport(c), opp, cs if i % 2 == 0 else (cs[0], cs[2], cs[1]))
                   for i, (c, opp, cs) in enumerate(panels)]
        coupled_caps(table, surface)
        assert table.size() == before + 12
        live -= {left, right}
        jobs.append(selected)
        verify_matched_ports(table, columns, jobs)

        for p in range(3):
            working = {table.tetrahedron(c).edge(0, 1).index() for (row, _), c in columns.items() if row == p}
            assert len(working) == 1
        outside = defaultdict(list)
        for (p, site), c in columns.items():
            if p == 3:
                outside[table.tetrahedron(c).edge(0, 1).index()].append(site)
        assert len(outside) == len(jobs) + 1
        assert list(range(2*blocks+1, sites)) in outside.values()
        guards = start[left], start[left]+3
    return table


def run():
    classes = defaultdict(list)
    for count, order in enumerate(permutations(range(4, 8)), 1):
        result = construct(order)
        assert result.size() == 184
        classes[result.isoSig()].append(order)
    assert sorted(map(len, classes.values())) == [12, 12]
    assert {frozenset(order[-1] for order in group) for group in classes.values()} == {
        frozenset((4, 7)), frozenset((5, 6)),
    }
    print(f'{count} right-bank permutations, four exact pairings per sphere, {len(classes)} unmarked signatures.')


if __name__ == '__main__':
    run()
