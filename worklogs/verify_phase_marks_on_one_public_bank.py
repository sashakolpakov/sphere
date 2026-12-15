"""Recover an ordered word after marking successive letter classes on one public bank."""

from argparse import ArgumentParser
from collections import deque

from verify_matching_writes_through_receipt_links import link_edges, slot_faces, split_lookup
from verify_nested_pair_register_reset import ed, faces, getface, hub_at, point, split, transfer
from verify_pillow_slit_words import pillow
from verify_words_on_reusable_target_edges import connecting_edges, prepare, read_sources


def lune(tri, axis, first_face, second_face):
    positions = {emb.simplex().triangle(emb.vertices()[3]).index(): i
                 for i, emb in enumerate(axis.embeddings())}
    assert tri.zeroTwoMove(axis, positions[first_face], positions[second_face])


def slot_flag(tri, edge, public):
    emb = edge.embedding(0)
    cell = emb.simplex().index()
    k, z = emb.vertices()[0], emb.vertices()[1]
    if point(tri, cell, k) != point(tri, *public):
        k, z = z, k
    return cell, k, z


def stamp_path(tri, z, slot, stamps):
    """Directed shortest path at z, in strictly increasing stamp order."""
    root, = connecting_edges(tri, z, stamps[-1])
    start = ed(tri, *slot).index()
    ranks = {point(tri, *p): j for j, p in enumerate(stamps)}
    graph = {}
    for face, (cell, _, _, tips) in link_edges(tri, z).items():
        x, y = tips
        rx, ry = (ranks.get(point(tri, cell, i), -1) for i in tips.values())
        if (rx < 0 and x != start) or (ry < 0 and y != start) or rx == ry:
            continue
        if rx > ry:
            x, y = y, x
        graph.setdefault(x, []).append((y, face))

    pending = deque([start])
    parent = {start: None}
    while pending and root.index() not in parent:
        x = pending.popleft()
        for y, face in graph.get(x, []):
            if y not in parent:
                parent[y] = x, face
                pending.append(y)

    path = []
    tip = root.index()
    assert tip in parent
    while tip != start:
        x, face = parent[tip]
        path.append((x, face, tip))
        tip = x
    return list(reversed(path))


def direct_targets(tri, public, z, active, source):
    """Return all letter-edge mouths one link step from this source."""
    cell, _, (c, _, u) = source
    source_ray = ed(tri, cell, c, u).index()
    public_vertex = point(tri, *public)
    accessible = set()
    for cell, _, _, tips in link_edges(tri, active).values():
        if source_ray in tips:
            accessible.update(axis for axis, corner in tips.items()
                              if point(tri, cell, corner) == public_vertex)
    result = []
    for edge in connecting_edges(tri, public, z):
        slot = slot_flag(tri, edge, public)
        for flag in slot_faces(tri, slot, active):
            cell, _, (a, _, u) = flag
            if ed(tri, cell, a, u).index() in accessible:
                result.append((slot, flag))
    assert result
    return result


def build(word):
    assert word and min(word) >= 0
    tri, ports, sources, public, active, passive = prepare(len(word), 1)
    z = 0, 1
    stamps, receipts, costs = [], [], []
    for symbol in range(1 + max(word)):
        if stamps:
            old_root, = connecting_edges(tri, z, stamps[-1])
            cell, face, _ = faces(tri, old_root, point(tri, *public))[0]
        else:
            cell, face, _ = getface(tri, ports["letter", 0], active)
        stamps.append((pillow(tri, cell, face), face))
        for i, letter in enumerate(word):
            if letter != symbol:
                continue
            source = getface(tri, ports["source", i], active)
            candidates = direct_targets(tri, public, z, active, source)
            slot, flag = min(candidates, key=lambda opt: len(stamp_path(tri, z, opt[0], stamps)))
            w, shores, length = split_lookup(tri, active, source, flag, [public, sources[i]])
            assert length == 1
            left, right = ports["left", i], ports["right", i]
            first, second = (hub_at(tri, p, shores) for p in (left, right))
            assert point(tri, *first) != point(tri, *second)
            active, daughters, _ = split(tri, [left, right], passive)
            passive = ports["letter", 0][0], 3
            assert point(tri, *passive) in {point(tri, *p) for p in daughters}
            transfer(tri, left, active, first)
            transfer(tri, right, active, second)

            cost = 0
            path = stamp_path(tri, z, slot, stamps)
            while len(path) > 1:
                _, earlier_face, intermediate = path[-2]
                _, root_face, _ = path[-1]
                lune(tri, tri.edge(intermediate), earlier_face, root_face)
                new_path = stamp_path(tri, z, slot, stamps)
                assert len(new_path) < len(path)
                path = new_path
                cost += 1
            cell, face, _ = getface(tri, slot, w)
            lune(tri, ed(tri, *slot), path[0][1], tri.tetrahedron(cell).triangle(face).index())
            costs.append(cost)
            receipts.append((i, symbol, w))

            read_sources(tri, ports, sources)
            for j, old_symbol, receipt in receipts:
                assert connecting_edges(tri, sources[j], receipt)
                assert connecting_edges(tri, receipt, stamps[old_symbol])
            assert all(connecting_edges(tri, v, w) for v, w in zip(stamps, stamps[1:]))
    assert tri.isSphere()
    assert tri.size() == 24*len(word) + 2 + 2*len(stamps) + 2*sum(costs)
    return tri.size(), costs


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("word", nargs="*", type=int, default=[0, 2, 1, 0, 3, 2, 1, 0, 3, 2])
    args = parser.parse_args()
    if not args.word or min(args.word) < 0:
        parser.error("specify a nonempty word of nonnegative integers")
    size, costs = build(args.word)
    print(f"Recovered {args.word} with {size} tetrahedra and {sum(costs)} stamp-path steps")
