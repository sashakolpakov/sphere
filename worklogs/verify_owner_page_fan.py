"""Check the physical two-tetrahedron filling at the two indexed owner pages."""

from itertools import combinations

import regina as R
from verify_closed_seed_pair_cleanup import named_edge, write_seed_pair
from verify_owner_merger_reset import build_reset
from verify_owner_pair_compression import compress_owner_path


def orientations(tri):
    signs = {}
    for root in tri.tetrahedra():
        if root.index() in signs:
            continue
        signs[root.index()] = 1
        pending = [root]
        while pending:
            tet = pending.pop()
            for facet in range(4):
                other = tet.adjacentTetrahedron(facet)
                if other is None:
                    continue
                expected = -signs[tet.index()] * tet.adjacentGluing(facet).sign()
                if other.index() in signs:
                    assert signs[other.index()] == expected
                else:
                    signs[other.index()] = expected
                    pending.append(other)
    return signs


def insert_cycle_fan(tri, face_orders):
    """Attach the join of a new edge with the coherently directed link cycle."""
    signs = orientations(tri)
    out = R.Triangulation3(tri)
    banks = []
    # Corner numbers refer to the unchanged input, even after the first face is cut.
    for face, vertices in face_orders:
        emb = face.embedding(0)
        old, facet = emb.simplex(), emb.face()
        tet = out.tetrahedron(old.index())
        mate, gluing = tet.adjacentTetrahedron(facet), tet.adjacentGluing(facet)
        order = [next(i for i in range(4) if i != facet and old.vertex(i).index() == vertex)
                 for vertex in vertices]
        bank = [(tet, order, facet), (mate, [gluing[i] for i in order], gluing[facet])]
        if signs[tet.index()] * R.Perm4(*order, facet).sign() == -1:
            bank.reverse()
        banks.append(bank)
        tet.unjoin(facet)
    caps = [out.newTetrahedron() for _ in banks]  # V_-, V_+, rim_i, rim_{i+1}
    for i, tet in enumerate(caps):
        tet.join(2, caps[(i + 1) % len(caps)], R.Perm4(2, 3))
    for tet, bank in zip(caps, banks):
        for end, (neighbour, order, facet) in enumerate(bank):
            mapping = [None, None, order[1], order[2]]
            mapping[end], mapping[1-end] = order[0], facet
            tet.join(1-end, neighbour, R.Perm4(*mapping))
    return out


def face_edge(face, u, v):
    return face.edge(next(i for i in range(3) if face.vertex(i).index() not in (u, v)))


def native_owner_fill(data, first):
    tri = data['tri']
    v, = (vertex.index() for vertex in tri.vertices() if vertex.isIdeal())
    b, owner = data['b'], data['owners'][first]
    pair = [f for f in tri.triangles() if {f.vertex(i).index() for i in range(3)} == {v, b, owner}]
    assert len(pair) == 2
    for endpoint in (b, owner):
        assert face_edge(pair[0], v, endpoint) == face_edge(pair[1], v, endpoint)
    assert face_edge(pair[0], b, owner) != face_edge(pair[1], b, owner)
    return insert_cycle_fan(tri, [(pair[0], [v, b, owner]), (pair[1], [v, owner, b])])


def copy_seeds(data, out):
    return {i: ({key: out.tetrahedron(t.index()) for key, t in cells.items()}, labels)
            for i, (cells, labels) in data['live_seeds'].items()}


def owner_pages(data, out, count):
    rails = {i: set() for i in range(count)}
    for old_id, tet in data['kept'].items():
        labels = data['labels'][old_id]
        if 'b' not in labels or 'V' not in labels:
            continue
        rail = out.tetrahedron(tet.index()).edge(R.Edge3.edgeNumber[labels.index('b')][labels.index('V')])
        for label in labels:
            if label.startswith('g'):
                rails[int(label[1:])].add(rail.index())
    return rails


def check(count, left, right, slit_side, second_pairs=None):
    data = build_reset(count, left, right, slit_side=slit_side)
    out = native_owner_fill(data, left)
    assert out.size() == data['tri'].size() + 2
    assert out.isValid() and out.isOrientable() and out.isClosed()
    assert len(out.triangulateComponents()) == 2
    assert all(piece.isSphere() for piece in out.triangulateComponents())
    seeds = copy_seeds(data, out)
    active, = {named_edge(seed, 'S1', 'b', '1').index() for seed in seeds.values()}
    for seed in seeds.values():
        assert named_edge(seed, 'S2', 'b', '2').index() == active
        assert named_edge(seed, 'R', 'Z', 'X').degree() == 1
    by_owner = owner_pages(data, out, count)
    for i, rails in by_owner.items():
        if i in (left, right):
            assert active in rails and len(rails) == 2
        elif left < i < right:
            assert active not in rails and len(rails) == 1
        else:
            assert rails == {active}
    # The native reference edges, including all four selected-owner germs, survive.
    handles = {f'g{i}': [] for i in range(count)}
    for old_id, tet in data['kept'].items():
        labels = data['labels'][old_id]
        if 'a' in labels and 'H' in labels:
            for i, label in enumerate(labels):
                if label in handles:
                    handles[label].append((tet.index(), i))
    def owner_readout(triangulation):
        reads = [{triangulation.tetrahedron(t).vertex(corner).index() for t, corner in germs}
                 for germs in handles.values()]
        assert all(len(r) == 1 for r in reads)
        assert reads[left] == reads[right] and len(set.union(*reads)) == count-1
    owner_readout(out)
    for i, j in combinations(seeds, 2) if second_pairs is None else second_pairs:
        twice = R.Triangulation3(out)
        second = copy_seeds(data, twice)
        # Save native handles before Regina deletes/reindexes tetrahedra.
        reference = [[(twice.tetrahedron(t), corner) for t, corner in handles[f'g{k}']]
                     for k in range(count)]
        write_seed_pair(twice, second[i], second[j])
        rank = compress_owner_path(twice, second[i], second[j])
        assert rank.edge(0).degree() == 1
        assert {rank.vertex(k).index() for k in range(2)} == {
            reference[q][0][0].vertex(reference[q][0][1]).index() for q in (i, j)}
        assert reference[left][0][0].vertex(reference[left][0][1]) == reference[right][0][0].vertex(reference[right][0][1])
        assert all(piece.isSphere() for piece in twice.triangulateComponents())
    return by_owner


if __name__ == '__main__':
    for pair in combinations(range(5), 2):
        for side in (0, 1):
            check(5, *pair, side)
    check(20, 0, 13, 0, second_pairs=[(2, 16)])
    print('Native owner fan gives a sphere and one rail for every unused target.')
    print('A second arbitrary direct write on that rail retains both owner records.')
