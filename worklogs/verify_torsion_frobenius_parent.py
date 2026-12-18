"""Trace and fill the four degree-three actions over the two-tetrahedron parent."""

from argparse import ArgumentParser
from collections import Counter
from itertools import permutations, product
from math import gcd

from verify_projected_return_components import face_data, edge_rows
from verify_recurrent_ear_relative_presentations import simplify
from verify_two_stem_rotation_transfers import compose, inverse

BASE = [[(0, '1023'), (0, '1023'), (1, '0123'), (1, '0231')],
        [(1, '3120'), (0, '0312'), (0, '0123'), (1, '3120')]]


def based_words(table):
    mates, pairs, names = face_data(table)
    return [[(names[side] + 1) * (1 if pairs[names[side]][0] == side else -1)
             for step in cycle if (side := step[:2]) in names]
            for cycle in edge_rows(mates)]


def lift(table, generators):
    degree = len(generators[0])
    identity = tuple(range(degree))
    _, pairs, names = face_data(table)
    result = [[None] * 4 for _ in range(degree * len(table))]
    for i, row in enumerate(table):
        for face, (neighbour, gluing) in enumerate(row):
            port = i, face
            move = identity
            if port in names:
                name = names[port]
                move = generators[name] if port == pairs[name][0] else inverse(generators[name])
            for x, y in enumerate(move):
                result[degree * i + x][face] = degree * neighbour + y, gluing
    return result


def read(word, generators):
    result = tuple(range(len(generators[0])))
    for letter in word:
        p = generators[abs(letter) - 1]
        result = compose(p if letter > 0 else inverse(p), result)
    return result


def as_regina(table):
    try:
        from regina import engine as regina
    except ImportError:
        import regina
    tri = regina.Triangulation3()
    tri.newTetrahedra(len(table))
    for i, row in enumerate(table):
        for face, (j, gluing) in enumerate(row):
            g = tuple(map(int, gluing))
            if (i, face) < (j, g[face]):
                tri.tetrahedron(i).join(face, tri.tetrahedron(j), regina.Perm4(*g))
    return tri


def run(check_regina):
    words = based_words(BASE)
    assert words == [[1], [1, -2, -1, 2, 3, -2, -3], [3]]
    if check_regina:
        tri = as_regina(BASE)
        assert tri.isoSig() == 'cMcabbgdv' and tri.isSphere() and tri.countVertices() == 1
    actions = Counter()
    s3 = tuple(permutations(range(3)))
    identity = tuple(range(3))
    for generators in product(s3, repeat=3):
        a, middle, c = [read(w, generators) for w in words]
        if middle != identity or any(sum(x == y for x, y in enumerate(v)) != 1 for v in (a, c)):
            continue
        if any(all(g[x] == x for g in generators) for x in range(3)):
            continue  # In degree three a nontransitive action has a fixed sheet.
        canonical = min(tuple(compose(h, compose(g, inverse(h))) for g in generators) for h in s3)
        actions[canonical] += 1
    assert list(actions.values()) == [6] * 4
    types = Counter()
    for generators in actions:
        table = lift(BASE, generators)
        relations, letters, _ = simplify(based_words(table), range(1, len(table) + 2))
        assert len(letters) == 1
        generator, = letters
        exponents = [sum(1 if term == generator else -1 for term in row) for row in relations]
        order = gcd(*exponents)
        types[order] += 1
        if generators[1] == identity:
            assert order == 0
        if check_regina:
            tri = as_regina(table)
            assert not tri.isSphere()
            assert str(tri.homology()) == ('Z' if order == 0 else 'Z_3')
    assert types == {0: 2, 3: 2}
    print('Four transitive conjugacy classes, with two infinite cyclic and two order-three return quotients.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--regina', action='store_true')
    run(parser.parse_args().regina)
