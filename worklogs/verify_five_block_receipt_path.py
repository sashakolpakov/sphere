"""Read five successive blocks from the edges of one rooted triangulated sphere."""

from itertools import combinations, pairwise

from verify_alternating_link_separators import (
    R,
    gate,
    launch,
    print_on_faces,
    q,
    rotation,
    seed,
    true_edges,
)
from verify_cross_block_receipt_gate import receipt_gate

# Block, numerical flank at its near station, the two flanks of its private
# print, and the lengths of the incoming and private separating circles.
CERTIFICATE = (
    (1, 19, (16, 20), (3, 3)),
    (0, 8, (7, 11), (3, 5)),
    (4, 46, (43, 47), (3, 8)),
    (2, 26, (25, 29), (3, 5)),
    (3, 37, (34, 38), (3, 5)),
)


def rooted_rail(tri, names, rim):
    """Read physical vertices along tH starting with the ordered q0,q1 flags."""
    (rail,) = true_edges(tri, names["t"], names["H"])
    ring = rotation(rail)
    assert len(ring) == len(rim)
    (start,) = [i for i, v in enumerate(ring) if v == names[q(0)]]
    (direction,) = [d for d in (-1, 1) if ring[(start + d) % len(ring)] == names[q(1)]]
    return [ring[(start + direction * i) % len(ring)] for i in range(len(ring))]


def check():
    blocks = len(CERTIFICATE)
    width = 4 * blocks + 2
    tri, names, rim = seed(width)
    initial_size = tri.size()
    names, _ = launch(tri, names, 1, 3 * blocks + 2)
    assert tri.size() == initial_size + 2
    head = None
    predecessor_flank = None
    lengths = []
    for block, near, private, expected in CERTIFICATE:
        station = 3 * block + 3
        destination = gate(tri, names, station).index()
        if head is None:
            far = 4 * blocks + 2 - block
            head = gate(tri, names, far).index()
            predecessor_flank = q(3 * far - 1)
            gates = destination, head
        else:
            gates = head, destination

        # Each choice below is a pair of actual opposite vertices of a
        # switched face. After the first block this is the cross-block edge.
        incoming = (q(near), predecessor_flank)
        tri, names, read, _, first = print_on_faces(tri, names, gates, incoming)
        assert read == incoming
        private_gates = [
            gate(tri, names, station + offset).index() for offset in (-1, 1)
        ]
        flanks = tuple(q(i) for i in private)
        tri, names, read, pole, second = print_on_faces(
            tri, names, private_gates, flanks
        )
        assert read == flanks and (first, second) == expected
        lengths.append((first, second))
        if len(lengths) < blocks:
            names, head = receipt_gate(tri, names, pole, incoming)
            predecessor_flank = q(near)

    # Position on the oriented numerical rail identifies a block. The two
    # private vertices of its near station are the possible printed ends.
    rail = rooted_rail(tri, names, rim)
    assert rail == [names[label] for label in rim]
    slots = [
        [rail[3 * (3 * block + 3) + offset] for offset in (-1, 1)]
        for block in range(blocks)
    ]
    assert len({v for slot in slots for v in slot}) == 2 * blocks
    edges = {
        (i, j)
        for i, j in combinations(range(blocks), 2)
        if any(true_edges(tri, x, y) for x in slots[i] for y in slots[j])
    }
    order = [row[0] for row in CERTIFICATE]
    assert edges == {tuple(sorted(pair)) for pair in pairwise(order)}
    assert tri.size() == initial_size + 2 + sum(
        2 + 2 * (a + b) for a, b in lengths
    ) + 3 * (blocks - 1)
    assert tri.size() == 450 and tri.isClosed() and tri.isValid()
    copy = R.Triangulation3(tri)
    copy.simplify()
    assert copy.isSphere()
    print(f"450 tetrahedra; separator lengths {lengths}; decoded edges {sorted(edges)}")


if __name__ == "__main__":
    check()
