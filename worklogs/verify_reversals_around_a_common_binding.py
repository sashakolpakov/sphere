"""Physically cut and rejoin bipyramidal spheres and decode physical binding contacts."""

from collections import defaultdict
from itertools import pairwise, permutations

from regina import engine as R


def edges(circle):
    return [frozenset(e) for e in pairwise([*circle, circle[0]])]


def book(masks, s, orders=None):
    """Triangulate individual sectors after their selected 2-to-3 moves."""
    b = len(masks)
    rim = list(range(b, b + s))
    specs = [({i, (i + 1) % b}, rim, mask, (orders or {}).get(i))
             for i, mask in enumerate(masks)]
    return sew(specs, [0, 1, *rim[:2]])


def sew(specs, frame):
    tri = R.Triangulation3()
    pending = {}
    root = None
    for i, (axis, rim, mask, order) in enumerate(specs):
        s = len(rim)
        rim_edges = edges(rim)
        cells = {frozenset(axis | e) for e in rim_edges}
        remaining = list(rim)
        selected = [j for j in range(s) if mask & (1 << j)]
        order = selected if order is None else order
        assert sorted(order) == selected and len(order) <= s - 3
        for j in order:
            k = remaining.index(rim[j])
            previous = {rim[j], remaining[k - 1]}
            following = {rim[j], remaining[(k + 1) % len(remaining)]}
            cells.remove(frozenset(axis | previous))
            cells.remove(frozenset(axis | following))
            middle = axis | {rim[j]}
            chord = (previous | following) - {rim[j]}
            cells.update(frozenset((middle - {v}) | chord) for v in middle)
            remaining.remove(rim[j])
        for tet in sorted(tuple(sorted(t)) for t in cells):
            t = tri.newTetrahedron()
            if i == 0 and frozenset(tet) == frozenset(frame):
                root = t.index(), tuple(tet.index(v) for v in frame)
            for f in range(4):
                face = tet[:f] + tet[f + 1:]
                # Only the material page facets are common to different charts.
                rim_part = frozenset(face) & set(rim)
                key = (None if rim_part in rim_edges and len(rim_part) == 2 else i, face)
                if key in pending:
                    u, g, old = pending.pop(key)
                    t.join(f, u, R.Perm4(*(g if j == f else old.index(v)
                                          for j, v in enumerate(tet))))
                else:
                    pending[key] = t, f, tet
    assert root and not pending and tri.isValid() and tri.isClosed()
    return tri, root


def walk_cycle(graph, first, second):
    circle = [first, second]
    while True:
        onward = graph[circle[-1]] - {circle[-2]}
        assert len(onward) == 1
        v = onward.pop()
        if v == first:
            return circle
        assert v not in circle
        circle.append(v)


def read(tri, root):
    t = tri.tetrahedron(root[0])
    p, q, x, y = (t.vertex(v).index() for v in root[1])
    neighbours = defaultdict(set)
    for e in tri.edges():
        u, v = (e.vertex(i).index() for i in range(2))
        neighbours[u].add(v)
        neighbours[v].add(u)
    binding = neighbours[p] & neighbours[q]
    poles = set(neighbours) - binding
    axis = walk_cycle({v: neighbours[v] & poles for v in poles}, p, q)
    pairs = {}
    for e in tri.edges():
        pair = frozenset(e.vertex(i).index() for i in range(2))
        if pair <= poles:
            assert pair not in pairs
            pairs[pair] = e

    def sector_link(side):
        rim_sides = set()
        for emb in pairs[side].embeddings():
            cell = emb.simplex()
            rim_sides.add(frozenset(cell.vertex(i).index() for i in range(4)) - side)
        return rim_sides

    ring_graph = defaultdict(set)
    for side in sector_link(frozenset((p, q))):
        u, v = side
        ring_graph[u].add(v)
        ring_graph[v].add(u)
    rim = walk_cycle(ring_graph, x, y)
    assert set(rim) == binding
    masks = []
    for side in edges(axis):
        kept = set().union(*sector_link(side))
        masks.append(sum(1 << j for j, v in enumerate(rim) if v not in kept))
    return masks, axis, rim


def cap_record(tri, root, which):
    # Cross each interior triangle of the chosen sector and collect its
    # binding-only triangles; genuine page faces are its entire barrier.
    _, axis, rim = read(tri, root)
    side = edges(axis)[which]
    rim_edges = set(edges(rim))
    position = {v: j for j, v in enumerate(rim)}
    seed = next(t.index() for t in tri.tetrahedra()
                if side <= {t.vertex(v).index() for v in range(4)})
    seen, todo, caps = {seed}, [seed], set()
    while todo:
        t = tri.tetrahedron(todo.pop())
        row = tuple(t.vertex(i).index() for i in range(4))
        for f in range(4):
            face = set(row[:f] + row[f + 1:])
            if face <= position.keys():
                caps.add(tuple(sorted(position[v] for v in face)))
            elif (face & side) and frozenset(face - side) in rim_edges:
                continue
            n = t.adjacentTetrahedron(f).index()
            if n not in seen:
                todo.append(n)
                seen.add(n)
    return frozenset(caps)


def mutate(tri, root, first, last):
    """Unjoin both cones, swap their pole coordinates and glue every facet back."""
    _, axis, rim = read(tri, root)
    assert 1 <= first <= last < len(axis)
    poles = axis[first], axis[(last + 1) % len(axis)]
    mutate_charts(tri, root, poles, rim)


def mutate_charts(tri, root, poles, rim):
    rim_edges = set(edges(rim))
    banks = defaultdict(list)
    cuts = set()
    for t in tri.tetrahedra():
        row = tuple(t.vertex(v).index() for v in range(4))
        for f in range(4):
            face = set(row[:f] + row[f + 1:])
            for a in poles:
                side = frozenset(face - {a})
                if a in face and side in rim_edges:
                    banks[a, side].append((t.index(), f, row))
                    cuts.add((t.index(), f))
    assert len(cuts) == 4 * len(rim)
    outside = {root[0]}
    todo = list(outside)
    while todo:
        i = todo.pop()
        t = tri.tetrahedron(i)
        for f in range(4):
            j = t.adjacentTetrahedron(f).index()
            if (i, f) not in cuts and j not in outside:
                outside.add(j)
                todo.append(j)
    for key, pair in banks.items():
        pair.sort(key=lambda chart: chart[0] in outside)
        assert len(pair) == 2 and pair[0][0] not in outside and pair[1][0] in outside
        i, f, _ = pair[0]
        tri.tetrahedron(i).unjoin(f)
    for a, b in (poles, poles[::-1]):
        for e in rim_edges:
            i, f, row = banks[a, e][0]
            j, g, col = banks[b, e][1]
            perm = R.Perm4(*(g if v == f else col.index(b if row[v] == a else row[v])
                             for v in range(4)))
            tri.tetrahedron(i).join(f, tri.tetrahedron(j), perm)
    assert tri.isValid() and tri.isClosed() and tri.isConnected() and tri.isOrientable()


def random_root(tri, root):
    iso = tri.randomiseLabelling(False)
    frame = iso.facetPerm(root[0])
    return iso.simpImage(root[0]), tuple(frame[v] for v in root[1])


def read_dissected(tri, root):
    t = tri.tetrahedron(root[0])
    p, q, x, y = (t.vertex(v).index() for v in root[1])
    neighbours, physical = defaultdict(set), defaultdict(list)
    for e in tri.edges():
        u, v = (e.vertex(i).index() for i in range(2))
        neighbours[u].add(v)
        neighbours[v].add(u)
        physical[frozenset((u, v))].append(e)
    rim = neighbours[p] & neighbours[q]

    def ring(e):
        graph = defaultdict(set)
        for emb in e.embeddings():
            cell = emb.simplex()
            u, v = [cell.vertex(i).index() for i in range(4) if cell.vertex(i).index() in rim]
            graph[u].add(v)
            graph[v].add(u)
        return graph

    global_ring = walk_cycle(ring(physical[frozenset((p, q))][0]), x, y)
    rank = {v: i for i, v in enumerate(global_ring)}
    a, = neighbours[q] - rim - {p}
    other, = neighbours[p] - rim - {q}
    b, = neighbours[other] - rim - {p}
    result = {}
    for first in neighbours[a] - rim - {q}:
        for entry in physical[frozenset((a, first))]:
            binding = sorted(ring(entry), key=rank.get)
            axis = [a, first]
            masks = [0]
            while axis[-1] != b:
                node, = neighbours[axis[-1]] - rim - {axis[-2]}
                e, = physical[frozenset((axis[-1], node))]
                kept = set(ring(e))
                masks.append(sum(1 << i for i, v in enumerate(binding) if v not in kept))
                axis.append(node)
            key = tuple(rank[v] for v in binding)
            assert key not in result
            result[key] = (masks, axis, binding)
    return result


def check_dissected():
    s = 12
    rim = list(range(5, 5 + s))
    specs = [({i, (i + 1) % 5}, rim, 0, None) for i in (0, 1, 3, 4)]
    records = {(0, 1, 2, 3, 4): [0, 4, 9], (4, 5, 6, 7, 8, 9): [0, 34, 11],
               (0, 9, 10, 11): [0], (0, 4, 9): [0]}
    fresh = 5 + s
    for region, word in records.items():
        chain = [2, *range(fresh, fresh + len(word) - 1), 3]
        fresh += len(word) - 1
        for axis, mask in zip(pairwise(chain), word, strict=True):
            specs.append((set(axis), [rim[j] for j in region], mask, None))
    tri, root = sew(specs, [0, 1, *rim[:2]])
    root = random_root(tri, root)
    assert tri.isSphere() and tri.size() == 96
    for region in list(records)[:2]:
        observed = read_dissected(tri, root)
        assert {f: item[0] for f, item in observed.items()} == records
        word, axis, local_rim = observed[region]
        mutate_charts(tri, root, (axis[1], axis[-1]), local_rim)
        records[region] = [word[0], *reversed(word[1:])]
    root = random_root(tri, root)
    assert {f: item[0] for f, item in read_dissected(tri, root).items()} == records
    assert tri.isSphere()
    print("Four simultaneous restricted bindings, including parallel pole edges, "
          "decoded after independent mutations in a 96-tetrahedron sphere.")


def check():
    width = 7
    letters = [1, 2, 5, 11, 20]
    original, flag = book([0, *letters], width)
    seen = set()
    signatures = set()
    for sequence in permutations(letters):
        tri = R.Triangulation3(original)
        root = random_root(tri, flag)
        rows = [0, *letters]
        for i, desired in enumerate(sequence, 1):
            j = rows.index(desired)
            if j != i:
                mutate(tri, root, i, j)
                rows[i:j + 1] = reversed(rows[i:j + 1])
                assert read(tri, root)[0] == rows
        root = random_root(tri, root)
        decoded = read(tri, root)[0]
        assert decoded == [0, *sequence]
        assert tri.size() == 6 * width + sum(a.bit_count() for a in letters)
        if not seen:
            assert tri.isSphere()
        seen.add(tuple(decoded))
        signatures.add(tri.isoSig())
    assert len(seen) == 120 and len(signatures) == 60
    print(f"{len(seen)} rooted orders, {len(signatures)} sphere isomorphism signatures, "
          f"{tri.size()} tetrahedra throughout.")
    masks = [0, 273, 13, 1025, 13, 300, 273, 1152]
    tri, flag = book(masks, 12)
    root = random_root(tri, flag)
    for i, j in [(2, 6), (4, 7), (1, 4), (5, 7), (1, 7)]:
        mutate(tri, root, i, j)
        masks[i:j + 1] = reversed(masks[i:j + 1])
    assert read(tri, random_root(tri, root))[0] == masks and tri.isSphere()
    print(f"Repeated contact sets at twelve binding edges survived five overlapping "
          f"mutations on {tri.size()} tetrahedra.")

    records = set()
    for order in permutations(range(1, 5)):
        masks = [0, 30, 0, 0, 0, 0]
        tri, root = book(masks, 8, {1: order})
        record = cap_record(tri, root, 1)
        mutate(tri, root, 1, 4)
        root = random_root(tri, root)
        assert cap_record(tri, root, 4) == record
        assert tri.size() == 52 and tri.isValid()
        records.add(record)
    assert len(records) == 14
    print("All 14 hexagon triangulations recovered after moving one four-tip run.")


if __name__ == "__main__":
    check()
    check_dissected()
