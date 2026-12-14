"""Check the shared stellar-subdivision cost for noncrossing record batches."""

from argparse import ArgumentParser
from collections import defaultdict, deque

from regina import engine as R
from verify_degree_one_chronological_edges import (
    angular_word,
    edges_between,
    fixture,
    flatten_pure_edge,
)
from verify_repeated_radial_splices import bisect_map, images


def flip_marked_face(table, marked, face):
    """Move through the face and transport the named material vertices."""
    before = R.Triangulation3(table)
    for tet in table.tetrahedra():
        tet.setDescription(str(tet.index()))
    assert table.pachner(face)
    transfer = images(
        before,
        table,
        {
            int(tet.description()): [(tet.index(), range(4))]
            for tet in table.tetrahedra()
            if tet.description()
        },
    )
    for tet in table.tetrahedra():
        old = int(tet.description()) if tet.description() else None
        tet.setDescription("" if old is None else before.tetrahedron(old).description())
    return {key: next(iter(transfer[value])) for key, value in marked.items()}


def print_batch(table, vertices, chords):
    """Print pairwise endpoint-disjoint noncrossing chords and restore the rail."""
    table = R.Triangulation3(table)
    vertices = dict(vertices)
    original_size = table.size()
    m, a = vertices["m"], vertices["a"]
    (rail,) = edges_between(table, m, a)
    position = {v: i for i, v in enumerate(angular_word(rail))}
    assert len(position) == rail.degree()
    old_degree = rail.degree()
    assert len({x for pair in chords for x in pair}) == 2 * len(chords)

    records = []
    for x, y in chords:
        vx, vy = vertices[x], vertices[y]
        # The endpoints have yet to be used. They lie in one common daughter
        # precisely when this chord crosses none of the earlier chords.
        (region,) = [
            e for e in edges_between(table, m, a) if {vx, vy} <= set(angular_word(e))
        ]
        row = angular_word(region)
        first_new = table.size()
        assert table.move02(region, row.index(vx), row.index(vy))
        records.append((x, y, first_new))

    def region_key(edge, original_names):
        return frozenset(original_names[v] for v in angular_word(edge))

    edge_regions = {
        e.index(): region_key(e, position) for e in edges_between(table, m, a)
    }
    assert len(set(edge_regions.values())) == len(chords) + 1
    adjacency = defaultdict(list)
    for x, y, i in records:
        tet = table.tetrahedron(i)
        local = [tet.vertex(k).index() for k in range(4)]
        record = tet.edge(local.index(vertices[x]), local.index(vertices[y]))
        assert record.degree() == 2
        sides = []
        for emb in record.embeddings():
            cell = emb.simplex()
            cols = [cell.vertex(j).index() for j in range(4)]
            sides.append(edge_regions[cell.edge(cols.index(m), cols.index(a)).index()])
        left, right = sides
        adjacency[left].append((right, x, y))
        adjacency[right].append((left, x, y))
    (root,) = [key for key in adjacency if position[vertices["guard"]] in key]
    queue = deque([root])
    seen = {root}
    branches = []
    while queue:
        parent = queue.popleft()
        for child, x, y in adjacency[parent]:
            if child not in seen:
                seen.add(child)
                branches.append((parent, child, x, y))
                queue.append(child)
    assert len(branches) == len(chords)
    sector_marks = {f"sector-{j}": v for v, j in position.items()}
    temp = dict(vertices, **sector_marks)
    midpoint_names = {child: f"mid-{j}" for j, (_, child, _, _) in enumerate(branches)}
    total = 0
    for _, child, _, _ in branches:
        original_names = {temp[f"sector-{j}"]: j for j in range(old_degree)}
        (rail,) = [
            edge
            for edge in edges_between(table, temp["m"], temp["a"])
            if region_key(edge, original_names) == child
        ]
        total += rail.degree()
        table, transfer, mid = bisect_map(table, rail)
        temp = {key: transfer[v] for key, v in temp.items()}
        temp[midpoint_names[child]] = mid

    degrees = {}
    for parent, child, x, y in branches:
        m, a, r, vx, vy = (temp[k] for k in ("m", "a", midpoint_names[child], x, y))
        (face,) = [
            f
            for f in table.triangles()
            if {f.vertex(j).index() for j in range(3)} == {m, vx, vy}
            and {g.simplex().vertex(g.face()).index() for g in f.embeddings()} == {a, r}
        ]
        temp = flip_marked_face(table, temp, face)
        m, a, r, vx, vy = (temp[k] for k in ("m", "a", midpoint_names[child], x, y))
        (fresh,) = [
            e
            for e in edges_between(table, a, r)
            if e.degree() == 3 and set(angular_word(e)) == {m, vx, vy}
        ]
        table, transfer = flatten_pure_edge(table, fresh, a, r)
        temp = {key: transfer[v] for key, v in temp.items()}
        degrees[x, y] = 1 if parent == root else 2

    (rail,) = edges_between(table, temp["m"], temp["a"])
    names = {temp[f"sector-{j}"]: j for j in range(old_degree)}
    row = [names[v] for v in angular_word(rail)]
    k = row.index(0)
    row = row[k:] + row[:k]
    assert row in (list(range(old_degree)), [0, *reversed(range(1, old_degree))])
    assert table.size() == original_size + total
    assert total <= old_degree + 2 * len(chords)
    assert table.isValid() and table.isClosed() and table.isSphere()
    return table, {key: temp[key] for key in vertices}, total, degrees


def region_loops(table, vertices, chords):
    """Read the two outside skirt loops at each marked true edge."""
    result = {}
    for x, y in chords:
        (record,) = edges_between(table, vertices[x], vertices[y])
        loops = set()
        for flag in record.embeddings():
            tet = flag.simplex()
            ends = [k for k in range(4) if tet.vertex(k).index() == vertices["a"]]
            assert len(ends) == 2
            loops.add(tet.edge(*ends).index())
        assert len(loops) == record.degree()
        result[x, y] = loops
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=int, default=6)
    args = parser.parse_args()
    if args.pairs < 2:
        parser.error("use at least two pairs")
    count = args.pairs
    # Intervening unused slots ensure the chord records are fresh endpoint
    # pairs, including the innermost pair of each nested matching.
    table, vertices = fixture(4 * count)
    batches = [
        [
            (f"x{2 * j + offset}", f"x{2 * (2 * count - 1 - j) + offset}")
            for j in range(count)
        ]
        for offset in (0, 1)
    ]
    original = table.size()
    all_degrees = {}
    for chords in batches:
        table, vertices, cost, degrees = print_batch(table, vertices, chords)
        all_degrees.update(degrees)
        for (x, y), expected in all_degrees.items():
            (record,) = edges_between(table, vertices[x], vertices[y])
            assert record.degree() == expected
        used_loops = set()
        for batch in batches[: len(all_degrees) // count]:
            incidences = region_loops(table, vertices, batch)
            # Here each batch is a nested family, so its nonroot regions form
            # a path. Different batches use disjoint physical loop sets.
            loops = set().union(*incidences.values())
            assert len(loops) == count and not loops & used_loops
            used_loops.update(loops)
            sizes = sorted(sum(i in ids for ids in incidences.values()) for i in loops)
            assert sizes == [1] + [2] * (count - 1)
        print(f"{len(chords)} chords, cost {cost}, sphere size {table.size()}")
    print(
        f"{len(all_degrees)} records survive, {original} -> {table.size()} tetrahedra"
    )


if __name__ == "__main__":
    main()
