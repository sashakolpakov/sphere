"""Check simultaneous red cancellation disks in an arbitrarily ordered packet bank."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import pairwise
from random import Random

import verify_shaved_epoch_disks as shaved
from slit_boundary_tools import boundary, extract, reassemble, sphere_boundary
from verify_mirrored_ear_unlink import q, true_edges
from verify_retiring_shaved_guard_sites import faces
from verify_seed_red_normal_disk import boundary as disk_rim
from verify_seed_red_normal_disk import check_section


def construct(order):
    sites = 4 * len(order) + 2
    guards = [q(3 * i + j) for i in range(sites) for j in (0, 2)]
    tri, names, _ = shaved.reset.ears.chart(sites)
    roles = {name: {v} for name, v in names.items()}
    records = []
    for j, slot in enumerate(order):
        source = 3 * (1 + 4 * slot)
        hub = f'archived{j - 1}' if j else 'H'
        tri, names, record = shaved.reset.write(tri, roles, source, source + 3, hub, j)
        shaved.reset.normalise(tri, roles, names, record, hub, j)
        shaved.shave(tri, roles, guards, record)
        records.append(record)
        shaved.archive(tri, roles, guards, records, j)
    for name, vertex in zip(guards, shaved.guard_materials(tri, roles, guards)):
        roles['belt_' + name] = {vertex}
    return tri, roles, guards, records


def recone_suffix(tri, roles, record, j, width):
    def one(name):
        return shaved.reset.one(roles, name)

    guards = [one('belt_' + q(r + k)) for r in record[:2] for k in (0, 2)]
    spatial = set(map(frozenset, pairwise(guards)))
    times = [one(f'archived{i}') for i in range(width)] + [one('t')]
    temporal = set(map(frozenset, pairwise(times[j:])))
    keep = set()
    for tet in tri.tetrahedra():
        corners = frozenset(shaved.vertices(tet, 3))
        if corners.intersection(times) in temporal and corners.difference(times) in spatial:
            keep.add(tet.index())
    assert len(keep) == 3 * (width - j)
    ball, cells = extract(tri, keep, set())
    assert ball.isBall() and ball.countVertices() == 4 + width - j + 1
    facets, edges, rail = boundary(ball, cells, defaultdict(lambda: ['corner'] * 4))
    assert not rail
    result, external, cones = reassemble(tri, cells, facets, sphere_boundary(facets, edges, rail, 0))
    images = defaultdict(set)
    for oi, kept in external.items():
        old = tri.tetrahedron(oi)
        for k in range(4):
            images[old.vertex(k).index()].add(kept.vertex(k).index())
    assert all(len(vs) == 1 for vs in images.values())
    for name, vs in roles.items():
        roles[name] = {new for old in vs for new in images[old]}
        assert len(roles[name]) == len(vs)
    roles[f'suffix{j}'] = {tet.vertex(0).index() for tet in cones}
    assert len(roles[f'suffix{j}']) == 1 and result.isValid() and result.isClosed()
    return result


def check(width, seed):
    order = list(range(width))
    Random(seed).shuffle(order)
    tri, roles, guards, records = construct(order)
    for j, rec in enumerate(records):
        tri = recone_suffix(tri, roles, rec, j, width)
    shaved.check_receipts(tri, roles, len(guards) // 2, records)

    def one(name):
        return shaved.reset.one(roles, name)

    times = [one(f'archived{j}') for j in range(width)] + [one('t')]
    assert all(true_edges(tri, a, b) for a, b in pairwise(times))
    red = {one('belt_' + name) for name in guards} | {one('H')}
    red.update(one(f'suffix{j}') for j in range(width))
    red_cells = shaved.cell_sets(tri, red)
    assert not red_cells[3]
    red_faces = {face.index() for face in tri.triangles() if one('H') in shaved.vertices(face, 2)
                 and set(shaved.vertices(face, 2)) <= red}
    assert len(red_faces) == len(guards)

    rims, sections, spent, charges = [], [], [], []
    for j, rec in enumerate(records):
        pole, cone = times[j], one(f'suffix{j}')
        belt = [one('belt_' + q(r + k)) for r in rec[:2] for k in (0, 2)]
        local_rims, support, cone_bases = [], set(), []
        directions = []
        for a, b in pairwise(belt):
            face, = faces(tri, (a, b, cone))
            cone_bases.append(shaved.base_edge(face, cone))
            red_faces.add(face.index())
        for a, b, new in [(belt[0], belt[1], cone_bases[0]), (belt[2], belt[3], cone_bases[2])]:
            old_face, = faces(tri, (a, b, one('H')))
            assert new != shaved.base_edge(old_face, one('H'))
            disks = faces(tri, (a, b, pole))
            rim = disk_rim(tri, {f.index() for f in disks})
            assert len(disks) == 2 and rim == {e.index() for e in true_edges(tri, a, b)}
            assert new in rim
            spokes = Counter(f.edge(k).index() for f in disks for k in range(3))
            assert sorted(spokes.values()) == [1, 1, 2, 2]
            directions.append({edge for edge, n in spokes.items() if n == 2})
            local_rims.append(rim)
            support.add(new)
            spent.append(new)
        assert directions[0].isdisjoint(directions[1])
        for v in belt[1:3]:
            edge, = true_edges(tri, v, cone)
            support.add(edge.index())
        section_size, cost = check_section(tri, red, support)
        assert (section_size, cost) == (3, 6)
        sections.append(support)
        charges.append(cost)
        rims.append(local_rims)

    assert red_faces == red_cells[2]
    # Split the common blue apex inside its vertex ball. Each of the two
    # resulting spatial disks collapses across its spent edge after removing
    # the red suffix fan. The remaining seed H disk is a cone on the belt.
    red_edges = {tri.triangle(i).edge(k).index() for i in red_faces for k in range(3)}
    assert red_edges == red_cells[1]
    for j, support in enumerate(sections):
        assert [tuple(len(support & rim) for rim in pair) for pair in rims] == [
            (1, 1) if j == i else (0, 0) for i in range(width)]
    assert len(set.union(*sections)) == sum(map(len, sections))
    for face in red_faces:
        edges = {tri.triangle(face).edge(k).index() for k in range(3)}
        assert sum(bool(edges & s) for s in sections) <= 1
    assert len(set(spent)) == 2 * width
    print(f'Packet order {order}. The {2 * width} spatial disks have disjoint link '
          f'circles at every shared apex. The {width} simultaneous red disks have '
          f'passage counts {charges} and intersection rows (1, 1) on their own packets.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=5)
    parser.add_argument('--seed', type=int, default=3)
    args = parser.parse_args()
    check(args.width, args.seed)
