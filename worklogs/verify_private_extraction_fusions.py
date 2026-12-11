"""Replay private-sector extraction and compare two differently indexed assignments."""

from verify_interleaved_two_hub_reset import ed, faces, occurrence_split, point
from verify_four_face_tree_restoration import cut_cycle
from verify_epoch_receipt_promotions import native_star
from verify_material_chord_reset import named_edges
from verify_private_pages_for_indexed_source_peels import source_book


def extract(count, batches, decorated=()):
    source, (first, _, helper) = source_book(count + 1)
    markers = []
    for site in decorated:
        # Add an interior marker beside ACx. Both guard half-faces and ABx persist.
        old_size = len(source.cells)
        marker = native_star(source, first, source.star(first, helper, [site]))
        markers.append((old_size, source.cells[old_size].index(marker)))
    initial_size = len(source.cells)
    table = source.regina()
    a, b = (0, 0), (0, 1)
    sites = [(2 * i, 3) for i in range(count + 1)]
    gates = []
    seen = set()
    for batch in batches:
        assert batch and not seen.intersection(batch)
        axis, = named_edges(table, a, b)
        sentinel = gates[-1] if gates else sites[0]
        frames = []
        for ref in [sentinel, *(sites[i] for i in batch)]:
            tet, missing, corners = faces(table, axis, point(table, *ref))[0]
            end_a = next(v for v in corners if point(table, tet, v) == point(table, *a))
            end_b = next(v for v in corners if point(table, tet, v) == point(table, *b))
            frames.append((tet, missing, (end_b, corners[2], end_a)))
        gates.append(occurrence_split(table, [], a, face_frames=frames))
        for i in batch:
            banks = [(2 * i, 3), (2 * i + 1, 3)]
            assert len({ed(table, tet, 0, 1).index() for tet, _ in banks}) == 2
            assert len({ed(table, tet, 0, 2).index() for tet, _ in banks}) == 1
            assert len({ed(table, tet, 1, 2).index() for tet, _ in banks}) == 1
            cut_cycle(table, (2 * i, 2), banks)
            bridge = ed(table, table.size() - 1, 0, 1)
            assert bridge.degree() == 2 and table.has20(bridge)
            assert table.move20(bridge)
        seen.update(batch)
        axis, = named_edges(table, a, b)
        unused = set(range(count + 1)) - seen
        assert all(faces(table, axis, point(table, *sites[i])) for i in unused)
        assert len({point(table, 2 * i, 2) for i in unused}) == 1
        assert len({point(table, 2 * i, 2) for i in range(count + 1)}) == len(seen) + 1
        assert table.size() == initial_size + 2 * (len(seen) + len(gates))
        assert table.isSphere()
    for j, gate in enumerate(gates):
        assert {i for i in range(1, count + 1) if named_edges(table, sites[i], gate)} == set(batches[j])
        assert bool(named_edges(table, sites[0], gate)) == (j == 0)
        for k in range(j):
            assert bool(named_edges(table, gates[k], gate)) == (k + 1 == j)
    roles = {point(table, *ref): role for ref, role in [(a, "A"), (b, "B"), (sites[0], "sentinel")]}
    roles.update({point(table, *ref): "site" for ref in sites[1:]})
    roles.update({point(table, *ref): ("gate", i) for i, ref in enumerate(gates)})
    roles.update({point(table, *ref): "marker" for ref in markers})
    return table, roles


def same_marked_table(first, second):
    source, source_roles = first
    target, target_roles = second
    if source.isoSig() != target.isoSig():
        return False

    def respects_roles(mapping):
        for vertex in source.vertices():
            occurrence = vertex.front()
            tet = occurrence.simplex().index()
            corner = occurrence.vertex()
            image = point(target, mapping.simpImage(tet), mapping.facetPerm(tet)[corner])
            if source_roles.get(vertex.index()) != target_roles.get(image):
                return False
        return True

    return source.findAllIsomorphisms(target, respects_roles)


if __name__ == "__main__":
    first = extract(9, [[1, 4, 7], [2, 5], [3, 6, 8, 9]])
    second = extract(9, [[2, 4, 5], [1, 9], [3, 6, 7, 8]])
    assert same_marked_table(first, second)
    print("isomorphic marked outputs,", first[0].size(), "tetrahedra")
    markers = [0, 1, 2, 3]
    first = extract(6, [[1, 4], [2, 5], [3, 6]], markers)
    second = extract(6, [[2, 6], [3, 4], [1, 5]], markers)
    assert same_marked_table(first, second)
    print("isomorphic decorated group outputs,", first[0].size(), "tetrahedra")
