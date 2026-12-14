"""Check a red normal disk against a full blue disk system in the advancing fan."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import pairwise

import verify_retiring_shaved_guard_sites as retired
import verify_shaved_epoch_disks as shaved
from verify_mirrored_ear_unlink import q, true_edges
from verify_notched_retirement_disks import collapse_augmented
from verify_repeated_radial_splices import bisect_map


def fan(width, seed):
    sites, jobs = retired.reset.independent_orders(width, seed)
    jobs = [(3 * (j // 2), y + 3 * width) if j % 2 else (x, y - 3 * width)
            for j, (x, y) in enumerate(jobs)]
    tri, roles, guards, records, _, _ = retired.construct(width, seed, sites_jobs=(sites, jobs))
    guard = dict(zip(guards, shaved.guard_materials(tri, roles, guards)))
    red = retired.red_materials(tri, roles, guards, records) | roles['k'] | roles[q(3 * (sites + 1) + 1)]
    anchor_name = guards[-1]
    for flank in (0, 2):
        for i in range(width):
            edge, = true_edges(tri, guard[anchor_name], guard[q(3 * i + flank)])
            tri, carried, midpoint = bisect_map(tri, edge)
            roles = {name: {carried[v] for v in vs} for name, vs in roles.items()}
            guard = {name: carried[v] for name, v in guard.items()}
            red = {carried[v] for v in red}
            roles[f'gap_{i}_{flank}'] = {midpoint}
    return tri, roles, guards, records, guard, red


def boundary(tri, disk):
    occurrences = Counter(tri.triangle(face).edge(i).index() for face in disk for i in range(3))
    assert set(occurrences.values()) == {1, 2}
    return {edge for edge, count in occurrences.items() if count == 1}


def disk_families(tri, roles, guards, records, guard):
    def one(name):
        return retired.reset.one(roles, name)

    source, target = [], []
    for j in range(0, len(records), 2):
        for root, bank in zip(records[j][:2], (source, target)):
            a, b = (guard[q(root + offset)] for offset in (0, 2))
            disk = {f.index() for f in retired.faces(tri, (one(f'archived{j}'), a, b))}
            assert len(disk) == 2
            assert boundary(tri, disk) == {e.index() for e in true_edges(tri, a, b)}
            bank.append(disk)

    def quad(i, flank, other):
        apex = one(f'gap_{i}_{flank}')
        rim = [guard[guards[-1]], one('k'), guard[q(3 * i + flank)], one(other)]
        disk, edges = set(), set()
        for a, b in pairwise(rim + rim[:1]):
            face, = retired.faces(tri, (apex, a, b))
            disk.add(face.index())
            edges.add(shaved.base_edge(face, apex))
        assert len(disk) == len(edges) == 4 and edges == boundary(tri, disk)
        return disk

    # The initial gap has its own red H sector. Each internal intermediate
    # gap separates the red directions k and its odd archived pole.
    clock = [quad(0, 0, 'H')]
    clock.extend(quad(i, 2, f'archived{2 * i + 1}') for i in range(len(source) - 1))
    return source, target, clock


def supported_seed_sections(tri, roles, guards, guard, records):
    hub = retired.reset.one(roles, 'H')
    first, second = records[0][:2]
    inside = guards[guards.index(q(first + 2)):guards.index(q(second)) + 1]
    support = set()
    for name in inside:
        spoke, = true_edges(tri, hub, guard[name])
        support.add(spoke.index())
    for root in (first, second):
        a, b = (guard[q(root + offset)] for offset in (0, 2))
        face, = retired.faces(tri, (hub, a, b))
        support.add(shaved.base_edge(face, hub))
    left, right = guard[q(second)], guard[q(second + 2)]
    target_face, = retired.faces(tri, (hub, left, right))
    target_edge = shaved.base_edge(target_face, hub)
    tail = {target_edge}
    for name in guards[guards.index(q(second + 2)):]:
        spoke, = true_edges(tri, hub, guard[name])
        tail.add(spoke.index())
    assert support & tail == {target_edge}
    return support, tail, target_face.index()


def check_section(tri, red, support):
    neighbours = defaultdict(set)
    segments = 0
    for face in tri.triangles():
        if not set(shaved.vertices(face, 2)) <= red:
            continue
        selected = [face.edge(i).index() for i in range(3) if face.edge(i).index() in support]
        assert len(selected) in (0, 2)
        if selected:
            x, y = selected
            neighbours[x].add(y)
            neighbours[y].add(x)
            segments += 1
    assert set(neighbours) == support and segments == len(support) - 1
    assert sorted(len(s) for s in neighbours.values()) == [1, 1] + [2] * (len(support) - 2)
    found, pending = set(), [next(iter(support))]
    while pending:
        edge = pending.pop()
        if edge not in found:
            found.add(edge)
            pending.extend(neighbours[edge] - found)
    assert found == support

    transfers = 0
    for cell in tri.tetrahedra():
        selected = [cell.edge(i) for i in range(6) if cell.edge(i).index() in support]
        red_count = sum(v in red for v in shaved.vertices(cell, 3))
        assert red_count != 4 or not selected
        if red_count == 2:
            transfers += len(selected)
    return segments, transfers


def check(width, seed):
    tri, roles, guards, records, guard, red = fan(width, seed)
    markers = [retired.reset.one(roles, f'gap_{i}_{flank}') for i in range(width) for flank in (0, 2)]
    assert all(true_edges(tri, a, b) for a, b in pairwise(markers))
    for i, m in enumerate(markers[::2]):
        assert true_edges(tri, m, retired.reset.one(roles, f'archived{2 * i}'))
    spatial, target, clock = disk_families(tri, roles, guards, records, guard)
    collapse_augmented(tri, red, spatial + clock)
    first, clock_seed, shared_face = supported_seed_sections(tri, roles, guards, guard, records)
    for face in tri.triangles():
        if set(shaved.vertices(face, 2)) <= red:
            edges = {face.edge(i).index() for i in range(3)}
            assert bool(edges & first and edges & clock_seed) == (face.index() == shared_face)
    for collection in (spatial, target):
        assert [len(first & boundary(tri, disk)) for disk in collection] == [1] + [0] * (width - 1)
    assert all(not first & boundary(tri, disk) for disk in clock)
    assert all(not clock_seed & boundary(tri, disk) for disk in spatial)
    assert [len(clock_seed & boundary(tri, disk)) for disk in clock] == [1] + [0] * (width - 1)
    values = [check_section(tri, red, support) for support in (first, clock_seed)]
    print(f'{2 * width} writes and {len(spatial + clock)} blue disks cut to a ball. '
          f'The two red disks have (interval segments, two-blue transfers) {values}; '
          'their geometric intersection matrix on the two pivots is the identity.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=3)
    parser.add_argument('--seed', type=int, default=3)
    opts = parser.parse_args()
    check(opts.width, opts.seed)
