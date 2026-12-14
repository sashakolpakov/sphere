"""Certify spatial disk systems after notching the monotone retirement gaps."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import product

import verify_retiring_shaved_guard_sites as retired
import verify_shaved_epoch_disks as shaved
from verify_mirrored_ear_unlink import q, true_edges
from verify_repeated_radial_splices import bisect_map


def collapse_augmented(tri, red, disks):
    cells = shaved.cell_sets(tri, red)
    cells[2].update(i for disk in disks for i in disk)
    parents = [defaultdict(set) for _ in cells]
    facets = {}
    for d in (3, 2, 1):
        for i in cells[d]:
            cell = (tri.edge, tri.triangle, tri.tetrahedron)[d - 1](i)
            bd = tuple(cell.face(d - 1, j).index() for j in range(d + 1))
            assert len(set(bd)) == d + 1
            facets[d, i] = bd
            for j in bd:
                cells[d - 1].add(j)
                parents[d - 1][j].add(i)

    free = [(d, i) for d in (0, 1, 2) for i in cells[d] if len(parents[d][i]) == 1]
    while free:
        d, i = free.pop()
        if i not in cells[d] or len(parents[d][i]) != 1:
            continue
        j, = parents[d][i]
        if parents[d + 1][j]:
            continue
        for dim, index in ((d, i), (d + 1, j)):
            cells[dim].remove(index)
            for k in facets.get((dim, index), ()):
                parents[dim - 1][k].remove(index)
                if len(parents[dim - 1][k]) == 1:
                    free.append((dim - 1, k))
    assert list(map(len, cells)) == [1, 0, 0, 0]


def check(width, seed, all_choices):
    sites, jobs = retired.reset.independent_orders(width, seed)
    jobs = [(3 * (j // 2), y) if j % 2 else (x, y) for j, (x, y) in enumerate(jobs)]
    tri, roles, guards, records, _, _ = retired.construct(width, seed, sites_jobs=(sites, jobs))
    guard = dict(zip(guards, shaved.guard_materials(tri, roles, guards)))
    red = retired.red_materials(tri, roles, guards, records) | roles['k'] | roles[q(3 * (sites + 1) + 1)]
    anchor = guard[guards[-1]]
    gaps = []
    for r in range(1, width):
        edge, = true_edges(tri, anchor, guard[q(3 * r)])
        ring = [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]
        blue = [v for v in ring if v not in red]
        pole, = roles[f'archived{2 * r}']
        assert len(ring) == 6 and blue == [pole]
        tri, carried, midpoint = bisect_map(tri, edge)
        red = {carried[v] for v in red}
        guard = {name: carried[v] for name, v in guard.items()}
        roles = {name: {carried[v] for v in vs} for name, vs in roles.items()}
        anchor = carried[anchor]
        gaps = [carried[v] for v in gaps] + [midpoint]
    choices = []
    for j in range(0, len(records), 2):
        pole, = roles[f'archived{j}']
        pair = []
        for root in records[j][:2]:
            a, b = guard[q(root)], guard[q(root + 2)]
            faces = retired.faces(tri, (a, b, pole))
            assert len(faces) == 2
            counts = Counter(f.edge(k).index() for f in faces for k in range(3))
            assert sorted(counts.values()) == [1, 1, 2, 2]
            assert {e for e, count in counts.items() if count == 1} == {e.index() for e in true_edges(tri, a, b)}
            pair.append([f.index() for f in faces])
        choices.append(pair)
    count = 0
    for disks in product(*choices) if all_choices else [[d[i % 2] for i, d in enumerate(choices)]]:
        collapse_augmented(tri, red, disks)
        count += 1
    for r, v in enumerate(gaps, start=1):
        neighbours = {w.index() for e in tri.edges() if v in shaved.vertices(e, 1)
                      for w in (e.vertex(0), e.vertex(1)) if w.index() != v and w.index() not in red}
        assert neighbours == roles[f'archived{2 * r}']
    print(f'{2 * width} writes, {len(gaps)} temporal gaps, {width} disks, {count} collapses to a point.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=3)
    parser.add_argument('--seed', type=int, default=3)
    parser.add_argument('--all-choices', action='store_true')
    opts = parser.parse_args()
    check(opts.width, opts.seed, opts.all_choices)
