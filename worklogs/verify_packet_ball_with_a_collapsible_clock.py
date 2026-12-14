"""Check the two collapses and the ordered packet receipts in the punctured belt."""

from argparse import ArgumentParser
from random import Random

import verify_shaved_epoch_disks as shaved
from verify_earlier_time_packet_pointers import product_cells, pull_boundary_vertex
from verify_mirrored_ear_unlink import q, true_edges
from verify_paired_packet_suffix_disks import construct, recone_suffix
from verify_repeated_radial_splices import bisect_map
from verify_retiring_shaved_guard_sites import faces


def check(width, seed):
    if width < 2:
        raise ValueError('Use at least two packets.')
    order = list(range(width))
    Random(seed).shuffle(order)
    tri, roles, guards, records = construct(order)

    def one(tag):
        return shaved.reset.one(roles, tag)

    def belt(i):
        return one('belt_' + q(i))

    for j, rec in enumerate(records):
        tri = recone_suffix(tri, roles, rec, j, width)
        if j >= 2:
            path = [belt(z + k) for z in rec[:2] for k in (0, 2)]
            times = [one('H'), *[one(f'archived{i}') for i in range(j)]]
            tri = pull_boundary_vertex(tri, product_cells(tri, path, times), one('H'), roles)

    def red_vertices():
        return {one('belt_' + g) for g in guards} | {one(f'suffix{j}') for j in range(width)}

    def blue_notch(edge, tag):
        nonlocal tri, roles
        ring = [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]
        assert red_vertices().isdisjoint(ring)
        tri, images, mid = bisect_map(tri, edge)
        roles = {name: {images[v] for v in vs} for name, vs in roles.items()}
        roles[tag] = {mid}
        return len(ring)

    for j, rec in enumerate(records):
        for side, start in enumerate(rec[:2]):
            face, = faces(tri, (one('H'), belt(start), belt(start + 2)))
            edge = tri.edge(shaved.base_edge(face, one('H')))
            assert blue_notch(edge, f'notch{start}') == 4 + side + (j > 0)
    shaved.check_receipts(tri, roles, len(guards) // 2, records)
    gap, = true_edges(tri, one('belt_' + guards[-1]), one('belt_' + guards[0]))
    assert blue_notch(gap, 'gap') == width + 6
    red = red_vertices()
    clock = {one('H'), one('t'), *[one(f'archived{j}') for j in range(width)]}
    clock_cells = shaved.cell_sets(tri, clock)
    triangles = (width - 1) * (width - 2) // 2
    assert [len(s) for s in clock_cells] == [width + 2, width + 1 + triangles, triangles, 0]
    shaved.collapses(tri, clock_cells, [])
    red_cells = shaved.cell_sets(tri, red)
    assert not red_cells[3] and len(red_cells[2]) == 3 * width
    shaved.collapses(tri, red_cells, [])

    axis, = true_edges(tri, one('u'), one('v'))
    actual = [em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
    assert actual.count(one('gap')) == 1
    actual.remove(one('gap'))
    tags = [q(i) for i in range(3 * len(guards) // 2)]
    for source, _, flank, printed in records:
        tags.insert(tags.index(flank) + (flank == q(source)), printed)
    start, direction = next((s, d) for s in range(len(actual)) for d in (1, -1)
                            if all(actual[(s + d * i) % len(actual)] in roles[tag]
                                   for i, tag in enumerate(tags)))
    assert len(tags) == len(actual)
    stamps = {one(f'archived{j}') for j in range(width)} | roles['t']
    for j, rec in enumerate(records):
        tips = {actual[(start + direction * tags.index(q(root + 1))) % len(actual)] for root in rec[:2]}
        for w in roles[f'receipt{j}']:
            assert {t for t in stamps if true_edges(tri, t, w)} == roles[f'archived{j}']
            assert sum(bool(true_edges(tri, w, tip)) for tip in tips) == 1
        assert all(sum(bool(true_edges(tri, w, tip)) for w in roles[f'receipt{j}']) == 1 for tip in tips)
    for j, rec in enumerate(records[2:], 2):
        ends = [belt(rec[0]), belt(rec[1] + 2)]
        keys = {frozenset((g, one('H'), one(f'archived{i}'), one(f'archived{i + 1}')))
                for g in ends for i in range(j - 1)}
        cells = {tet.index() for tet in tri.tetrahedra() if frozenset(shaved.vertices(tet, 3)) in keys}
        assert len(cells) == len(keys)
        tri = pull_boundary_vertex(tri, cells, ends[0], roles)
    red = red_vertices()
    reduced = shaved.cell_sets(tri, red)
    for j, rec in enumerate(records[2:], 2):
        edge, = true_edges(tri, belt(rec[0]), belt(rec[1] + 2))
        rim = [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]
        assert len(rim) == j + 1 and set(rim) == {one('H'), *[one(f'archived{i}') for i in range(j)]}
        reduced[1].remove(edge.index())
    shaved.collapses(tri, reduced, [])
    clock = {one('H'), one('t'), *[one(f'archived{j}') for j in range(width)]}
    assert [len(s) for s in shaved.cell_sets(tri, clock)] == [width + 2, 2 * width - 1, 0, 0]
    print(f'Order {order}. Red belt and clock both collapse to points in the ball. '
          f'The {triangles} clock triangles can be exchanged for {width - 2} bare red edges.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=5)
    parser.add_argument('--seed', type=int, default=19)
    opts = parser.parse_args()
    check(opts.width, opts.seed)
