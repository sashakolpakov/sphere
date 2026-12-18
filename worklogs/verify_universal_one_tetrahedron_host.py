"""Check the 24-sheet host, degree-one and degree-five returns, and an embedded cell."""

import argparse
from itertools import product

from verify_projected_return_components import edge_rows, face_data

BASE = [[(0, "1023"), (0, "1023"), (0, "1230"), (0, "3012")]]


def host():
    vectors = [v for v in product(range(5), repeat=2) if v != (0, 0)]
    x = [vectors.index((-v % 5, u)) for u, v in vectors]
    t = [vectors.index((v, (v - u) % 5)) for u, v in vectors]
    a = [x[i] for i in t]
    faces = []
    identifications = list(range(24 * 4))

    def root(i):
        while identifications[i] != i:
            i = identifications[i]
        return i

    mates, pairs, names = face_data(BASE)
    rows = [
        [(names[side] + 1) * (1 if pairs[names[side]][0] == side else -1)
         for turn in circuit if (side := turn[:2]) in names]
        for circuit in edge_rows(mates)
    ]
    assert rows == [[1], [1, 2, 2, 1, -2]]
    for move, ((_, face), (_, opposite)) in zip((a, t), pairs):
        perm = tuple(map(int, BASE[0][face][1]))
        assert perm[face] == opposite
        for source, target in enumerate(move):
            faces.append((source, face, target, perm))
            for v in range(4):
                if v != face:
                    identifications[root(4 * source + v)] = root(4 * target + perm[v])

    vertices = [root(i) for i in range(96)]
    assert len(set(vertices)) == 8
    embedded = [i for i in range(24) if len(set(vertices[4*i:4*i+4])) == 4]
    assert embedded == [6, 13, 15, 22]
    print("Verified two native return words, 24 sheets, 8 vertices, embedded cells", embedded)
    return faces


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    faces = host()
    if args.regina:
        try:
            from regina import engine as r
        except ImportError:
            import regina as r
        tri = r.Triangulation3()
        for _ in range(24):
            tri.newTetrahedron()
        for source, face, target, perm in faces:
            tri.tetrahedron(source).join(face, tri.tetrahedron(target), r.Perm4(*perm))
        assert tri.isValid() and tri.isOrientable() and tri.isSphere()
        print("Regina recognises the sphere:", tri.isoSig())
