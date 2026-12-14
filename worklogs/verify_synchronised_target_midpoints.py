"""Recover a cross-bank matching from marked edges in a face-paired sphere."""

from argparse import ArgumentParser
from collections import defaultdict
from random import Random

import verify_shaved_epoch_disks as shaved
from verify_earlier_time_packet_pointers import product_cells, pull_boundary_vertex
from verify_mirrored_ear_unlink import q, true_edges
from verify_paired_packet_suffix_disks import construct
from verify_repeated_radial_splices import R, bisect_map
from verify_retiring_shaved_guard_sites import faces


def directions(edge):
    return [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]


def prepare(order):
    tri, roles, guards, history = construct(order)

    def one(key):
        return shaved.reset.one(roles, key)

    for j, record in enumerate(history):
        if j >= 2:
            spatial = [one('belt_' + q(root + d)) for root in record[:2] for d in (0, 2)]
            temporal = [one('H'), *[one(f'archived{i}') for i in range(j)]]
            region = product_cells(tri, spatial, temporal)
            tri = pull_boundary_vertex(tri, region, one('H'), roles)
        target = record[1]
        a, b = [one('belt_' + q(target + d)) for d in (0, 2)]
        seed_face, = faces(tri, (one('H'), a, b))
        old_edge = tri.edge(shaved.base_edge(seed_face, one('H')))
        assert old_edge.degree() <= 12
        for tet in tri.tetrahedra():
            tet.setDescription('')
        tri, images, mid = bisect_map(tri, old_edge)
        for key, values in roles.items():
            roles[key] = {images[v] for v in values}
        roles[f'targetMid{j}'] = {mid}
    return tri, roles, guards, history


def join_banks(banks):
    """Glue the complements of the closed stars of two untouched belt edges."""
    result = R.Triangulation3()
    boundaries = []
    copies = []
    for tri, roles, guards, history in banks:
        ends = [shaved.reset.one(roles, 'belt_' + g) for g in (guards[-1], guards[0])]
        seam, = true_edges(tri, *ends)
        angular = directions(seam)
        assert len(angular) == len(set(angular)) and set(ends).isdisjoint(angular)
        labels = {}
        for name in ['H', *[f'archived{i}' for i in range(len(history))], 't', 'k', 'u', 'v', 'm']:
            vertex, = roles[name].intersection(angular)
            labels[vertex] = name
        assert set(labels) == set(angular)
        labels.update(zip(ends, ('last', 'first')))
        removed = {em.simplex().index() for em in seam.embeddings()}
        assert len(removed) == seam.degree()
        kept = {i: result.newTetrahedron() for i in range(tri.size()) if i not in removed}
        boundary = {}
        for i, cell in kept.items():
            old = tri.tetrahedron(i)
            for side in range(4):
                mate = old.adjacentTetrahedron(side).index()
                if mate in removed:
                    names = tuple(None if h == side else labels[old.vertex(h).index()] for h in range(4))
                    face = frozenset(names) - {None}
                    assert len(face) == 3 and face not in boundary
                    boundary[face] = cell, side, names
                elif cell.adjacentTetrahedron(side) is None:
                    cell.join(side, kept[mate], old.adjacentGluing(side))
        assert len(boundary) == 2 * len(angular)
        boundaries.append(boundary)
        copies.append(kept)
    first, second = boundaries
    assert first.keys() == second.keys()
    for face, (cell, side, names) in first.items():
        mate, opposite, target = second[face]
        cell.join(side, mate, R.Perm4(*[opposite if h == side else target.index(v) for h, v in enumerate(names)]))
    assert result.isValid() and result.isClosed() and result.isOrientable()
    notes = []
    for (tri, roles, guards, history), kept in zip(banks, copies):
        images = defaultdict(set)
        for i, cell in kept.items():
            for k, v in enumerate(shaved.vertices(tri.tetrahedron(i), 3)):
                images[v].add(cell.vertex(k).index())
        assert len(images) == tri.countVertices() and all(len(vs) == 1 for vs in images.values())
        notes.append(({key: set.union(*(images[v] for v in vs)) for key, vs in roles.items()}, guards, history))
    return result, notes


def numerical_targets(tri, bank):
    roles, guards, history = bank
    def one(name):
        return shaved.reset.one(roles, name)

    axis, = true_edges(tri, one('u'), one('v'))
    angular = directions(axis)
    start = angular.index(one('belt_' + guards[0]))
    word = [q(i) for i in range(3 * len(guards) // 2)]
    for s, _, flank, printed in history:
        word.insert(word.index(flank) + (flank == q(s)), printed)
    walks = [[angular[(start + d*i) % len(angular)] for i in range(len(word))] for d in (1, -1)]
    rail, = (walk for walk in walks if all(v in roles[key] for v, key in zip(walk, word)))
    assert rail[-1] == one('belt_' + guards[-1])
    return [rail[word.index(q(3 * (2 + 4 * slot) + 1))] for slot in range(len(history))]


def check(orders, recognise=False):
    tri, banks = join_banks([prepare(order) for order in orders])
    p = len(orders[0])
    for j in range(1, p):
        n = banks[0][0]
        tm, tj = [shaved.reset.one(n, f'archived{i}') for i in (j-1, j)]
        edge, = true_edges(tri, tm, tj)
        ring = directions(edge)
        mids = [shaved.reset.one(roles, f'targetMid{j}') for roles, _, _ in banks]
        assert all(ring.count(v) == 1 for v in mids) and not true_edges(tri, *mids)
        before = R.Triangulation3(tri)
        assert tri.move02(edge, *[ring.index(v) for v in mids])
        for roles, _, _ in banks:
            shaved.reset.transport(before, tri, roles)
    # The material names locate three fixed classes of edges in each bank. Read
    # the labelled positions by traversing the graph of those classes alone.
    edges = {frozenset(shaved.vertices(e, 1)) for e in tri.edges()}
    adjacency = defaultdict(set)
    tips = [numerical_targets(tri, bank) for bank in banks]

    def add(a, b):
        assert a != b and frozenset((a, b)) in edges
        adjacency[a].add(b)
        adjacency[b].add(a)

    for j in range(1, p):
        mids = []
        for (roles, _, _), order, row in zip(banks, orders, tips):
            mid = shaved.reset.one(roles, f'targetMid{j}')
            tip = row[order[j]]
            w, = [w for w in roles[f'receipt{j}'] if frozenset((w, tip)) in edges]
            add(tip, w)
            add(w, mid)
            mids.append(mid)
        bridge, = true_edges(tri, *mids)
        assert bridge.degree() == 2
        add(*mids)
    decoded = set()
    for slot, start in enumerate(tips[0]):
        if start not in adjacency:
            continue
        prev, v = None, start
        for _ in range(5):
            other, = adjacency[v] - {prev}
            prev, v = v, other
        assert adjacency[v] == {prev}
        decoded.add((slot, tips[1].index(v)))
    assert decoded == set(zip(orders[0][1:], orders[1][1:]))
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    if recognise:
        reduced = R.Triangulation3(tri)
        reduced.simplify()
        assert reduced.isSphere()
    print(f'{p-1} disjoint five-edge paths recovered {sorted(decoded)} in {tri.size()} tetrahedra.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=4)
    parser.add_argument('--seeds', nargs=2, type=int, default=[3, 11])
    parser.add_argument('--recognise', action='store_true')
    opts = parser.parse_args()
    perms = []
    for seed in opts.seeds:
        order = list(range(opts.width))
        Random(seed).shuffle(order)
        perms.append(order)
    check(perms, opts.recognise)
