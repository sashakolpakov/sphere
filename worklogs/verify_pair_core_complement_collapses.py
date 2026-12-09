"""Clone the working complement of each private pair core, then collapse it.

This certifies local reductions, not an asymptotic sphere-count estimate.
"""
from collections import defaultdict

import regina as R

from verify_doubled_fan_pair_merger import (
    edge_inventory, join_named, labels_after_identifications,
)
from verify_private_pair_cores_in_cycle_join import matching_cores


def clone_complement(tri, names, old, mate, fresh):
    selected = {i for i, c in enumerate(names) if old in c and mate not in c}
    assert selected
    out = R.Triangulation3(tri)
    labels = [list(c) for c in names]
    crossing = []
    for i in selected:
        corner = names[i].index(old)
        labels[i][corner] = fresh
        tet = tri.tetrahedron(i)
        for f in range(4):
            if f == corner:
                continue
            j = tet.adjacentTetrahedron(f).index()
            if j not in selected:
                crossing.append((i, f, j, tet.adjacentGluing(f)[f]))
    assert len(crossing) == 4
    collars = []
    for i, f, j, g in crossing:
        a, b = [name for c, name in enumerate(names[i])
                if c != f and name != old]
        out.tetrahedron(i).unjoin(f)
        k = out.size()
        out.newTetrahedron()
        labels.append([old, fresh, a, b])
        collars.append(k)
        join_named(out, labels, (i, f), (k, 0))
        join_named(out, labels, (k, 1), (j, g))
    sides = defaultdict(list)
    for k in collars:
        for f in (2, 3):
            sides[tuple(sorted(labels[k][:f] + labels[k][f+1:]))].append((k, f))
    for group in sides.values():
        assert len(group) == 2
        join_named(out, labels, *group)
    assert out.size() == tri.size() + 4
    assert out.isValid() and out.isClosed() and out.isSphere()
    _, vertices = labels_after_identifications(out, labels)
    assert vertices[old] != vertices[fresh]
    return out, labels


def verify_records(tri, names, roles):
    for d, a, b, e, x, y in roles:
        inventory = edge_inventory(tri, names, a, b)
        assert len(inventory) == 1 and list(inventory.values()) == [4]
        ring = [d, x, e, y]
        actual = [frozenset(c) for c in names if a in c and b in c]
        expected = [frozenset([a, b, p, q])
                    for p, q in zip(ring, ring[1:] + ring[:1])]
        assert sorted(map(sorted, actual)) == sorted(map(sorted, expected))
    for j in range(2 * len(roles)):
        assert len(edge_inventory(tri, names, f'u{j}', f'u{(j+1) % (2*len(roles))}')) == 1


def collapse_named(tri, names, a, b):
    inventory = edge_inventory(tri, names, a, b)
    assert len(inventory) == 1, (a, b, inventory)
    index, degree = next(iter(inventory.items()))
    if not tri.hasCollapseEdge(tri.edge(index)):
        return None, None, degree
    for i, tet in enumerate(tri.tetrahedra()):
        tet.setDescription(str(i))
    assert tri.collapseEdge(tri.edge(index))
    labels = [[b if v == a else v for v in names[int(tet.description())]]
              for tet in tri.tetrahedra()]
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    labels_after_identifications(tri, labels)
    return tri, labels, degree


def check(pairs, return_state=False):
    tri, names, roles = matching_cores(pairs)
    initial = tri.size()
    steps = []
    for i, (d, a, b, e, x, y) in enumerate(roles):
        for v, mate in ((a, b), (b, a)):
            fresh = 'working.' + v
            before = tri.size()
            tri, names = clone_complement(tri, names, v, mate, fresh)
            verify_records(tri, names, roles)
            reduced, labels, degree = collapse_named(tri, names, fresh, d)
            if reduced is None:
                return dict(initial=initial, reached=tri.size(), failed=(v, d),
                            degree=degree, steps=steps)
            tri, names = reduced, labels
            verify_records(tri, names, roles)
            steps.append(dict(row=i, end=v, removed=degree,
                              before=before, after=tri.size()))
    result = dict(initial=initial, final=tri.size(), steps=steps)
    if return_state:
        return tri, names, roles, result
    return result


if __name__ == '__main__':
    print(check([(0, 5), (1, 7), (2, 4), (3, 6)]))
