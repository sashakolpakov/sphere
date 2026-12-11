"""Exercise adjacent facet joins, a fully consumed prime, and a whole-link weld."""

from collections import defaultdict
from itertools import combinations
from math import comb

from verify_independent_face_port_geometry import IDENTITY, Perm4, Triangulation3


def facets(vertices):
    return set(combinations(sorted(vertices), 4))


def ridges(cell):
    return set(combinations(cell, 3))


def stacked_once(body, slot):
    new = 1 + max(max(cell) for cell in body)
    return (body - {slot}) | {tuple(sorted(face + (new,))) for face in ridges(slot)}


def gaps(body):
    triangles = set().union(*(ridges(cell) for cell in body))
    vertices = set().union(*body)
    return {
        cell
        for cell in combinations(sorted(vertices), 4)
        if cell not in body and ridges(cell) <= triangles
    }


def split(body, gap):
    incidence = defaultdict(list)
    for cell in body:
        for triangle in ridges(cell) - ridges(gap):
            incidence[triangle].append(cell)
    neighbours = defaultdict(set)
    for around in incidence.values():
        assert len(around) == 2
        a, b = around
        neighbours[a].add(b)
        neighbours[b].add(a)
    left = set(body)
    parts = []
    while left:
        stack = [left.pop()]
        cells = set()
        while stack:
            cell = stack.pop()
            cells.add(cell)
            fresh = left & neighbours[cell]
            stack.extend(fresh)
            left -= fresh
        parts.append(cells | {gap})
    assert len(parts) == 2
    return parts


def prime_pieces(body):
    seams = sorted(gaps(body))
    if not seams:
        return [body]
    parts = split(body, seams[0])
    assert gaps(parts[0]) | gaps(parts[1]) == set(seams[1:])
    return [prime for side in parts for prime in prime_pieces(side)]


def native(body):
    tri = Triangulation3()
    incidence = defaultdict(list)
    for cell in sorted(body):
        tet = tri.newTetrahedron()
        for f in IDENTITY:
            triangle = tuple(cell[i] for i in IDENTITY if i != f)
            incidence[triangle].append((tet, cell, f))
    for banks in incidence.values():
        (left, lc, f), (right, rc, g) = banks
        mapping = [g if j == f else rc.index(lc[j]) for j in IDENTITY]
        left.join(f, right, Perm4(*mapping))
    assert tri.isClosed() and tri.isValid() and tri.isSphere()
    return tri


def root_count(tri):
    return (24 * tri.size()) // len(tri.findAllIsomorphisms(tri))


def main():
    seed = facets(range(5))
    hidden = set(seed)
    for chamber in sorted(seed):
        hidden = stacked_once(hidden, chamber)
    assert gaps(hidden) == seed
    assert len(prime_pieces(hidden)) == 6
    assert all(len(p) == 5 for p in prime_pieces(hidden))
    native(hidden)

    generation = {native(seed).isoSig(): seed}
    for k in range(4):
        count = 0
        following = {}
        for body in generation.values():
            count += root_count(native(body))
            if k != 3:
                for cell in body:
                    child = stacked_once(body, cell)
                    following[native(child).isoSig()] = child
        assert count == comb(4 * (k + 1), k + 1) // (3 * (k + 1) + 1)
        generation = following

    # Two different complementary triangulated balls carry the same ordered link.
    link = {tuple(sorted((pole, i, (i + 1) % 6))) for i in range(6) for pole in (6, 7)}
    lower = {tuple(sorted(face + (8,))) for face in link}
    upper = {tuple(sorted(face + (9,))) for face in link}
    upper = stacked_once(upper, min(upper))
    union = native(lower | upper)
    assert union.size() == len(lower) + len(upper)
    for ball in (lower, upper):
        new = max(max(cell) for cell in ball) + 1
        capped = native(ball | {tuple(sorted(face + (new,))) for face in link})
        assert capped.size() == len(ball) + len(link)
    print(
        "Six recovered prime factors with a fully consumed centre; four exact stacked flag counts."
    )
    print(
        "Two different ball stocks sewed all 12 registered link triangles and saved 24 tetrahedra."
    )


if __name__ == "__main__":
    main()
