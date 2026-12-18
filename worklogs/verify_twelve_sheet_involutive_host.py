"""Check a 12-sheet sphere host with two involutive physical returns and an embedded cell."""

import argparse
from itertools import permutations

from verify_universal_one_tetrahedron_host import BASE
from verify_two_involutive_return_phases import compose, inverse
from verify_projected_return_components import face_data, edge_rows


def host():
    blocks = list(permutations(range(3)))
    r = [blocks.index(compose((1, 0, 2), g)) for g in blocks]
    y = [blocks.index(compose((1, 2, 0), g)) for g in blocks]
    marked = max(i for i in range(6) if i < r[i])
    chosen = {marked, r[marked]}
    a = tuple(2 * r[i] + j for i in range(6) for j in (0, 1))
    w = tuple(2 * i + (j ^ (i in chosen)) for i in range(6) for j in (0, 1))
    t = tuple(2 * inverse(y)[i] + (j ^ (i in chosen)) for i in range(6) for j in (0, 1))
    identity = tuple(range(12))
    assert compose(a, a) == compose(w, w) == identity
    assert compose(compose(compose(compose(t, a), inverse(t)), a), t) == w

    mates, pairs, names = face_data(BASE)
    rows = [[(names[side] + 1) * (1 if pairs[names[side]][0] == side else -1)
             for turn in circuit if (side := turn[:2]) in names] for circuit in edge_rows(mates)]
    assert rows == [[1], [1, 2, 2, 1, -2]]
    identifications = list(range(48))

    def root(i):
        while identifications[i] != i:
            i = identifications[i]
        return i

    faces = []
    for move, ((_, face), (_, opposite)) in zip((a, t), pairs):
        perm = tuple(map(int, BASE[0][face][1]))
        assert perm[face] == opposite
        for source, target in enumerate(move):
            faces.append((source, face, target, perm))
            for v in range(4):
                if v != face:
                    identifications[root(4 * source + v)] = root(4 * target + perm[v])
    vertices = [root(i) for i in range(48)]
    embedded = [i for i in range(12) if len(set(vertices[4*i:4*i+4])) == 4]
    assert len(set(vertices)) == 4
    assert embedded == [8, 9, 10, 11]
    print("12 sheets, 4 vertices, both return orders 2, embedded tetrahedra", embedded)
    return faces


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    options = parser.parse_args()
    faces = host()
    if options.regina:
        try:
            from regina import engine as regina
        except ImportError:
            import regina
        triangulation = regina.Triangulation3()
        triangulation.newTetrahedra(12)
        for source, face, target, perm in faces:
            triangulation.tetrahedron(source).join(face, triangulation.tetrahedron(target),
                                                   regina.Perm4(*perm))
        assert triangulation.isValid() and triangulation.isOrientable() and triangulation.isSphere()
        print("Regina sphere signature", triangulation.isoSig())
