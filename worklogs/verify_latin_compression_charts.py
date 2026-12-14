"""Exhaust the labelled Latin squares and check the two exceptional link maps."""

import argparse
from itertools import combinations, permutations


def latin_squares(q):
    rows = tuple(permutations(range(q)))

    def extend(prefix):
        if len(prefix) == q:
            yield tuple(prefix)
            return
        for row in rows:
            if all(a != b for old in prefix for a, b in zip(row, old)):
                yield from extend([*prefix, row])

    yield from extend([])


def interchange(v):
    kind, *coordinates = v
    if kind == "r":
        i, sign = coordinates
        return ("r", i, -sign)
    return ({"h": "k", "k": "h", "j": "z", "z": "j"}[kind], *coordinates)


def face_successors(rotations):
    following = {}
    for v, adjacent in rotations.items():
        for u, w in zip(adjacent, adjacent[1:] + adjacent[:1]):
            following[u, v] = (v, w)
    assert following.keys() == set(following.values())
    return following


def face_lengths(following):
    remaining = set(following)
    lengths = []
    while remaining:
        start = next(iter(remaining))
        dart = start
        length = 0
        while dart in remaining:
            remaining.remove(dart)
            dart = following[dart]
            length += 1
        assert dart == start
        lengths.append(length)
    return sorted(lengths)


def verify(square):
    q = len(square)
    sites = [(x, e) for e in range(4) for x in range(q)]
    positives = [("r", i, 1) for i in range(q)]
    row_order = positives + list(map(interchange, reversed(positives)))
    h_map = {("j", *a): row_order for a in sites}
    k_map = {("z", *a): list(map(interchange, row_order)) for a in sites}
    triangles, data_triangles = set(), set()
    sigma = list(range(q))
    for i, row in enumerate(square):
        inv_row = {y: x for x, y in enumerate(row)}
        phi = {(x, e): ((inv_row[x] if e % 2 else row[x]), (e + 1) % 4)
               for x, e in sites}
        inv_phi = {y: x for x, y in phi.items()}
        next_sigma = [row[x] for x in sigma]
        root = [(x, e) for e in range(4) for x in (next_sigma if e % 2 else sigma)]
        for j, a in enumerate(root):
            assert root[(j + q) % len(root)] == phi[a]
        sigma = next_sigma
        for sign, lookup, inverse, order in (
            (1, phi, inv_phi, root), (-1, inv_phi, phi, root[::-1])
        ):
            r = ("r", i, sign)
            h_map[r] = [("j", *a) for a in order]
            # Compute the k chart from the ordinary row link, independently
            # of either proposed isomorphism of the exceptional charts.
            k_map[r] = [("z", *inverse[a]) for a in reversed(order)]
            for a in sites:
                z, j = ("z", *a), ("j", *lookup[a])
                data_triangles.add(frozenset((r, z, j)))
                triangles.add(frozenset((("h",), r, j)))
                triangles.add(frozenset((("k",), r, z)))
    triangles.update(data_triangles)
    private_edges = {frozenset(v for v in triangle if v[0] != "r")
                     for triangle in data_triangles}
    assert len(private_edges) == len(data_triangles) == 8*q*q
    simplices = {frozenset(simplex) for triangle in triangles for n in (1, 2, 3)
                 for simplex in combinations(triangle, n)}
    for simplex in simplices:
        partner = frozenset(map(interchange, simplex))
        assert partner in simplices and partner != simplex
        assert frozenset(map(interchange, partner)) == simplex
    assert {frozenset(map(interchange, t)) for t in data_triangles} == data_triangles

    # Each quotient face retains only the orbits of its vertices. Read the
    # phase-zero/one panel without referring to its original orientation.
    quotient = {frozenset(min(v, interchange(v)) for v in triangle)
                for triangle in data_triangles}
    assert len(quotient) == len(data_triangles) // 2
    entries = set()
    for face in quotient:
        by_phase = {v[2]: v[1] for v in face if v[0] == "j"}
        if by_phase.keys() == {0, 1}:
            i, = [v[1] for v in face if v[0] == "r"]
            entries.add((i, by_phase[0], by_phase[1]))
    assert entries == {(i, x, y) for i, row in enumerate(square) for x, y in enumerate(row)}

    h_faces, k_faces = map(face_successors, (h_map, k_map))
    backward = {after: before for before, after in k_faces.items()}

    def same_foot(v):
        return v if v[0] == "r" else interchange(v)

    for dart, successor in h_faces.items():
        assert k_faces[tuple(map(interchange, dart))] == tuple(map(interchange, successor))
        opposite = tuple(map(same_foot, reversed(dart)))
        assert backward[opposite] == tuple(map(same_foot, reversed(successor)))
    lengths = face_lengths(h_faces)
    assert lengths == face_lengths(k_faces) == [4*q] * (4*q)
    chi = len(h_map) - len(h_faces)//2 + len(lengths)
    assert 2 - chi == 2*(q-1)*(4*q-1)
    return len(lengths), (2-chi)//2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="?", type=int, default=3, choices=(2, 3, 4))
    q = parser.parse_args().order
    count = 0
    for square in latin_squares(q):
        faces, genus = verify(square)
        count += 1
    assert count == {2: 2, 3: 12, 4: 576}[q]
    print(f"order {q}: {count} labelled Latin squares; {faces} faces and genus {genus} per chart")
