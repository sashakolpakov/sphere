"""Check projected dual-edge rows against the turn graph of unpaired tetrahedral faces.

Each port (t, i, j) denotes the edge missing vertices i,j on tetrahedron t,
viewed on face i. No triangulation software is required by the checks.
"""

from itertools import combinations


def fixture_tables():
    # The Regina isomorphism signatures identify the three small face tables.
    identity = "0123"
    yield "one-tetrahedron sphere bkaagj", [
        [(0, "1230"), (0, "3012"), (0, "0132"), (0, "0132")],
    ], 0
    yield "doubled tetrahedron cPcbbbaaa", [
        [(1, identity)] * 4, [(0, identity)] * 4,
    ], 0
    yield "sphere bundle cMcabbjaj", [
        [(0, "3012"), (1, identity), (1, identity), (0, "1230")],
        [(1, "3012"), (0, identity), (0, identity), (1, "1230")],
    ], 1

    # Five facets of the boundary of the 4-simplex, using ambient vertex names.
    facets = [tuple(v for v in range(5) if v != t) for t in range(5)]
    table = []
    for t, facet in enumerate(facets):
        row = []
        for opposite in facet:
            gluing = tuple(facets[opposite].index(t if v == opposite else v) for v in facet)
            row.append((opposite, gluing))
        table.append(row)
    yield "boundary of the 4-simplex", table, 0
    yield sphere_product_fixture()


def sphere_product_fixture():
    """Triangulate the doubled triangle times a single period of the circle."""
    tetrahedra = []
    for shore in range(2):
        for j in range(3):
            vertices = [(i, 0) for i in range(j + 1)] + [(i, 1) for i in range(j, 3)]
            tetrahedra.append((shore, vertices))
    patches = {}
    horizontal = set()
    for t, (shore, vertices) in enumerate(tetrahedra):
        for i in range(4):
            facet = tuple(v for j, v in enumerate(vertices) if i != j)
            if len({time for _, time in facet}) == 1:
                key = ("horizontal", shore)
                labels = tuple(v for v, _ in facet)
                horizontal.add((t, i))
            else:
                lateral = len({v for v, _ in facet}) == 2
                key = ("lateral" if lateral else shore, tuple(sorted(facet)))
                labels = facet
            slots = [j for j in range(4) if i != j]
            patches.setdefault(key, []).append(((t, i), dict(zip(labels, slots))))
    table = [[None] * 4 for _ in tetrahedra]
    for pair in patches.values():
        assert len(pair) == 2
        for ((t, i), source), ((u, j), target) in (pair, pair[::-1]):
            gluing = [None] * 4
            gluing[i] = j
            for label, slot in source.items():
                gluing[slot] = target[label]
            table[t][i] = (u, tuple(gluing))
    return "triangular-prism sphere times circle", table, 1, horizontal


def face_data(table, excluded_from_tree=()):
    mates = {}
    face_pairs = set()
    for t, tetrahedron in enumerate(table):
        for i, (neighbour, gluing) in enumerate(tetrahedron):
            g = tuple(map(int, gluing))
            assert sorted(g) == list(range(4))
            face_pairs.add(tuple(sorted(((t, i), (neighbour, g[i])))))
            for j in range(4):
                if j != i:
                    mates[t, i, j] = (neighbour, g[i], g[j])
    assert all(mate != p and mates[mate] == p for p, mate in mates.items())

    # Breadth-first dual tree rooted at tetrahedron zero.
    seen = {0}
    order = [0]
    tree = set()
    for t in order:
        for i, (neighbour, gluing) in enumerate(table[t]):
            if neighbour not in seen and (t, i) not in excluded_from_tree:
                seen.add(neighbour)
                order.append(neighbour)
                tree.add(tuple(sorted(((t, i), (neighbour, int(gluing[i]))))))
    assert len(tree) == len(table) - 1
    generators = sorted(face_pairs - tree)
    assert len(generators) == len(table) + 1
    name = {spot: index for index, pair in enumerate(generators) for spot in pair}
    return mates, generators, name


def tetrahedral_turn(port):
    t, i, j = port
    return t, j, i


def edge_rows(mates):
    """Trace the oriented occurrences of each unoriented primal edge."""
    unused = set(mates)
    rows = []
    while unused:
        p = start = min(unused)
        occurrences = []
        while p in unused:
            occurrences.append(p)
            unused.remove(p)
            unused.remove(mates[p])
            p = tetrahedral_turn(mates[p])
        assert p == start
        rows.append(occurrences)
    return rows


def binary_row(row, name):
    bits = 0
    for p in row:
        if p[:2] in name:
            bits ^= 1 << name[p[:2]]
    return bits


def binary_rank(words):
    pivots = {}
    for word in words:
        while word:
            pivot = word.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = word
                break
            word ^= pivots[pivot]
    return len(pivots)


def turn_after_installing(ports, mates, name, remaining):
    """Only traverses face mates on the tree or on installed generator spots."""
    active = {p for p in ports if name.get(p[:2]) in remaining}
    turns = {}
    for p in active:
        q = tetrahedral_turn(p)
        while q not in active:
            assert q in ports and name.get(q[:2]) not in remaining
            q = tetrahedral_turn(mates[q])
        turns[p] = q
    assert all(q != p and turns[q] == p for p, q in turns.items())
    return turns


def components(vertices, edges):
    neighbours = {v: set() for v in vertices}
    for a, b in edges:
        neighbours[a].add(b)
        neighbours[b].add(a)
    parts = set()
    unseen = set(vertices)
    while unseen:
        vertex = unseen.pop()
        part = {vertex}
        stack = [vertex]
        while stack:
            fresh = neighbours[stack.pop()] & unseen
            unseen.difference_update(fresh)
            part.update(fresh)
            stack.extend(fresh)
        parts.add(frozenset(part))
    return parts


def compare(rows, ports, mates, generators, name, remaining):
    turns = turn_after_installing(ports, mates, name, remaining)
    spots = {s for index in remaining for s in generators[index]}
    turn_edges = [(p[:2], q[:2]) for p, q in turns.items()]
    turn_parts = components(spots, turn_edges)

    # Independently project the original row words by literal variable deletion.
    row_edges = []
    for row in rows:
        projected = [name[p[:2]] for p in row if name.get(p[:2]) in remaining]
        row_edges.extend(zip(projected, projected[1:]))
    row_parts = components(remaining, row_edges)
    lifted = {
        frozenset(spot for index in part for spot in generators[index])
        for part in row_parts
    }
    with_mates = components(spots, turn_edges + [generators[i] for i in remaining])
    assert with_mates == lifted  # no rank assumption in this equality
    return turn_parts == lifted


def check(name_of_example, table, expected_nullity, excluded_from_tree=()):
    mates, generators, name = face_data(table, excluded_from_tree)
    rows = edge_rows(mates)
    bits = [binary_row(row, name) for row in rows]
    width = len(generators)
    assert width - binary_rank(bits) == expected_nullity
    row_numbers = tuple(range(len(rows)))
    # Check all independent full-rank choices, as well as the full raw stock.
    stocks = {row_numbers}
    for subset in combinations(row_numbers, width):
        if binary_rank(bits[i] for i in subset) == width:
            stocks.add(subset)
    if name_of_example == "doubled tetrahedron cPcbbbaaa":
        # A dependent stock covering every variable, to test restriction too.
        stocks.add((0, 5))
    full_checks = deficient_checks = strict = 0
    for subset in sorted(stocks):
        selected = [rows[i] for i in subset]
        ports = {q for row in selected for p in row for q in (p, mates[p])}
        for mask in range(1 << width):
            remaining = {i for i in range(width) if mask & (1 << i)}
            equal = compare(selected, ports, mates, generators, name, remaining)
            if binary_rank(bits[i] & mask for i in subset) == len(remaining):
                assert equal, (name_of_example, subset, mask)
                full_checks += 1
            else:
                deficient_checks += 1
                strict += not equal
    print(f"{name_of_example}: {len(stocks)} row stocks, "
          f"{full_checks} full rank, {deficient_checks} deficient, "
          f"{strict} strict component refinements")
    if excluded_from_tree:
        # Gluing all non-horizontal faces leaves two disjoint boundary spheres.
        horizontal_names = {name[spot] for spot in excluded_from_tree}
        assert len(horizontal_names) == 2
        assert not compare(rows, set(mates), mates, generators, name, horizontal_names)
    return strict


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This verifier requires enabled assertions.")
    contrasts = sum(check(*fixture) for fixture in fixture_tables())
    assert contrasts > 0
