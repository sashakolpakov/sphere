"""Trace the punctured flag ball, all alternating returns, and its two-page encoding."""

from collections import Counter
from itertools import permutations

import regina

from verify_planar_anchor_schreier_lifts import connected_planar, relative, sphere
from verify_simultaneous_expanding_anchor import adjacent_flags, regina_table
from verify_two_planar_pages import cycles, doubled_cycle, expanded_anchor, inverse


def flag_template():
    original = regina.Example3.threeSphere()
    assert original.size() == original.countVertices() == 1 and original.isSphere()
    tetra = original.tetrahedron(0)
    flags = list(permutations(range(4)))
    index = {p: i for i, p in enumerate(flags)}
    rows = []
    for flag in flags:
        n0, n1, n2 = adjacent_flags(flag)
        face_gluing = tetra.adjacentGluing(flag[-1])
        n3 = tuple(face_gluing[v] for v in flag)
        rows.append([index[other] for other in (n1, n2, n3, n0)])
    tri = regina_table(rows)
    assert tri.isSphere() and tri.size() == 24
    tri.removeTetrahedronAt(0)
    assert tri.countBoundaryTriangles() == 4 and tri.isBall()
    return rows


def chambers(matchings):
    q = len(matchings[0])
    rev = [inverse(row) for row in matchings]
    return ([[q + row[x] for row in matchings] for x in range(q)]
            + [[row[x] for row in rev] for x in range(q)])


def replace(old, template):
    # The global signs on the two shores use opposite local flag orientations.
    result = []
    for block, partners in enumerate(old):
        for flag, neighbours in enumerate(template[1:], 1):
            new_row = []
            for colour, other in enumerate(neighbours):
                if other:
                    new_row.append(23 * block + other - 1)
                else:
                    new_row.append(23 * partners[colour] + template[0][colour] - 1)
            result.append(new_row)
    return result


def shore_matchings(table):
    side = {0: 0}
    todo = [0]
    while todo:
        a = todo.pop()
        for b in table[a][:3]:
            if b not in side:
                side[b] = 1 - side[a]
                todo.append(b)
    assert len(side) == len(table)
    assert all(side[b] != side[a] for a in side for b in table[a])
    black = sorted(a for a in side if side[a] == 0)
    white = sorted(a for a in side if side[a] == 1)
    assert len(black) == len(white)
    labels = {b: j for j, b in enumerate(white)}
    return [[labels[table[a][c]] for a in black] for c in range(4)], black


def boundary_types(tri):
    return sorted((b.isIdeal(), b.eulerChar(), b.isOrientable()) for b in tri.boundaryComponents())


def check_two_cycle_graph(neighbours, old_size):
    remaining = set(range(len(neighbours)))
    sizes = Counter()
    while remaining:
        component = set()
        todo = [min(remaining)]
        while todo:
            a = todo.pop()
            if a in component:
                continue
            component.add(a)
            adjacent = neighbours[a]
            assert len(set(adjacent)) == len(adjacent) and len(adjacent) in (0, 2)
            todo.extend(adjacent)
        sizes[len(component)] += 1
        remaining -= component
    assert sizes == {10: 2 * old_size, 1: 3 * old_size}


def check(old_rows, template):
    old = chambers(old_rows)
    rebuilt = replace(old, template)
    new_rows, black = shore_matchings(rebuilt)
    assert len(rebuilt) == 23 * len(old) and connected_planar(new_rows[:3])

    # Recover the old coloured partners directly from the four exposed ports.
    for block, neighbours in enumerate(old):
        for colour, port in enumerate(template[0]):
            target = rebuilt[23 * block + port - 1][colour]
            assert divmod(target, 23) == (neighbours[colour], port - 1)

    returned_lengths = []
    neighbours = [[] for _ in black]
    for colour, length in enumerate((6, 4, 4)):
        old_returns = cycles(relative(old_rows[colour], old_rows[3]))
        expected = {frozenset(a for j in c for a in (j, old[j][3])): (length - 1) * len(c)
                    for c in old_returns}
        returns = cycles(relative(new_rows[colour], new_rows[3]))
        internal = Counter()
        across = {}
        for cycle in returns:
            path = [chamber for j in cycle for chamber in (black[j], rebuilt[black[j]][3])]
            sites = {chamber // 23 for chamber in path}
            if len(sites) == 1:
                block, = sites
                assert len(cycle) == length // 2
                internal[block] += 1
            else:
                # The inter-block transitions trace the original alternating circuit.
                seams = [(a // 23, b // 23) for a, b in zip(path, path[1:] + path[:1])
                         if a // 23 != b // 23]
                assert len(seams) * (length - 1) == len(path)
                assert all(seams[j][1] == seams[(j + 1) % len(seams)][0] for j in range(len(seams)))
                assert all(b in (old[a][colour], old[a][3]) for a, b in seams)
                orbit = frozenset(sites)
                assert len(seams) == len(orbit) and orbit not in across
                across[orbit] = len(cycle)
            assert len(cycle) > 1 and (len(cycle) != 2 or len(sites) == 1)
            if len(cycle) == 2:
                a, b = cycle
                neighbours[a].append(b)
                neighbours[b].append(a)
        assert across == expected
        assert internal == {block: 24 // length - 1 for block in range(len(old))}
        returned_lengths.append(Counter(map(len, returns)))
    check_two_cycle_graph(neighbours, len(old_rows[0]))

    old_tri = regina_table(old)
    new_tri = regina_table(rebuilt)
    is_sphere = old_tri.isSphere()
    assert new_tri.isSphere() == is_sphere
    assert old_tri.homology() == new_tri.homology()
    assert boundary_types(old_tri) == boundary_types(new_tri)

    # Construct the two-page table and recover each old return on its colour fibre.
    expanded, contour = expanded_anchor(new_rows[:3])
    q = len(black)
    s = [3 * new_rows[i][j] + i for j in range(q) for i in range(3)]
    t = [3 * new_rows[3][j] + i for j in range(q) for i in range(3)]
    sigma = relative(s, t)
    assert all(p != image for p, image in enumerate(sigma))
    for i in range(3):
        assert all(sigma[3 * j + i] % 3 == i for j in range(q))
        recovered = [sigma[3 * j + i] // 3 for j in range(q)]
        assert recovered == list(relative(new_rows[i], new_rows[3]))
        assert Counter(map(len, cycles(recovered))) == returned_lengths[i]
    assert sphere([*expanded, doubled_cycle(t, contour)]) == is_sphere
    return is_sphere, new_rows[:3]


def main():
    template = flag_template()
    trows, _ = shore_matchings(template)
    for i, length in enumerate((6, 4, 4)):
        assert {2 * len(c) for c in cycles(relative(trows[i], trows[3]))} == {length}
    counts = Counter()
    for rows in ([(0,)] * 3, [(0, 1), (0, 1), (1, 0)],
                 [(0, 1, 2), (1, 0, 2), (0, 2, 1)]):
        fixed = None
        for d in permutations(range(len(rows[0]))):
            is_sphere, anchor = check([*rows, d], template)
            if fixed is not None:
                assert anchor == fixed
            fixed = anchor
            counts[is_sphere] += 1
    assert counts[True] and counts[False]
    print(f"24 template flags, 23 chambers per old chamber, 6/4/4 template circuits, "
          f"spherical={counts[True]}, nonspherical={counts[False]} through both encodings")


if __name__ == "__main__":
    main()
