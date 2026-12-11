"""Native replay of indexed reads and two multiset closures in a triangular book."""

from measure_multipole_permutation_slits import Complex
from measure_time_ordered_directory import pillow
from verify_epoch_receipt_promotions import edge_ref, native_star, pages, physical_root


def source_book(size):
    table = Complex.__new__(Complex)
    table.sites = size
    a, b, c = range(size, size + 3)
    table.V = -1  # No reserved index pole; the physical AB link carries the index.
    table.cells = [(a, b, c, site) for site in range(size) for _ in range(2)]
    table.mates = [[None] * 4 for _ in table.cells]
    for site in range(size):
        for face in range(3):
            table.attach((2 * site, face), (2 * site + 1, face))
        table.attach((2 * site + 1, 3), (2 * ((site + 1) % size), 3))
    table.cached = None
    table.moves = []
    table.next_vertex = size + 3
    table.source_sets = {}
    assert table.regina().isSphere()
    return table, (a, b, c)


def link_pages(table, axis):
    """Read the physical page occurrences around an edge in cyclic order."""
    tet, a, b = axis
    x, y = [j for j in range(4) if j not in (a, b)]
    state = first = (tet, a, b, x, y)
    result = []
    while True:
        tet, a, b, x, y = state
        vertices = table.cells[tet]
        result.append((vertices[x], (tet, y)))
        other, opposite = table.mates[tet][x]
        adjacent = table.cells[other]
        state = (other, adjacent.index(vertices[a]), adjacent.index(vertices[b]),
                 adjacent.index(vertices[y]), opposite)
        if state == first:
            return result


def cyclic_index(table, axis, count):
    sources = [name for name, _ in link_pages(table, axis) if name < count]
    assert len(sources) == count and set(sources) == set(range(count))
    start = sources.index(0)
    sources = sources[start:] + sources[:start]
    return min(tuple(sources), (sources[0], *reversed(sources[1:])))


def run(size, batches, close):
    table, (a, b, c) = source_book(size)
    live = edge_ref(table, 0, (a, b))
    ac = edge_ref(table, 0, (a, c))
    bc = edge_ref(table, 0, (b, c))
    original = set(range(size))
    initial_index = cyclic_index(table, live, size)
    records = []
    for batch_no, requests in enumerate(batches):
        outputs = []
        for source in requests:
            face = pages(table, live)[source]
            site_edge = edge_ref(table, face[0], (a, source))
            tree = [(physical_root(table, live), physical_root(table, site_edge), face)]
            receipt = native_star(table, a, tree)
            ring = link_pages(table, live)
            pos = next(i for i, (v, _) in enumerate(ring) if v == receipt)
            assert ring[(pos - 1) % len(ring)][0] == ring[(pos + 1) % len(ring)][0] == source
            end = (pos + 2) % len(ring)
            while ring[end][0] != c:
                assert ring[end][0] not in original
                end = (end + 1) % len(ring)
            new = pillow(table, live, ring[pos][1], ring[end][1], native=True)
            daughters = [edge_ref(table, i, (a, b)) for i in (new, new + 1)]
            survivors = [edge for edge in daughters if original <= pages(table, edge).keys()]
            assert len(survivors) == 1
            live = survivors[0]
            assert cyclic_index(table, live, size) == initial_index
            assert receipt in pages(table, bc)
            if not close or batch_no == 0:
                assert receipt in pages(table, ac)
            outputs.append((source, receipt))
        if close:
            pole = a if batch_no == 0 else b
            tree = table.star(pole, c, [receipt for _, receipt in outputs])
            gate = native_star(table, pole, tree)
            records.append((gate, outputs))
            assert cyclic_index(table, live, size) == initial_index
    receipt_names = {receipt for _, outputs in records for _, receipt in outputs}
    for gate, outputs in records:
        adjacent = {v for cell in table.cells if gate in cell for v in cell}
        assert adjacent & receipt_names == {receipt for _, receipt in outputs}
        for source, receipt in outputs:
            adjacent = {v for cell in table.cells if receipt in cell for v in cell}
            assert adjacent & original == {source}
    total_reads = sum(map(len, batches))
    assert len(table.cells) == 2 * size + (6 if close else 4) * total_reads
    return len(table.cells)


if __name__ == "__main__":
    fixtures = [
        (7, [[2, 4, 0], [6, 1, 3, 5]]),
        (11, [[0, 10, 5], [4, 6, 1, 3, 7, 2, 8, 9]]),
        (5, [[1, 1, 2], [1, 2, 1, 4, 0, 2, 3, 3]]),
    ]
    for size, batches in fixtures:
        print(size, run(size, batches, close=False), run(size, batches, close=True))
