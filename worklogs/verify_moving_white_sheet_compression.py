"""Compare the 48-sheet and six-sheet square groups across a deleted connector."""

from verify_rectangle_return_group import square_group
from verify_tetrahedral_face_pairs_in_two_planar_maps import components
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def filled(size, circles, connectors, ends, closing):
    x = list(range(size))
    u = x.copy()
    for circle in circles:
        for i, j in zip(circle, circle[1:] + circle[:1]):
            u[i] = j
    for i, j in connectors:
        x[i], x[j] = x[j], x[i]

    u_back = inverse(u)
    starts = []
    for end in ends:
        first = end
        while u_back[first] not in ends:
            first = u_back[first]
        starts.append(first)
    s = u.copy()
    for j, end in enumerate(ends):
        s[end] = starts[closing[j]]

    r = compose(u, inverse(x))
    y = compose(x, compose(inverse(s), r))
    assert len(components(x, r)) == 1
    for p, q in ((x, r), (y, s)):
        assert sum(len(cycles(v)) for v in (p, q, compose(p, q))) == (
            size + 2 * len(components(p, q))
        )
    group = square_group(x, r, y, s)
    group.simplify()
    assert group.countRelations() == 0
    return group.countGenerators(), len(components(y, s))


def main():
    original = (
        48,
        [list(range(18)), list(range(18, 37)), list(range(37, 48))],
        [(17, 36), (35, 47)],
        [0, 1, 18, 19],
    )
    compressed = (6, [[0, 1, 4], [2, 3, 5]], [(4, 5)], [0, 1, 2, 3])
    for closing, rank in (((0, 1, 2, 3), 0), ((2, 1, 0, 3), 1), ((1, 2, 3, 0), 1)):
        before, old_components = filled(*original, closing)
        after, new_components = filled(*compressed, closing)
        assert before == after == rank
        assert old_components == new_components + 1
    print("The 48- and six-sheet square groups agree across the erased white orbit.")


if __name__ == "__main__":
    main()
