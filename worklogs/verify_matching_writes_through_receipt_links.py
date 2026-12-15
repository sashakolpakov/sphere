"""Write a matching through paths in physical vertex links and read it on an old bank."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from random import Random

# The occurrence-split module selects the Regina 7 Python engine if needed.
from verify_interleaved_two_hub_reset import ring
from verify_nested_pair_register_reset import (
    attach,
    ed,
    faces,
    getface,
    hub_at,
    mate,
    point,
    split,
    transfer,
)
from verify_single_cone_slit import insert_cone


def slot_faces(tri, port, hub):
    cell, k, z = port
    result = []
    for index, opposite, (a, b, u) in faces(tri, ed(tri, cell, k, z), point(tri, *hub)):
        if point(tri, index, a) != point(tri, cell, k):
            a, b = b, a
        result.append((index, opposite, (a, b, u)))
    return result


def slit_two(tri, first, second):
    """Slit two parallel radial triangles specified by their individual flags."""
    banks = [face_banks(tri, flag) for flag in (first, second)]
    for group in banks:
        (cell, facet), _ = group[0]
        tri.tetrahedron(cell).unjoin(facet)
    sectors = sorted({point(tri, cell, order[2])
                      for group in banks for (cell, _), order in group})
    assert len(sectors) == 2
    caps = {}
    for i, group in enumerate(banks):
        for (cell, facet), order in group:
            shore = sectors.index(point(tri, cell, order[2]))
            cap = tri.size()
            tri.newTetrahedron()
            caps[i, shore] = cap
            attach(tri, (cap, 3), (cell, facet), order)
    for i in range(2):
        attach(tri, (caps[i, 0], 2), (caps[i, 1], 2), range(4))
    for shore in range(2):
        for facet in (0, 1):
            attach(tri, (caps[0, shore], facet), (caps[1, shore], facet), range(4))
    return (caps[0, 0], 3), [(caps[0, shore], 2) for shore in range(2)]


def face_banks(tri, flag):
    cell, facet, corners = flag
    order = (*corners, facet)
    perm = tri.tetrahedron(cell).adjacentGluing(facet)
    return [((cell, facet), order),
            (mate(tri, (cell, facet)), tuple(perm[j] for j in order))]


def transfer_flags(tri, first, second):
    groups = [face_banks(tri, flag) for flag in (first, second)]
    for group in groups:
        (cell, facet), _ = group[0]
        tri.tetrahedron(cell).unjoin(facet)
    for group in groups:
        group.sort(key=lambda data: ed(tri, data[0][0], *data[1][:2]).index())
    for (left, a), (right, b) in zip(*groups, strict=True):
        assert ed(tri, left[0], *a[:2]) == ed(tri, right[0], *b[:2])
        by_corner = dict(zip(a, b, strict=True))
        attach(tri, left, right, [by_corner[i] for i in range(4)])


def link_edges(tri, hub):
    center = tri.vertex(point(tri, *hub))
    link, inclusion = center.buildLink(), center.buildLinkInclusion()
    table = {}
    for edge in link.edges():
        emb = edge.embedding(0)
        triangle = emb.simplex().index()
        cell = inclusion.simpImage(triangle)
        perm = inclusion.facetPerm(triangle)
        facet, u = perm[emb.edge()], perm[3]
        tips = {ed(tri, cell, u, i).index(): i for i in range(4) if i not in (facet, u)}
        if len(tips) == 2:
            key = tri.tetrahedron(cell).triangle(facet).index()
            table[key] = cell, facet, u, tips
    return table


def split_lookup(tri, hub, source, destination, permitted):
    """Give a new centre true faces at both slots, retaining the path on both shores."""
    start, stop = [ed(tri, cell, k, u).index()
                   for cell, _, (k, _, u) in (source, destination)]
    z, target_z = [ed(tri, cell, k, u).index()
                   for cell, _, (_, k, u) in (source, destination)]
    assert z == target_z
    if start == stop:
        receipt, sectors = slit_two(tri, source, destination)
        return receipt, sectors, 0

    table = link_edges(tri, hub)
    graph = defaultdict(list)
    allowed = {point(tri, *ref) for ref in permitted}
    for key, (cell, _, _, tips) in table.items():
        x, y = tips
        if z not in tips and all(point(tri, cell, j) in allowed for j in tips.values()):
            graph[x].append((y, key))
            graph[y].append((x, key))
    previous = {start: None}
    queue = deque([start])
    while queue and stop not in previous:
        v = queue.popleft()
        for w, key in graph[v]:
            if w not in previous:
                previous[w] = v, key
                queue.append(w)
    assert stop in previous, "disconnected receipt directions"
    path = []
    v = stop
    while v != start:
        w, key = previous[v]
        path.append((w, v, key))
        v = w
    path.reverse()

    first_face, last_face = [tri.tetrahedron(i).triangle(f).index()
                             for i, f, _ in (source, destination)]
    polygon, flags = [], []
    for a, b, key in [(z, start, first_face), *path, (stop, z, last_face)]:
        cell, facet, u, tips = table[key]
        polygon.append((-1, a, b))
        flags.append((cell, facet, (u, tips[a], tips[b])))
    n = tri.size()
    receipt = insert_cone(tri, polygon, flags)
    return receipt, [(n, 1), (n + 1, 1)], len(path)


def print_edge(tri, hot, first, second):
    cell, facet, (k, _, u) = hot
    axis = ed(tri, cell, k, u)
    expected = {point(tri, *r) for r in (first, second)}
    assert {point(tri, cell, facet), point(tri, *mate(tri, (cell, facet)))} == expected
    tips = []
    for index, opposite in ((cell, facet), mate(tri, (cell, facet))):
        tet = tri.tetrahedron(index)
        ends = {point(tri, cell, k), point(tri, cell, u)}
        corner, = (i for i in range(4) if i != opposite and point(tri, index, i) not in ends)
        tips.append(tet.triangle(corner).index())
    positions = {emb.simplex().triangle(emb.vertices()[3]).index(): i
                 for i, emb in enumerate(axis.embeddings())}
    n = tri.size()
    assert tri.zeroTwoMove(axis, *[positions[key] for key in tips])
    a, b = (i for i in range(4) if point(tri, n, i) in expected)
    return n, a, b


def write(tri, ports, active, public_b, i, a, b, old_receipts):
    left, guard, p, right = (ports[role, i] for role in "lgpr")
    one, two = ports["B", a], ports["B", b]
    permitted = [(p[0], p[1]), *old_receipts]
    first, branches, first_length = split_lookup(
        tri, active, getface(tri, p, active), getface(tri, one, active), permitted
    )
    at_left, at_right = [hub_at(tri, port, branches) for port in (left, right)]
    assert point(tri, *at_left) != point(tri, *at_right)
    new, sectors, _ = split(tri, [left, right], public_b)
    private = hub_at(tri, p, sectors)
    public_b, = (x for x in sectors if point(tri, *x) != point(tri, *private))
    transfer(tri, left, new, at_left)
    transfer(tri, right, new, at_right)

    second, branches, second_length = split_lookup(
        tri, new, slot_faces(tri, p, new)[0], getface(tri, two, new), [*permitted, first]
    )
    at_guard = hub_at(tri, guard, branches)
    away, = (x for x in branches if point(tri, *x) != point(tri, *at_guard))
    tips = {point(tri, *r) for r in (first, second)}
    hot, = (flag for flag in slot_faces(tri, p, away)
            if {point(tri, *flag[:2]), point(tri, *mate(tri, flag[:2]))} == tips)
    printed = print_edge(tri, hot, first, second)
    working, _, cells = split(tri, [p, guard], private)
    transfer_flags(tri, (cells[1, 0], 2, (0, 1, 3)), getface(tri, guard, at_guard))
    transfer_flags(tri, (cells[0, 0], 2, (0, 1, 3)), hot)
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    return working, public_b, (first, second, printed, a, b), (first_length, second_length)


def check_readout(tri, ports, count, records):
    # The marked original cells have local roles K,z,U,b = 0,1,2,3.
    # Their opposite-edge incidences make the path, including the two end slots.
    slots = [ed(tri, *ports["B", i]).index() for i in range(count)]
    assert len(set(slots)) == count
    connectors = []
    for j in range(count - 1):
        left = ports["B", j][0] + 1
        connectors.append(ed(tri, left, 2, 3).index())
        assert connectors[-1] == ed(tri, left + 1, 2, 3).index()
        assert slots[j] == ed(tri, left, 0, 1).index()
        assert slots[j + 1] == ed(tri, left + 1, 0, 1).index()
    assert len(set(connectors)) == count - 1
    seen = set()
    for r, s, edge, a, b in records:
        assert getface(tri, ports["B", a], r) and getface(tri, ports["B", b], s)
        assert {point(tri, *r), point(tri, *s)} == {point(tri, edge[0], i) for i in edge[1:]}
        seen.update((point(tri, *r), point(tri, *s)))
    assert len(seen) == 2 * len(records)


def replay(pairs):
    n = len(pairs)
    names = [(role, i) for i in range(n) for role in "lgphr"]
    names.extend(("B", i) for i in range(2*n))
    ports = {name: (2*i + 1, 0, 1) for i, name in enumerate(names)}
    tri = ring(len(names))
    active, public_b = (0, 2), (0, 3)
    records, receipts, lengths = [], [], []
    for j, (a, b) in enumerate(pairs):
        active, public_b, record, length = write(tri, ports, active, public_b, j, a, b, receipts)
        receipts.extend(record[:2])
        records.append(record)
        lengths.append(length)
        check_readout(tri, ports, 2*n, records)
    assert tri.isSphere()
    assert tri.size() == 32*n + 2*sum(x+y for x, y in lengths)
    return tri.size(), lengths


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=int, default=4)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    if args.pairs < 1:
        parser.error("a positive pair count is required")
    sequence = list(range(2*args.pairs))
    if args.seed is None:
        jobs = list(zip(sequence[:args.pairs], sequence[args.pairs:], strict=True))
    else:
        Random(args.seed).shuffle(sequence)
        jobs = list(zip(sequence[::2], sequence[1::2], strict=True))
    size, lengths = replay(jobs)
    print(f"{jobs} gave {size} tetrahedra, lookup path lengths {lengths}")
