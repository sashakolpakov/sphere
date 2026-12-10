"""Check the common boundary flags and the off-diagonal bipyramid splice.

Run with Regina importable, e.g.
    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_dipole_constituent_knots.py
"""

from collections import Counter
from itertools import combinations, product

from verify_alternating_johansson_pairs import compose, cycles, cyclic_reduce, inverse
from verify_embedded_dipole_cube import (
    CORNER_PHASE,
    FACE_MATCHING,
    FACETS,
    ORDERS,
    seed,
    splice,
    triangulate,
)
from verify_johansson_cube_fillings import cubical_filling


def boundary_flags(tri):
    """Map each path of three cubical edges to its flag orders in each cube."""
    flags = []
    for cube in range(tri.size() // 6):
        chart = {}
        for index, order in enumerate(ORDERS):
            tet = tri.tetrahedron(6 * cube + index)
            # Lexicographic edge numbers 01, 12 and 23 in a rank-ordered tetrahedron.
            path = tuple(tet.edge(edge).index() for edge in (0, 3, 5))
            chart[path] = order
        flags.append(chart)
    return flags


def check_flag_books():
    block, _ = seed()
    seed_flags = boundary_flags(triangulate(block))
    assert all(
        left.keys() & right.keys() for left, right in combinations(seed_flags, 2)
    )
    books = {
        members
        for members in combinations(range(6), 4)
        if set.intersection(*(set(seed_flags[c]) for c in members))
    }
    assert books == {(0, 1, 2, 3), (0, 1, 4, 5), (2, 3, 4, 5)}
    page_sets = ((0, 1, 2, 3), (0, 1, 4, 5))
    paths = [
        set.intersection(*(set(seed_flags[c]) for c in pages)).pop()
        for pages in page_sets
    ]
    axes = (0, 2, 1)
    for path in paths:
        assert tuple(axes[j] for j in seed_flags[1][path]) == seed_flags[0][path]
    # The two paths have distinct intermediate vertices in the embedded cube 0.
    assert paths[0][0] != paths[1][0] and paths[0][2] != paths[1][2]
    table, port = block, 1
    members = [set(pages) for pages in page_sets]
    for copies in range(1, 6):
        flags = boundary_flags(triangulate(table))
        assert set.union(*members) == set(range(4 * copies + 2))
        assert all(len(group) == 2 * copies + 2 for group in members)
        assert all(
            set.intersection(*(set(flags[c]) for c in group)) for group in members
        )
        if copies < 5:
            table, old, new = splice(table, port, block, 0, axes)
            members = [
                {old[c] for c in group - {port}} | {new[c] for c in pages if c != 0}
                for group, pages in zip(members, page_sets)
            ]
            port = new[1]
    print(
        "15 unknotted seed pairs; two simultaneous books cover every edge through five blocks"
    )


def sum_links(deleted, phase):
    """Oriented triangular connected sum of two numbered bipyramids."""
    registry = {vertex: 5 + vertex for vertex in range(5)}
    hole = FACETS[deleted]
    for j, vertex in enumerate(hole):
        registry[vertex] = hole[(phase - j) % 3]
    facets, indices = [], {}
    for side in (0, 1):
        for i, face in enumerate(FACETS):
            if i != deleted:
                indices[side, i] = len(facets)
                facets.append(tuple(registry[v] for v in face) if side else face)
    return facets, indices


def vertex_rotation(mesh, theta):
    directed = {
        (face[k], face[(k + 1) % 3]): 3 * i + k
        for i, face in enumerate(mesh)
        for k in range(3)
    }
    return tuple(
        theta[directed[face[(k + 1) % 3], face[k]]] for face in mesh for k in range(3)
    )


def off_diagonal(phases, cross):
    h_a, h_b, s_0, s_1 = phases
    left, left_indices = sum_links(0, h_a)
    right, right_indices = sum_links(1, h_b)
    mate = []
    theta = tuple(3 * i + (k + 1) % 3 for i in range(len(left)) for k in range(3))
    for side, facet in left_indices:
        if facet == 1:
            target = right_indices[1 - side if cross else side, 0]
            phase = (s_0, s_1)[side]
        else:
            target = right_indices[side, FACE_MATCHING[facet]]
            phase = CORNER_PHASE[facet]
        mate.extend(3 * target + (phase - k) % 3 for k in range(3))
    a = vertex_rotation(left, theta)
    b = compose(inverse(mate), compose(vertex_rotation(right, theta), mate))
    return a, b, theta


def facial_words(a, b):
    """Orient each corner A to B, contract edge zero, and read each actual face."""
    return {
        tuple(
            cyclic_reduce(
                [term for x in face for term in (x // 3, -(b[x] // 3)) if term]
            )
        )
        for face in cycles(compose(inverse(a), b))
    }


def check_relative_signature():
    theta = tuple(3 * i + (k + 1) % 3 for i in range(len(FACETS)) for k in range(3))
    a = vertex_rotation(FACETS, theta)
    mate = tuple(
        3 * j + (CORNER_PHASE[i] - k) % 3
        for i, j in enumerate(FACE_MATCHING)
        for k in range(3)
    )
    b = compose(inverse(mate), compose(a, mate))
    a_back = inverse(a)
    marked = tuple(range(1, 7)) + tuple(range(-1, -7, -1))

    def successor(x):
        return -(b[x - 1] + 1) if x > 0 else a_back[-x - 1] + 1

    def slot(x):
        return ((abs(x) - 1) // 3) * (1 if x > 0 else -1)

    untouched = []
    for face in cycles(compose(a_back, b)):
        signed = [u for x in face for u in (x + 1, -(b[x] + 1))]
        if not set(signed).intersection(marked):
            untouched.append(tuple(map(slot, signed)))
    assert set(untouched) == {(2, -3), (4, -5)}
    next_marks, exponents = [], []
    for start in marked:
        x = successor(start)
        exponent = 0
        while x not in marked:
            if abs(slot(x)) >= 4:
                exponent += 1 if x > 0 else -1
            x = successor(x)
        next_marks.append(x)
        exponents.append(exponent)
    assert next_marks == [-4, -6, -5, 4, -3, 6, -1, -2, 5, 1, 3, 2]
    assert exponents == [0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0]
    print(
        "two untouched seed relators; 12 signed first-return words over one residual generator"
    )


def check_off_diagonal():
    for cross in (False, True):
        counts, spheres = Counter(), set()
        for phases in product(range(3), repeat=4):
            a, b, theta = off_diagonal(phases, cross)
            tri = cubical_filling(a, b, theta)
            assert tri.isValid() and tri.isOrientable() and tri.size() == 60
            if not tri.isClosed():
                category = "singular"
            elif tri.isSphere():
                category = "sphere"
                spheres.add(phases)
            else:
                category = str(tri.homology())
            counts[category] += 1
            if cross and phases == (1, 2, 0, 0):
                assert {
                    (-4,),
                    (6,),
                    (3, -4),
                    (6, -7),
                    (-6, 7, -2),
                    (1, -2),
                    (1, -5),
                    (5, -9),
                    (8, -9),
                } <= facial_words(a, b)
        if cross:
            assert counts == {"sphere": 3, "singular": 42, "Z_3": 24, "2 Z": 12}
            assert spheres == {(0, 1, 1, 1), (1, 2, 0, 0), (2, 0, 2, 2)}
        else:
            assert counts == {"singular": 81}
        print(
            f"orphan pairing {'across' if cross else 'within'} summands: {dict(counts)}"
        )


if __name__ == "__main__":
    check_flag_books()
    check_relative_signature()
    check_off_diagonal()
