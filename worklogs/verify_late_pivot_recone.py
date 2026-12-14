"""Check a final complementary disk after reconing an untouched run of reset layers."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import pairwise, product

from fan_archive_compression import recone_certificate, short_disk_certificate
from verify_mirrored_ear_unlink import q, true_edges
from verify_seed_red_normal_disk import (
    boundary,
    collapse_augmented,
    disk_families,
    fan,
    retired,
    shaved,
    supported_seed_sections,
)


def check_section(tri, red, support):
    adjacency = defaultdict(set)
    edges = faces = transfers = 0
    for face in tri.triangles():
        if not set(shaved.vertices(face, 2)) <= red:
            continue
        sel = [face.edge(k).index() for k in range(3) if face.edge(k).index() in support]
        assert len(sel) in (0, 2)
        if sel:
            x, y = sel
            adjacency[x].add(y)
            adjacency[y].add(x)
            edges += 1
    for tet in tri.tetrahedra():
        selected = sum(tet.edge(j).index() in support for j in range(6))
        nr = sum(v in red for v in shaved.vertices(tet, 3))
        if nr == 4 and selected:
            assert selected in (3, 4)
            faces += 1
        if nr == 2:
            transfers += selected
    start = next(iter(support))
    reached, stack = {start}, [start]
    while stack:
        fresh = adjacency[stack.pop()] - reached
        reached.update(fresh)
        stack.extend(fresh)
    assert reached == support and len(support) - edges + faces == 1
    return len(support), edges, faces, transfers


def check(width, seed):
    tri, roles, guards, records, guard, red = fan(width, seed)
    row = len(records) - 2
    x, y = records[row][:2]
    assert x + 3 == y and row >= 2, 'choose a final even job with adjacent spatial slots'
    names = guards[guards.index(q(x)):guards.index(q(y + 2)) + 1]
    interval = [guard[tag] for tag in names]
    times = [retired.reset.one(roles, tag) for tag in ['H', *[f'archived{j}' for j in range(row)]]]
    by_corners = defaultdict(list)
    for tet in tri.tetrahedra():
        by_corners[frozenset(shaved.vertices(tet, 3))].append(tet.index())
    block = set()
    for ends, poles in product(pairwise(interval), pairwise(times)):
        i, = by_corners[frozenset(ends + poles)]
        block.add(i)
    certificate = short_disk_certificate(tri, block)
    assert certificate.complete and not certificate.cut
    out, kept = recone_certificate(tri, certificate)
    carry = {tri.tetrahedron(i).vertex(j).index(): tet.vertex(j).index()
             for i, tet in kept.items() for j in range(4)}
    assert len(carry) == tri.countVertices()
    apex, = set(range(out.countVertices())) - set(carry.values())
    roles = {tag: {carry[v] for v in vs} for tag, vs in roles.items()}
    guard = {tag: carry[v] for tag, v in guard.items()}
    red = {carry[v] for v in red} | {apex}
    interval = [carry[v] for v in interval]
    ends = [carry[times[0]], carry[times[-1]]]
    late = set()
    for u, v in product(interval[1:-1], [apex, *ends]):
        spoke, = true_edges(out, u, v)
        late.add(spoke.index())
    for u, v in (interval[:2], interval[-2:]):
        f, = retired.faces(out, (ends[0], u, v))
        late.add(shaved.base_edge(f, ends[0]))
    seed_support, seed_clock, _ = supported_seed_sections(out, roles, guards, guard, records)
    new_spoke, = true_edges(out, ends[0], apex)
    seed_support.add(new_spoke.index())
    spatial, target, clock = disk_families(out, roles, guards, records, guard)
    collapse_augmented(out, red, spatial + clock)
    check_section(out, red, seed_clock)
    assert all(not seed_clock & boundary(out, disk) for disk in spatial)
    assert [len(seed_clock & boundary(out, disk)) for disk in clock] == [1] + [0] * (width - 1)
    for tet in out.tetrahedra():
        te = {tet.edge(j).index() for j in range(6)}
        if te & late:
            assert not te & seed_clock
        if not (te & late and te & seed_support):
            continue
        assert ends[0] in shaved.vertices(tet, 3)
        for j in range(6):
            e = tet.edge(j)
            v = set(shaved.vertices(e, 1))
            if v <= red:
                assert (e.index() in seed_support) == (ends[0] in v)
                assert (e.index() in late) == (len(v & set(interval[1:-1])) == 1)
    for support, index in ((seed_support, 0), (late, width - 1)):
        cells = check_section(out, red, support)
        for bank in (spatial, target):
            assert [len(support & boundary(out, disk)) for disk in bank] == [int(i == index) for i in range(width)]
        assert all(not support & boundary(out, disk) for disk in clock)
        print(f'Pivot {index}: {cells[:3]} red section cells, {cells[-1]} blue edge-tube transfers.')


if __name__ == '__main__':
    args = ArgumentParser(description=__doc__)
    args.add_argument('--width', type=int, default=3)
    args.add_argument('--seed', type=int, default=6)
    options = args.parse_args()
    check(options.width, options.seed)
