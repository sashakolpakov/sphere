"""Construct the coned permutation packets and read a permutation from one numerical flag."""

from argparse import ArgumentParser
from collections import Counter
from itertools import pairwise, permutations

from regina import engine as R
from verify_six_edge_permutation_register import register_word


def construct(order, split_switch=False):
    """Left packet i occurs in right position order[i]. Return the table, frame and packet cells."""
    count = len(order)
    if not count or sorted(order) != list(range(count)):
        raise ValueError("Supply a permutation of 0 through k-1, with k positive")
    table = R.Triangulation3()
    names = {}

    def cell(roles):
        index = table.newTetrahedron().index()
        names[index] = roles
        return index

    def glue(a, f, b, g):
        first, second = names[a], names[b]
        image = [g if i == f else second.index(first[i]) for i in range(4)]
        table.tetrahedron(a).join(f, table.tetrahedron(b), R.Perm4(*image))

    rows = ["K", "T", "U", "L", None, "V", "W"]
    if split_switch:
        rows.insert(2, "P")
    width = len(rows)
    right = sorted(range(count), key=order.__getitem__)
    banks = (list(range(count)), right)
    poles = [[value if value is not None else ("exterior", side) for value in rows]
             for side in range(2)]
    packets = {}
    for side, bank in enumerate(banks):
        for position, block in enumerate(bank):
            for end in range(2):
                guard = ("guard", side, position + end)
                for r in range(width):
                    lo, hi = poles[side][r], poles[side][(r + 1) % width]
                    packets[block, side, end, r] = cell((("centre", block), lo, hi, guard))
                for r in range(width):
                    here = packets[block, side, end, r]
                    neighbour = packets[block, side, end, (r + 1) % width]
                    glue(here, 1, neighbour, 2)
        for previous, following in pairwise(bank):
            for r in range(width):
                glue(packets[previous, side, 1, r], 0, packets[following, side, 0, r], 0)
    switched = range(rows.index("T"), rows.index("U"))
    for block in range(count):
        for r in range(width):
            for side in range(2):
                mate = 1 - side if r in switched else side
                glue(packets[block, side, 0, r], 3, packets[block, mate, 1, r], 3)

    spacers, caps = {}, {}
    for side, bank in enumerate(banks):
        next_side = 1 - side
        start_guard, end_guard = ("guard", side, count), ("guard", next_side, 0)
        for r in range(width):
            lo, hi = poles[side][r], poles[side][(r + 1) % width]
            spacers[side, r] = cell((lo, hi, start_guard, end_guard))
        for r in range(width):
            here = spacers[side, r]
            glue(here, 0, spacers[side, (r + 1) % width], 1)
            glue(here, 3, packets[bank[-1], side, 1, r], 0)
            following = packets[banks[next_side][0], next_side, 0, r]
            if r not in (rows.index("L"), rows.index(None)):
                glue(here, 2, following, 0)
                continue
            pole = "L" if r == rows.index("L") else "V"
            cap = cell((("exterior", 0), ("exterior", 1), pole, end_guard))
            caps[side, pole] = cap
            glue(here, 2, cap, next_side)
            glue(cap, side, following, 0)
        glue(caps[side, "L"], 2, caps[side, "V"], 2)
    for pole in ("L", "V"):
        glue(caps[0, pole], 3, caps[1, pole], 3)
    assert table.size() == 4 * width * count + 2 * width + 4
    assert table.isValid() and table.isOrientable() and table.isConnected()
    assert not table.hasBoundaryTriangles()
    return table, (spacers[0, rows.index("V")], (0, 1, 2, 3)), packets


def decode(table, frame):
    cell, corners = frame
    degree = table.tetrahedron(cell).edge(corners[0], corners[1]).degree()
    count, remainder = divmod(degree - 2, 4)
    assert remainder == 0 and count > 0
    word = register_word(table, frame, degree)
    right = word[2 : 2 + 2 * count : 2]
    left = word[2 * count + 3 :: 2]
    assert len(set(left)) == len(set(right)) == count and set(left) == set(right)
    positions = {centre: j for j, centre in enumerate(right)}
    return tuple(positions[centre] for centre in left)


def ribbon_faces(order):
    """Count cycles of spatial successor composed with the mate on the 2k slots."""
    k = len(order)
    mate = [0] * (2 * k)
    for i, j in enumerate(order):
        mate[i] = k + j
        mate[k + j] = i
    remaining = set(range(2 * k))
    count = 0
    while remaining:
        current = next(iter(remaining))
        while current in remaining:
            remaining.remove(current)
            current = (mate[current] + 1) % (2 * k)
        count += 1
    return count


def temporal_candidates(axis, centres):
    """With one temporal edge, reconstruct the left/right words from marked centres alone."""
    word = [e.simplex().vertex(e.vertices()[2]).index() for e in axis]
    word = [a for a in word if a in centres]
    n = len(word)
    assert n == 2 * len(centres) and set(Counter(word).values()) == {2}
    occurrences = {}
    for i, a in enumerate(word):
        occurrences.setdefault(a, []).append(i)
    mate = {i: j for i, j in occurrences.values()}
    mate.update({j: i for i, j in occurrences.values()})
    candidates = set()
    for step in (1, -1):
        positions = [0]
        current = (mate[0] + step) % n
        while current != 0:
            positions.append(current)
            current = (mate[current] + step) % n
        if len(positions) != n:
            continue
        spatial = [word[i] for i in positions]
        for circle in (spatial, spatial[::-1]):
            for start in range(n):
                linear = circle[start:] + circle[:start]
                left, right = linear[:n//2], linear[n//2:]
                if set(left) == set(right) == centres:
                    ranks = {c: i for i, c in enumerate(right)}
                    candidates.add(tuple(ranks[c] for c in left))
    return candidates


def verify(order, split_switch=False, recognise=False):
    t, (cell, corners), packets = construct(order, split_switch)
    signature, iso = t.isoSigDetail()
    canonical = R.Triangulation3.fromIsoSig(signature)
    frame = iso.simpImage(cell), tuple(iso.facetPerm(cell)[i] for i in corners)
    assert decode(canonical, frame) == tuple(order)
    faces = ribbon_faces(order)
    genus = (1 + len(order) - faces) // 2
    assert 2 * genus == 1 + len(order) - faces
    temporal_edges = {t.tetrahedron(packets[i, s, a, 1]).edge(1, 2).index()
                      for i in range(len(order)) for s in range(2) for a in range(2)}
    assert len(temporal_edges) == faces
    if faces == 1:
        axis = t.edge(next(iter(temporal_edges)))
        centres = {t.tetrahedron(packets[i, 0, 0, 1]).vertex(0).index() for i in range(len(order))}
        candidates = temporal_candidates(axis, centres)
        assert tuple(order) in candidates and len(candidates) <= 8 * len(order)
    exceptional = Counter(v.linkEulerChar() for v in t.vertices() if v.isIdeal())
    assert exceptional == (Counter({2 - 2 * genus: 2}) if genus else Counter())
    topology = ""
    if recognise:
        small = R.Triangulation3(t)
        small.simplify()
        if genus == 0:
            assert small.isSphere()
            topology = ", recognized S^3"
        elif genus == 1:
            assert small.isTxI()
            topology = ", recognized torus x interval"
        else:
            topology = f", compact H1 = {small.homology()}"
    return signature, f"N={t.size()}, {faces} temporal edges, link genus {genus}{topology}"


def check_twin_ball():
    """Resolve two consecutive packets and check the marked boundary of the resulting ball."""
    from verify_lune_midpoint_vertices import bisect
    from verify_native_permutation_path_fillings import cap
    from verify_single_cone_slit import insert_cone

    table, _, packets = construct((2, 3, 0, 1))
    axis = table.tetrahedron(packets[0, 0, 0, 1]).edge(1, 2)
    ends = {e.simplex().index(): tuple(e.vertices()[j] for j in (0, 1)) for e in axis}

    def children(cell):
        first = cell + sum(i < cell for i in ends)
        return (first, first + 1) if cell in ends else (first,)

    subdivided, _ = bisect(table, axis)
    initial = subdivided.size()
    for block, pole in ((0, 1), (1, 2)):
        flags = []
        for end in (0, 1):
            cell = packets[block, 0, end, 1]
            child = children(cell)[ends[cell].index(3 - pole)]
            corners = (pole, 3 - pole, 0) if end == 0 else (pole, 0, 3 - pole)
            flags.append((child, 3, corners))
        cap(subdivided, flags, False, False)

    cells = set(range(initial, subdivided.size()))
    for (block, _, _, _), cell in packets.items():
        if block < 2:
            cells.update(children(cell))
    local = R.Triangulation3()
    indices = {cell: local.newTetrahedron().index() for cell in sorted(cells)}
    for cell, i in indices.items():
        tet = subdivided.tetrahedron(cell)
        for f in range(4):
            other, perm = tet.adjacentTetrahedron(f).index(), tet.adjacentGluing(f)
            if other in indices and (cell, f) < (other, perm[f]):
                local.tetrahedron(i).join(f, local.tetrahedron(indices[other]), perm)

    pole, = [v for v in local.vertices() if not v.isValid()]
    link = pole.buildLink()
    assert link.isOrientable() and link.isConnected() and link.eulerChar() == 0
    assert link.countBoundaryComponents() == 2
    # An interior four-edge circle of that annulus in the numbering above.
    flags = [(57, 3, (1, 0, 2)), (1, 3, (1, 2, 0)),
             (64, 0, (2, 3, 1)), (58, 3, (2, 1, 0))]
    assert all(local.tetrahedron(c).vertex(cs[0]) == pole for c, _, cs in flags)
    insert_cone(local, [('P', i, (i+1) % 4) for i in range(4)], flags, check_closed=False)
    assert local.size() == 96 and local.countBoundaryTriangles() == 32
    small = R.Triangulation3(local)
    small.simplify()
    assert small.isBall()

    rims, guards = {}, set()
    for row in range(7):
        for half in range(2 if row == 1 else 1):
            edges = []
            for side in range(2):
                for end in range(2):
                    # The outer shores belong respectively to the first and second twin.
                    cell = packets[end, side, end, row]
                    offset = ends[cell].index(2 - half) if row == 1 else 0
                    tet = local.tetrahedron(indices[children(cell)[offset]])
                    assert tet.adjacentTetrahedron(0) is None
                    guards.add(tet.vertex(3).index())
                    edge = tet.edge(1, 2)
                    edges.append(edge.index())
                    rims.setdefault(tet.vertex(3).index(), []).append(
                        (tet.vertex(1).index(), tet.vertex(2).index()))
            expected = [0, 1, 1, 0] if row == 1 else [0, 0, 1, 1]
            assert len(set(edges)) == 2
            assert edges == [list(dict.fromkeys(edges))[i] for i in expected]
    assert len(guards) == 4
    for ring in rims.values():
        assert len(ring) == len({p for p, _ in ring}) == 8
        assert all(p[1] == q[0] for p, q in zip(ring, ring[1:] + ring[:1]))
    print("96-tetrahedron twin ball, four octagonal fans, crossed on both TP and PU")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int, nargs="*")
    parser.add_argument("--all-width", type=int)
    parser.add_argument("--split-switch", action="store_true")
    parser.add_argument("--recognise", action="store_true")
    parser.add_argument("--check-twin", action="store_true")
    args = parser.parse_args()
    if args.check_twin:
        check_twin_ball()
    if args.all_width is not None:
        if args.order or args.all_width < 1:
            parser.error("--all-width takes a positive width and no explicit permutation")
        signatures = set()
        total = 0
        for order in permutations(range(args.all_width)):
            sig, _ = verify(order, args.split_switch, args.recognise)
            signatures.add(sig)
            total += 1
        print(f"{total} decoded permutations, {len(signatures)} distinct unmarked tables")
    else:
        order = args.order or (2, 0, 3, 1)
        print(verify(order, args.split_switch, args.recognise)[1])
