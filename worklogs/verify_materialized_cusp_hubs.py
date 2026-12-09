"""Independently replay cyclic fillings and their material shortcut vertices."""
from verify_crossing_owner_resets import second_reset, marked_cycles
from verify_closed_seed_pair_cleanup import named_edge
from edge_cycle_filling import fill_edge_cycle
import regina as R


def check(count, first, second):
    tri, seeds, source, ids = second_reset(count, first, second)
    checked = 0
    for cycle in marked_cycles(tri, ids):
        corners = []
        for face, vertices in cycle:
            emb = face.embedding(0)
            tet, facet = emb.simplex(), emb.face()
            ordered = [next(i for i in range(4) if i != facet and tet.vertex(i).index() == v)
                       for v in vertices]
            corners.append((tet.index(), *ordered))
        length = len(corners)
        for materialize in (False, True):
            out = fill_edge_cycle(tri, corners, materialize_hub=materialize)
            multiplier = 2 if materialize else 1
            assert out.size() == tri.size() + multiplier * length
            assert out.countEdges() == tri.countEdges() + multiplier * (length + 1)
            assert out.countVertices() == tri.countVertices() + int(materialize)
            assert out.isValid() and out.isOrientable() and out.isClosed()
            assert all(component.isSphere() for component in out.triangulateComponents())
            readings = {i: out.tetrahedron(t.index()).vertex(k).index()
                        for i, (t, k) in source.items()}
            assert len(set(readings.values())) == count - 2
            assert readings[first[0]] == readings[first[1]]
            assert readings[second[0]] == readings[second[1]]
            rails = set()
            for cells, names in seeds.values():
                copied = {key: out.tetrahedron(t.index()) for key, t in cells.items()}, names
                rails.add(named_edge(copied, 'S1', 'b', '1').index())
                rails.add(named_edge(copied, 'S2', 'b', '2').index())
                assert named_edge(copied, 'R', 'Z', 'X').degree() == 1
            assert len(rails) == 1
            if materialize:
                left, right = out.tetrahedron(tri.size()), out.tetrahedron(tri.size() + length)
                assert left.vertex(1) == right.vertex(0)
                assert left.vertex(0) == right.vertex(1)
                assert left.vertex(1) != left.vertex(0)
                assert left.vertex(1).degree() == 2 * length
                assert left.edge(0) != right.edge(0)
                assert left.edge(0).degree() == right.edge(0).degree() == length
            checked += 1
    return checked


if __name__ == '__main__':
    count = check(5, (0, 3), (1, 4)) + check(20, (0, 13), (2, 16))
    print(f'Verified {count} cyclic fillings, including material core midpoints.')
    print('Sphere topology, both owner records, all live seed apertures and both shortcut stars passed.')
