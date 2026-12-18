"""Check the cyclic face shift and the subsequent chamber substitution on bkaagj."""

import argparse
from itertools import permutations

from verify_twelve_sheet_involutive_host import host
from verify_universal_one_tetrahedron_host import BASE


def shifted_host(degree):
    if degree < 1:
        raise ValueError("use a positive cyclic degree")
    return [
        (s * degree + i, face, t * degree + (i + (s == 8 and face == 2)) % degree, perm)
        for s, face, t, perm in host() for i in range(degree)
    ]


def chamber_switch(chamber, rank):
    vertices = list(chamber)
    if rank < 3:
        vertices[rank], vertices[rank + 1] = vertices[rank + 1], vertices[rank]
    else:
        perm = list(map(int, BASE[0][vertices[3]][1]))
        vertices = [perm[v] for v in vertices]
    return tuple(vertices)


def substituted(faces, degree):
    pools = [[], []]
    for order in permutations(range(4)):
        parity = sum(x > y for i, x in enumerate(order) for y in order[i + 1:]) % 2
        pools[parity].append(order)
    ranks = (0, 2, 1, 3)
    marked = 8 * degree
    moves = {0: {}, 2: {}}
    for s, face, t, perm in faces:
        for i, order in enumerate(pools[s == marked]):
            if s == marked:
                target = chamber_switch(order, ranks[face])
            elif t == marked:
                target = chamber_switch(order, ranks[perm[face]])
            else:
                target = order
            moves[face][12*s+i] = 12*t + pools[t == marked].index(target)
    return moves


def check(degree, use_regina):
    faces = shifted_host(degree)
    moves = substituted(faces, degree)
    assert all(len(set(move.values())) == 144 * degree for move in moves.values())
    a = moves[0]
    assert all(a[i] != i and a[a[a[a[i]]]] == i for i in a)
    quartic = sum(a[a[i]] != i for i in a)
    assert quartic == 24 and len(a) == 144 * degree
    if use_regina:
        try:
            from regina import engine as r
        except ImportError:
            import regina as r
        tri = r.Triangulation3()
        tri.newTetrahedra(12 * degree)
        for s, face, t, perm in faces:
            tri.tetrahedron(s).join(face, tri.tetrahedron(t), r.Perm4(*perm))
        assert tri.isValid() and tri.isSphere()
        for i in range(degree):
            cell = tri.tetrahedron(8*degree+i)
            assert len({cell.vertex(j).index() for j in range(4)}) == 4
    print("cyclic degree", degree, "output sheets", len(a), "four-cycles", quartic // 4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    for degree in (1, 2, 3, 5):
        check(degree, args.regina)
