"""Occurrence-level certificate for persistent source splits and a whole B clone.

This checks relative local operations, including boundary self-identifications
of the parameter B-link disk. It is not a sphere-count growth experiment.
"""
from collections import defaultdict

import regina as R

from verify_doubled_fan_pair_merger import (
    from_cells, join_named, labels_after_identifications, replace_patch,
)


def find_cells(names, wanted):
    wanted = {frozenset(c) for c in wanted}
    found = [i for i, c in enumerate(names) if frozenset(c) in wanted]
    assert len(found) == len(wanted), (len(found), len(wanted))
    return found


def initial():
    poles = ['A', 'Up', 'B', 'Um', 'C']
    rim = [f'x{i}' for i in range(10)]
    cells = [[a, b, x, y]
             for a, b in zip(poles, poles[1:] + poles[:1])
             for x, y in zip(rim, rim[1:] + rim[:1])]
    tri = from_cells(cells)
    assert tri.isSphere()
    return tri, cells, rim[1:9]


def insert_chip(tri, names, path, owner):
    pairs = list(zip(path, path[1:]))
    old = [[u, 'B', a, b] for u in ('Up', 'Um') for a, b in pairs]
    disk = [[owner, a, b] for a, b in pairs]
    disk += [['B', owner, path[0]], ['B', owner, path[-1]]]
    new = [[u, *face] for u in ('Up', 'Um') for face in disk]
    before = tri.size()
    tri, names, _ = replace_patch(tri, names, find_cells(names, old), new)
    assert tri.size() == before + 4 and tri.isSphere()
    return tri, names


def split_chip(tri, names, owner, path, pivot, left, right):
    j = path.index(pivot)
    assert 0 < j < len(path) - 1
    lp, rp = path[:j+1], path[j:]
    old = [[u, owner, a, b] for u in ('Up', 'Um')
           for a, b in zip(path, path[1:])]
    fine = [[left, a, b] for a, b in zip(lp, lp[1:])]
    fine += [[right, a, b] for a, b in zip(rp, rp[1:])]
    central = [[owner, left, path[0]], [owner, left, pivot],
               [owner, right, pivot], [owner, right, path[-1]]]
    before = tri.size()
    tri, names, _ = replace_patch(
        tri, names, find_cells(names, old),
        [[u, *face] for u in ('Up', 'Um') for face in fine + central])
    assert tri.size() == before + 8 and tri.isSphere()

    chain = [path[0], left, pivot, right, path[-1]]
    fan = [['B', a, b] for a, b in zip(chain, chain[1:])]
    for u in ('Up', 'Um'):
        old = [[u, 'B', owner, path[0]], [u, 'B', owner, path[-1]]]
        old += [[u, *face] for face in central]
        new = [[tip, *face] for tip in (u, owner) for face in fan]
        tri, names, _ = replace_patch(tri, names, find_cells(names, old), new)
        assert tri.isSphere()
    assert tri.size() == before + 12
    return tri, names, lp, rp


def edge_ref(tri, names, a, b):
    refs = []
    edges = set()
    for i, cell in enumerate(names):
        if a in cell and b in cell:
            ca, cb = cell.index(a), cell.index(b)
            edge = R.Edge3.edgeNumber[ca][cb]
            refs.append((i, edge))
            edges.add(tri.tetrahedron(i).edge(edge).index())
    assert len(edges) == 1, (a, b, edges)
    return refs


def clone_selected_cone(tri, names, selected):
    """Retain EVERY old base face pairing, including selected-to-selected ones."""
    selected = set(selected)
    out = R.Triangulation3(tri)
    labels = [list(c) for c in names]
    crossing = []
    internal_base_pairs = set()
    for i in selected:
        bc = names[i].index('B')
        labels[i][bc] = 'Bprivate'
        tet = tri.tetrahedron(i)
        for f in range(4):
            other = tet.adjacentTetrahedron(f).index()
            if f == bc:
                if other in selected:
                    internal_base_pairs.add(tuple(sorted((i, other))))
                continue
            if other not in selected:
                crossing.append((i, f, other, tet.adjacentGluing(f)[f]))
    assert len(crossing) == 4
    assert internal_base_pairs  # The source-record base quotient is exercised.

    collars = []
    for i, f, j, g in crossing:
        a, b = [name for c, name in enumerate(names[i])
                if c != f and name != 'B']
        out.tetrahedron(i).unjoin(f)
        k = out.size()
        out.newTetrahedron()
        labels.append(['B', 'Bprivate', a, b])
        collars.append(k)
        join_named(out, labels, (i, f), (k, 0))
        join_named(out, labels, (k, 1), (j, g))
    sides = defaultdict(list)
    for k in collars:
        for f in (2, 3):
            key = tuple(sorted(labels[k][:f] + labels[k][f+1:]))
            sides[key].append((k, f))
    for group in sides.values():
        assert len(group) == 2
        join_named(out, labels, *group)

    assert out.isValid() and out.isClosed() and out.isOrientable()
    assert out.isSphere() and out.size() == tri.size() + 4
    _, vertices = labels_after_identifications(out, labels)
    assert vertices['B'] != vertices['Bprivate']

    # Literal maps on every base face, even those paired inside the support.
    for i in selected:
        f = names[i].index('B')
        assert (out.tetrahedron(i).adjacentTetrahedron(f).index()
                == tri.tetrahedron(i).adjacentTetrahedron(f).index())
        assert (out.tetrahedron(i).adjacentGluing(f)
                == tri.tetrahedron(i).adjacentGluing(f))
    return out, labels, len(internal_base_pairs)


def check():
    tri, names, path = initial()
    start = tri.size()
    tri, names = insert_chip(tri, names, path, 'm')
    active = {'m': path}
    owners = {'m'}
    records = []
    for owner, pivot, left, right in [
        ('m', 'x4', 'mL', 'mR'),
        ('mL', 'x2', 'mLL', 'mLR'),
        ('mR', 'x6', 'mRL', 'mRR'),
        ('mLR', 'x3', 'mLRL', 'mLRR'),
    ]:
        tri, names, lp, rp = split_chip(
            tri, names, owner, active.pop(owner), pivot, left, right)
        active[left], active[right] = lp, rp
        owners.update((left, right))
        records.extend([(owner, left), (owner, right), (owner, pivot)])
        for a, b in records:
            edge_ref(tri, names, a, b)

    selected = [i for i, cell in enumerate(names)
                if 'B' in cell and owners.intersection(cell)]
    assert len(selected) == 4 + 12 * 4
    refs = {pair: edge_ref(tri, names, *pair) for pair in records}
    old_degree = {pair: tri.tetrahedron(rr[0][0]).edge(rr[0][1]).degree()
                  for pair, rr in refs.items()}
    old_size = tri.size()
    out, labels, paired_bases = clone_selected_cone(tri, names, selected)
    for pair, rr in refs.items():
        new_ids = {out.tetrahedron(i).edge(e).index() for i, e in rr}
        assert len(new_ids) == 1
        assert out.tetrahedron(rr[0][0]).edge(rr[0][1]).degree() == old_degree[pair]
        assert edge_ref(out, labels, *pair) == rr
    for owner, live in active.items():
        wanted = [[u, owner, a, b] for u in ('Up', 'Um')
                  for a, b in zip(live, live[1:])]
        find_cells(labels, wanted)
    return dict(initial=start, after_splits=old_size, after_clone=out.size(),
                source_splits=4, retained_records=len(records),
                selected_B_cells=len(selected), boundary_self_pairings=paired_bases)


if __name__ == '__main__':
    print(check())
