"""Recognize partial-matching lifts of the four-cube rank-two sphere base.

Run with Regina installed on the Python path. The other imports are local.
"""

import verify_alternating_johansson_pairs as diagrams
import verify_johansson_cube_fillings as cubes
import verify_proper_johansson_cover_bases as bases

A = (6, 11, 3, 10, 7, 0, 5, 9, 1, 4, 2, 8)
B = (4, 3, 5, 1, 0, 2, 10, 9, 11, 7, 6, 8)
THETA = (1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9)


def lift_graph_action(base_a, base_b, base_theta, chord_images):
    """Index a lifted dart by its sheet at the left end of its target edge."""
    triples = diagrams.cycles(base_theta)
    labels = bases.cycle_indices(triples)
    left = bases.cycle_indices(bases.components(base_a, base_theta))
    right = bases.cycle_indices(bases.components(base_b, base_theta))
    offset = len(set(left.values()))
    edges = [(left[row[0]], offset + right[row[0]]) for row in triples]
    _, tree = bases.spanning_tree(edges)
    assert len(chord_images) == len(edges) - len(tree)
    chords = iter(chord_images)
    degree = len(chord_images[0])
    identity = tuple(range(degree))
    images = [
        identity if index in tree else next(chords)
        for index in range(1, len(edges) + 1)
    ]
    # Paths in the graph read from left to right. The corresponding right
    # action takes a sheet to its image under the inverse permutation.
    along = [diagrams.inverse(image) for image in images]
    dart_count = len(base_theta)
    a, b, theta = [], [], []
    for sheet in range(degree):
        for dart in range(dart_count):
            remote = along[labels[dart]][sheet]
            new_sheet = images[labels[base_b[dart]]][remote]
            a.append(dart_count * sheet + base_a[dart])
            b.append(dart_count * new_sheet + base_b[dart])
            theta.append(dart_count * sheet + base_theta[dart])
    return tuple(a), tuple(b), tuple(theta)


def lifted_tables(x, y):
    return lift_graph_action(A, B, THETA, (x, y))


def check_lift(degree, pairs):
    identity = tuple(range(degree))
    u = tuple(range(1, degree)) + (0,)
    matching = list(identity)
    for i, j in pairs:
        assert i != j and i % 2 == j % 2 == 0
        assert matching[i] == i and matching[j] == j
        matching[i], matching[j] = j, i
    y = tuple(matching)
    x = diagrams.compose(u, y)
    inverse_u = diagrams.inverse(u)
    z = diagrams.compose(inverse_u, diagrams.compose(y, u))
    assert all(y[i] == i or z[i] == i for i in identity)
    assert diagrams.compose(y, diagrams.compose(z, y)) == z
    assert len(diagrams.cycles(diagrams.compose(z, u))) == len(pairs) + 1
    assert diagrams.compose(u, z) != diagrams.compose(z, u)
    a, b, theta = lifted_tables(x, y)
    assert cubes.orbit_count(a, b) == 1
    face_count = len(diagrams.cycles(diagrams.compose(diagrams.inverse(a), b)))
    assert len(diagrams.cycles(a)) + len(diagrams.cycles(b)) - len(a) + face_count == 2
    triangulation = cubes.cubical_filling(a, b, theta)
    assert triangulation.size() == 24 * degree
    assert triangulation.isValid() and triangulation.isClosed()
    assert triangulation.isConnected() and triangulation.isOrientable()
    assert triangulation.isSphere()
    print(f"degree {degree}, matching {pairs}, {triangulation.size()} tetrahedra, S^3")


if __name__ == "__main__":
    words = bases.graph_words(A, B, THETA)
    assert words["subgroup_generators"] == [(-1, 2, 1), (1, 2), (1, 1, 2, -1, -1)]
    check_lift(4, [(0, 2)])
    check_lift(8, [(0, 6), (2, 4)])
    check_lift(10, [(0, 2), (4, 6)])
    check_lift(12, [(0, 10), (2, 8), (4, 6)])
