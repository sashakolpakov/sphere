"""Verify a two-port, six-cube sphere and its rank-preserving connected sums.

Run with Regina on PYTHONPATH, for example
    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_embedded_dipole_cube.py

Each cube face key is (cube, axis, bit). Its entry is the adjacent cube
and the permutation taking the three source axes to the target axes.
The bit is preserved. The normalization follows the actual square gluings.
"""

from itertools import combinations, pairwise, permutations, product

import verify_alternating_johansson_pairs as diagrams
from verify_johansson_cube_fillings import cubical_filling, regina

ORDERS = tuple(permutations(range(3)))
FACETS = ((3, 0, 1), (4, 1, 0), (3, 1, 2), (4, 2, 1), (3, 2, 0), (4, 0, 2))
FACE_MATCHING = (0, 1, 4, 5, 2, 3)
CORNER_PHASE = (1, 2, 2, 1, 2, 1)


def seed():
    directed = {
        (face[k], face[(k + 1) % 3]): 3 * i + k
        for i, face in enumerate(FACETS)
        for k in range(3)
    }
    theta = tuple(3 * i + (k + 1) % 3 for i in range(len(FACETS)) for k in range(3))
    a = tuple(
        theta[directed[face[(k + 1) % 3], face[k]]] for face in FACETS for k in range(3)
    )
    mate = tuple(
        3 * FACE_MATCHING[i] + (CORNER_PHASE[i] - k) % 3
        for i in range(len(FACETS))
        for k in range(3)
    )
    b = diagrams.compose(diagrams.inverse(mate), diagrams.compose(a, mate))
    assert diagrams.planar(a, b)
    return from_rotations(a, b, theta)


def four_cube_block():
    a = (3, 6, 4, 0, 11, 1, 10, 9, 2, 7, 5, 8)
    b = (3, 1, 0, 9, 2, 6, 10, 4, 11, 7, 5, 8)
    theta = tuple(3 * i + (k + 1) % 3 for i in range(4) for k in range(3))
    return from_rotations(a, b, theta)


def from_rotations(a, b, theta):
    assert diagrams.perfect(diagrams.compose(b, theta))
    assert diagrams.perfect(diagrams.compose(a, diagrams.inverse(theta)))

    # On a square the missing axis is fixed; the other two are read at x=theta[axis].
    back = diagrams.inverse(b)
    table = {}
    for i in range(len(theta) // 3):
        for axis in range(3):
            x = theta[3 * i + axis]
            for bit, y in ((0, a[x]), (1, back[x])):
                target = tuple((y % 3 + x % 3 - j) % 3 for j in range(3))
                table[i, axis, bit] = (y // 3, target)
    return table, cubical_filling(a, b, theta)


def splice(left, port_l, right, port_r, axis_map=(0, 1, 2)):
    """Glue the boundaries of two embedded cubes using an axis map from left to right."""
    li = {i: j for j, i in enumerate(sorted({k[0] for k in left} - {port_l}))}
    ri = {
        i: len(li) + j for j, i in enumerate(sorted({k[0] for k in right} - {port_r}))
    }
    table = {}
    for side, port, own, other, other_port, opposite, change_axes in (
        (left, port_l, li, right, port_r, ri, axis_map),
        (right, port_r, ri, left, port_l, li, diagrams.inverse(axis_map)),
    ):
        for (cube, axis, bit), (across, axes) in side.items():
            if cube == port:
                assert across != port
                continue
            if across == port:
                across_axes = diagrams.compose(change_axes, axes)
                far, out = other[other_port, across_axes[axis], bit]
                target = opposite[far], diagrams.compose(out, across_axes)
            else:
                target = own[across], axes
            table[own[cube], axis, bit] = target
    return table, li, ri


def triangulate(table):
    count = len(table) // 6
    tri = regina.Triangulation3()
    tets = {
        (cube, order): tri.newTetrahedron() for cube in range(count) for order in ORDERS
    }
    identity = regina.Perm4()
    for (cube, order), tet in tets.items():
        for deleted in range(4):
            if tet.adjacentTetrahedron(deleted) is not None:
                continue
            if deleted in (1, 2):
                target = list(order)
                target[deleted - 1], target[deleted] = (
                    target[deleted],
                    target[deleted - 1],
                )
                other = cube, tuple(target)
            else:
                axis, bit = (order[0], 1) if deleted == 0 else (order[2], 0)
                adjacent, axes = table[cube, axis, bit]
                assert table[adjacent, axes[axis], bit] == (
                    cube,
                    diagrams.inverse(axes),
                )
                other = adjacent, tuple(axes[j] for j in order)
            tet.join(deleted, tets[other], identity)
    return tri


def classes(items, neighbours):
    """Connected components, retaining a representative for each item."""
    remaining = set(items)
    rep = {}
    while remaining:
        root = remaining.pop()
        queue = [root]
        for item in queue:
            rep[item] = root
            for new in neighbours(item):
                if new in remaining:
                    remaining.remove(new)
                    queue.append(new)
    return rep


def normalization(table):
    cubes = range(len(table) // 6)
    squares = [(cube, normal) for cube in cubes for normal in range(3)]

    def adjacent_square(sq):
        cube, normal = sq
        for axis in range(3):
            if axis == normal:
                continue
            for bit in (0, 1):
                adj, axes = table[cube, axis, bit]
                yield adj, axes[normal]

    surface = classes(squares, adjacent_square)
    corners = [
        (c, j, bits) for c, j in squares for bits in range(8) if not bits & (1 << j)
    ]

    def adjacent_corner(corner):
        cube, normal, bits = corner
        for axis in range(3):
            if axis == normal:
                continue
            adj, axes = table[cube, axis, (bits >> axis) & 1]
            new_bits = sum(1 << axes[k] for k in range(3) if bits & (1 << k))
            yield adj, axes[normal], new_bits

    vertices = classes(corners, adjacent_corner)
    # Every square contributes four sides, each paired with a distinct face-side.
    euler = {component: 0 for component in surface.values()}
    for component in surface.values():
        euler[component] -= 1
    for cube, normal, _ in set(vertices.values()):
        euler[surface[cube, normal]] += 1
    return sorted(euler.values()), surface


def link_path(table, port, bit):
    """Read the path of four-cliques in the link at the lower or upper pole."""

    def adjacent_germs(germ):
        cube, direction = germ
        for axis in range(3):
            if axis != direction:
                adj, axes = table[cube, axis, bit]
                yield adj, axes[direction]

    cubes = range(len(table) // 6)
    germs = classes(product(cubes, range(3)), adjacent_germs)
    faces = [frozenset(germs[c, axis] for axis in range(3)) for c in cubes]
    assert all(len(face) == 3 for face in faces) and len(set(faces)) == len(faces)
    edges = {frozenset(e) for face in faces for e in combinations(face, 2)}
    cliques = {
        frozenset(vertices)
        for vertices in combinations(set(germs.values()), 4)
        if all(frozenset(e) in edges for e in combinations(vertices, 2))
    }
    neighbours = {
        clique: {other for other in cliques if len(clique & other) == 3}
        for clique in cliques
    }
    assert all(len(ns) in (1, 2) for ns in neighbours.values())
    assert sum(len(ns) == 1 for ns in neighbours.values()) == 2
    (start,) = (c for c in cliques if faces[port] <= c)
    assert len(neighbours[start]) == 1
    path = [start]
    while available := neighbours[path[-1]] - set(path):
        (successor,) = available
        path.append(successor)
    assert len(path) == len(cliques) == (len(table) // 6 - 2) // 2
    return germs, path


def equality_word(path):
    separators = [a & b for a, b in pairwise(path)]
    bits = []
    for i in range(1, len(separators) - 1, 2):
        before = separators[i - 1] & separators[i]
        after = separators[i] & separators[i + 1]
        assert len(before) == len(after) == 2
        bits.append(int(before == after))
    return tuple(bits)


def colored_link(germs, path, port):
    """Propagate the port's three axis colors through the four-cliques."""
    colors = {germs[port, j]: j for j in range(3)}
    (last,) = path[0] - colors.keys()
    colors[last] = 3
    missing = []
    for i, (clique, successor) in enumerate(pairwise(path)):
        (entering,) = successor - clique
        (leaving,) = clique - successor
        color = colors[leaving]
        assert entering not in colors
        colors[entering] = color
        if i % 2 == 0:
            missing.append(color)
    return colors, tuple(missing)


def seed_charts(table, start, end):
    charts = []
    for pole in (0, 1):
        germs, path = link_path(table, start, pole)
        colors, (apex,) = colored_link(germs, path, start)
        outgoing = tuple(colors[germs[end, axis]] for axis in range(3))
        charts.append((apex, outgoing))
    return charts


def decode_axis_maps(charts, words):
    """Determine each splice from the missing colors on both new equators."""
    apex_axes = [chart[0] for chart in charts]
    assert len(set(apex_axes)) == 2
    output = [chart[1] for chart in charts]
    assert tuple(word[0] for word in words) == tuple(apex_axes)
    maps = []
    for new_colors in zip(*(word[1:] for word in words)):
        inverse_axes = [None] * 3
        for pole, incoming in enumerate(apex_axes):
            inverse_axes[incoming] = output[pole].index(new_colors[pole])
        (missing,) = set(range(3)) - set(inverse_axes)
        inverse_axes[inverse_axes.index(None)] = missing
        maps.append(diagrams.inverse(inverse_axes))
        for pole, (_, transfer) in enumerate(charts):
            incoming = [output[pole][j] for j in inverse_axes]
            (fourth,) = set(range(4)) - set(incoming)
            palette = [*incoming, fourth]
            output[pole] = tuple(palette[j] for j in transfer)
    return tuple(maps)


def embedded_cubes(tri):
    result = []
    for cube in range(tri.size() // 6):
        corners = {}
        for i, order in enumerate(ORDERS):
            tet = tri.tetrahedron(6 * cube + i)
            bits = 0
            for rank in range(4):
                vertex = tet.vertex(rank).index()
                assert corners.setdefault(bits, vertex) == vertex
                if rank < 3:
                    bits |= 1 << order[rank]
        if len(set(corners.values())) == 8:
            result.append(cube)
    return result


def verify_seed_symmetries(block):
    a, b, s = (1, 0, 2), (2, 1, 0), (0, 2, 1)
    symmetries = (
        ((0, 1, 4, 5, 2, 3), (a, b, b, a, b, a), 1),
        ((1, 0, 3, 2, 5, 4), (s,) * 6, 0),
    )
    for cubes, axes, flip in symmetries:
        for (c, direction, bit), (d, across) in block.items():
            neighbour, target = block[cubes[c], axes[c][direction], bit ^ flip]
            assert neighbour == cubes[d]
            assert diagrams.compose(target, axes[c]) == diagrams.compose(
                axes[d], across
            )


def word_orbit(word):
    a, b, s = (1, 0, 2), (2, 1, 0), (0, 2, 1)

    def reverse_ranks(row):
        return tuple(diagrams.compose(a, diagrams.compose(g, b)) for g in row)

    def exchange_ports(row):
        return tuple(
            diagrams.compose(s, diagrams.compose(diagrams.inverse(g), s))
            for g in reversed(row)
        )

    h, t = reverse_ranks(word), exchange_ports(word)
    assert exchange_ports(h) == reverse_ranks(t)
    return min(word, h, t, exchange_ports(h))


def check_splice_words(block):
    verify_seed_symmetries(block)
    charts = [seed_charts(block, start, 1 - start) for start in (0, 1)]
    assert [tuple(a for a, _ in pair) for pair in charts] == [(0, 1), (0, 2)]
    letter = {
        (0, 1, 2): (1, 0),
        (0, 2, 1): (1, 1),
        (1, 0, 2): (0, 0),
        (1, 2, 0): (0, 0),
        (2, 0, 1): (0, 1),
        (2, 1, 0): (0, 0),
    }
    first_link_words = set()
    two_link_words = set()
    orbit_to_signature = {}
    signature_to_orbit = {}
    for word in product(ORDERS, repeat=3):
        table, left, right = block, 0, 1
        for axes in word:
            table, li, ri = splice(table, right, block, 0, axes)
            left, right = li[left], ri[1]
        equality = tuple(zip(*(letter[axes] for axes in word)))
        for direction, start in enumerate((left, right)):
            words = []
            for pole in (0, 1):
                germs, path = link_path(table, start, pole)
                bits = equality_word(path)
                assert bits == (equality[pole][::-1] if direction else equality[pole])
                _, equators = colored_link(germs, path, start)
                words.append(equators)
            baseline = (
                tuple(diagrams.inverse(m) for m in reversed(word))
                if direction
                else word
            )
            assert decode_axis_maps(charts[direction], words) == baseline
        first_link_words.add(min(equality[0], equality[0][::-1]))
        two_link_words.add(equality)
        tri = triangulate(table)
        assert tri.isValid() and tri.isClosed() and tri.isOrientable()
        assert {left, right} == set(embedded_cubes(tri))
        assert normalization(table)[0] == [-10]
        orbit = word_orbit(word)
        signature = tri.isoSig()
        assert orbit_to_signature.setdefault(orbit, signature) == signature
        assert signature_to_orbit.setdefault(signature, orbit) == orbit
    assert len(first_link_words) == 6 and len(two_link_words) == 64
    assert len(orbit_to_signature) == len(signature_to_orbit) == 68
    print("4 blocks: 8 rank-0 words (6 up to reversal), 64 two-link equality words")
    print(
        "4 blocks: decoded all 216 axis-map words from both ends of the two colored links"
    )
    print(
        "4 blocks: the 68 symmetry orbits equal the 68 unmarked Regina isomorphism classes"
    )


def check_genus_increment(block):
    increment, reference = four_cube_block()
    tri = triangulate(increment)
    assert tri.isoSig() == reference.isoSig() and tri.isSphere()
    assert {2, 3} <= set(embedded_cubes(tri))
    euler, surface = normalization(increment)
    assert euler == [2, 2]
    for port in (2, 3):
        assert len({surface[port, axis] for axis in range(3)}) == 2
    table, left, right = block, 0, 1
    for genus in (1, 2):
        table, li, ri = splice(table, right, increment, 2)
        left, right = li[left], ri[3]
        tri = triangulate(table)
        assert (
            tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
        )
        assert tri.size() == 6 * (6 + 2 * genus)
        assert normalization(table)[0] == [2 - 2 * genus]
        assert {left, right} <= set(embedded_cubes(tri))
        print(f"4-cube increment {genus}: {tri.size() // 6} cubes, genus {genus}, S^3")


def main():
    block, reference = seed()
    table = block
    left_port, right_port = 0, 1
    for copies in range(1, 4):
        tri = triangulate(table)
        assert tri.isValid() and tri.isClosed() and tri.isOrientable()
        assert tri.isSphere()
        vertices = [
            sum(v.embedding(0).vertex() == rank for v in tri.vertices())
            for rank in range(4)
        ]
        assert vertices == [1, 3, 3, 1]
        assert normalization(table)[0] == [2 - 4 * (copies - 1)]
        if copies == 1:
            assert tri.isoSig() == reference.isoSig()
        ports = embedded_cubes(tri)
        assert left_port in ports and right_port in ports
        assert tri.size() == 6 * (4 * copies + 2)
        print(
            f"{copies} block(s): {tri.size() // 6} cubes, "
            f"normalization genus {2 * (copies - 1)}, embedded cubes {ports}, S^3"
        )
        if copies < 3:
            table, li, ri = splice(table, right_port, block, 0)
            left_port, right_port = li[left_port], ri[1]
    check_splice_words(block)
    check_genus_increment(block)


if __name__ == "__main__":
    main()
