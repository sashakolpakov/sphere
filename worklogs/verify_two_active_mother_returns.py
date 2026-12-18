"""Verify the six-tetrahedron parent and its two degree-eleven extensions."""

import argparse

from verify_projected_return_components import edge_rows, face_data


TABLE = [
    [(2, "3201"), (3, "2031"), (0, "0132"), (0, "0132")],
    [(4, "0321"), (5, "1023"), (1, "0132"), (1, "0132")],
    [(4, "3012"), (3, "1230"), (3, "1230"), (0, "2310")],
    [(0, "1302"), (5, "3201"), (2, "3012"), (2, "3012")],
    [(1, "0321"), (5, "0132"), (5, "0132"), (2, "1230")],
    [(1, "1023"), (4, "0132"), (3, "2310"), (4, "0132")],
]
EXPECTED = [[5, 1, -7, 1, 4], [1], [4, -2, 3, 2, -7, 3, 6, -2],
            [3], [6, -5], [4, -5], [6, -7]]
CONJUGATOR = [2, 1, 2, -1, -2, 1, 1, 1, 2, 1, -2, 1, 2, 1, -2, 1, 1]
DEGREE = 11
IDENTITY = tuple(range(DEGREE))


def product(p, q):
    return tuple(p[v] for v in q)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def permutation(*cycles):
    p = list(IDENTITY)
    for cycle in cycles:
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            p[a - 1] = b - 1
    return tuple(p)


def evaluate(word, generators):
    p = IDENTITY
    for letter in word:
        q = generators[abs(letter) - 1]
        p = product(p, q if letter > 0 else inverse(q))
    return p


def cycles(p):
    todo = set(range(len(p)))
    parts = []
    while todo:
        cycle = []
        v = min(todo)
        while v in todo:
            cycle.append(v)
            todo.remove(v)
            v = p[v]
        parts.append(cycle)
    return parts


def regina_checks(generators, extensions):
    try:
        from regina import engine as r
    except ImportError:
        import regina as r

    def build(actions, degree):
        tri = r.Triangulation3()
        tri.newTetrahedra(len(TABLE) * degree)
        for t, row in enumerate(TABLE):
            for f, (u, gluing) in enumerate(row):
                p = tuple(map(int, gluing))
                pair = (t, f), (u, p[f])
                if pair[0] > pair[1]:
                    continue
                # Right Schreier action, so reading a word uses its inverse.
                move = inverse(actions[generators.index(pair)]) if pair in generators else range(degree)
                for sheet, target in enumerate(move):
                    source_tet = tri.tetrahedron(t * degree + sheet)
                    source_tet.join(f, tri.tetrahedron(u * degree + target), r.Perm4(*p))
        return tri

    parent = build([(0,)] * len(generators), 1)
    assert parent.isoSig() == "gLAPPacceeffbjjjjlf"
    assert parent.isValid() and parent.countVertices() == 1 and parent.isSphere()
    lifts = [build(images, DEGREE) for images in extensions]
    for tri in lifts:
        assert tri.isValid() and tri.isOrientable() and tri.isConnected()
        assert tri.countVertices() == 1 and tri.size() == 66
        assert tri.isSphere()
    assert lifts[0].isoSig() != lifts[1].isoSig()
    print("Regina recognises one vertex and the sphere in all three tables.")
    print("The two 66-tetrahedron lifts have different isomorphism signatures.")


def check(use_regina):
    mates, faces, names = face_data(TABLE)
    rows = []
    for turns in edge_rows(mates):
        word = []
        for turn in turns:
            spot = turn[:2]
            if spot in names:
                gen = names[spot]
                word.append((gen + 1) if spot == faces[gen][0] else -(gen + 1))
        rows.append(word)
    assert rows == EXPECTED

    a = permutation((1, 2, 3), (4, 5, 6, 7, 8))
    b = permutation((1, 4, 9, 10, 11))
    b_prime = permutation((1, 9, 4, 10, 11))
    extensions = []
    for generator in (b, b_prime):
        s = product(inverse(generator), a)
        images = [IDENTITY, s, IDENTITY, a, a, a, a]
        assert [evaluate(row, images) for row in rows] == [
            a, IDENTITY, generator, IDENTITY, IDENTITY, IDENTITY, IDENTITY]
        t = evaluate(CONJUGATOR, [a, generator])
        assert product(product(t, generator), inverse(t)) == b
        moving = next(c for c in cycles(generator) if len(c) > 1)
        assert all(len(set(moving) & set(c)) == 1 for c in cycles(a))
        extensions.append(images)
    print("Seven native returns checked. The two restrictions agree after rebasing.")
    if use_regina:
        regina_checks(faces, extensions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true", help="also recognise the three triangulations")
    check(parser.parse_args().regina)
