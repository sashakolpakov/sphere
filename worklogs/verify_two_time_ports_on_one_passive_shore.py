"""Check two independently chosen times on one shore of a passive strip."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import pairwise
from random import Random

from slit_boundary_tools import boundary as boundary_faces
from slit_boundary_tools import extract, reassemble, sphere_boundary
from verify_earlier_time_packet_pointers import product_cells, pull_boundary_vertex
from verify_mirrored_ear_unlink import q, true_edges
from verify_paired_packet_suffix_disks import construct
from verify_repeated_radial_splices import bisect_map
from verify_retiring_shaved_guard_sites import faces, local_regions
from verify_seed_red_normal_disk import boundary
from verify_shaved_epoch_disks import reset


def check(width, slot, early, late, seed):
    assert 0 <= slot < width and 0 < early < late < width
    order = list(range(width))
    Random(seed).shuffle(order)
    tri, roles, _, _ = construct(order)

    def one(name):
        return reset.one(roles, name)

    def clock():
        return [one(f'archived{j}') for j in range(width)] + [one('t')]

    def strip():
        return [one('belt_' + q(12 * slot + k)) for k in (9, 11, 12)]

    cells = product_cells(tri, strip(), [one('H'), *clock()[:early + 1]])
    tri = pull_boundary_vertex(tri, cells, one('H'), roles)
    cells = product_cells(tri, strip(), clock()[early:late + 1])
    tri = pull_boundary_vertex(tri, cells, strip()[0], roles)
    cells = product_cells(tri, strip(), clock()[late:])
    piece, abstract = extract(tri, cells, set())
    assert piece.isBall()
    boundary_tris, edges, rails = boundary_faces(piece, abstract, defaultdict(lambda: ['corner'] * 4))
    new, retained, cones = reassemble(tri, abstract, boundary_tris, sphere_boundary(boundary_tris, edges, rails, 0))
    images = {tri.tetrahedron(i).vertex(k).index(): tet.vertex(k).index()
              for i, tet in retained.items() for k in range(4)}
    roles = {tag: {images[u] for u in vs} for tag, vs in roles.items()}
    roles['suffix'] = {cone.vertex(0).index() for cone in cones}
    assert len(roles['suffix']) == 1
    tri = new
    for i in range(2):
        edge, = true_edges(tri, *strip()[i:i + 2])
        tri, images, mid = bisect_map(tri, edge)
        roles = {tag: {images[u] for u in vs} for tag, vs in roles.items()}
        roles[f'mid{i}'] = {mid}

    left, middle, right = strip()
    first, second = one('mid0'), one('mid1')
    head, end = one('H'), one('suffix')
    times = clock()
    a, b = times[early], times[late]
    assert true_edges(tri, first, second)
    charts = [
        (first, [left, head, middle, end]), (second, [middle, head, right, end]),
        (a, [left, head, right]), (b, [left, end, right]),
    ]
    disks = []
    for apex, rim in charts:
        pages = [faces(tri, (apex, x, y)) for x, y in pairwise(rim + rim[:1])]
        assert all(len(opts) == 1 for opts in pages)
        disk = {opts[0].index() for opts in pages}
        assert len(boundary(tri, disk)) == len(rim)
        disks.append(disk)

    for i, (mid, other) in enumerate(((first, second), (second, first))):
        sectors, _ = local_regions(tri, mid, disks[i])
        assert len(sectors[a]) == 1 and sectors[a] == sectors[b] == sectors[other]
        assert sectors[a].isdisjoint(sectors[times[-1]])
    at_mid, _ = local_regions(tri, second, disks[1])
    assert at_mid[one('u')] == at_mid[one('v')] == at_mid[times[-1]]
    for i, stamp in enumerate((early, late), start=2):
        at_time, _ = local_regions(tri, times[stamp], disks[i])
        receipts = roles[f'receipt{stamp}']
        assert len(at_time[first]) == 1 and at_time[first] == at_time[second]
        assert all(at_time[first].isdisjoint(at_time[v])
                   for v in [times[stamp - 1], times[stamp + 1], *receipts])

    across, = true_edges(tri, left, right)
    red = {one('H'), one('suffix')} | {one(tag) for tag in roles if tag.startswith('belt_')}
    for em in across.embeddings():
        tet = em.simplex()
        assert {tet.vertex(i).index() for i in range(4)} & red == {left, right}
    assert across.degree() == late - early + 2
    print(f'Both midpoints retain times {early},{late} on one shore. Either triangular cap '
          f'isolates its own time label. The loose red diagonal has {across.degree()} '
          f'two-blue sectors across the interval of {late - early} clock edges.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=5)
    parser.add_argument('--slot', type=int, default=2)
    parser.add_argument('--early', type=int, default=1)
    parser.add_argument('--late', type=int, default=3)
    parser.add_argument('--seed', type=int, default=3)
    opts = parser.parse_args()
    check(opts.width, opts.slot, opts.early, opts.late, opts.seed)
