"""Check independent packet orders and earlier-time pointers on actual sphere tables."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import pairwise
from random import Random

import verify_shaved_epoch_disks as shaved
from slit_boundary_tools import extract
from verify_mirrored_ear_unlink import q, true_edges
from verify_paired_packet_suffix_disks import construct, recone_suffix
from verify_repeated_radial_splices import R, bisect_map
from verify_retiring_shaved_guard_sites import faces
from verify_seed_red_normal_disk import boundary, check_section


def pull_boundary_vertex(tri, region, apex, roles):
    """Cone a ball from a single boundary vertex on its unchanged boundary."""
    ball, cells = extract(tri, region, set())
    assert ball.isBall()
    exterior = {}
    for i, abstract in cells.items():
        tet = tri.tetrahedron(i)
        for k in range(4):
            if abstract.adjacentTetrahedron(k) is not None:
                continue
            face = frozenset(shaved.vertices(tet.triangle(k), 2))
            assert len(face) == 3 and face not in exterior
            exterior[face] = (tet.adjacentTetrahedron(k).index(), tet.adjacentGluing(k)[k])
    new_corners = [[apex, *sorted(face)] for face in exterior if apex not in face]
    assert new_corners
    result = R.Triangulation3()
    retained = {i: result.newTetrahedron() for i in range(tri.size()) if i not in region}
    for i, new_tet in retained.items():
        tet = tri.tetrahedron(i)
        for k in range(4):
            mate = tet.adjacentTetrahedron(k).index()
            if mate in retained and new_tet.adjacentTetrahedron(k) is None:
                new_tet.join(k, retained[mate], tet.adjacentGluing(k))

    cones = [result.newTetrahedron() for _ in new_corners]
    slots = defaultdict(list)
    for i, corners in enumerate(new_corners):
        for k in range(4):
            slots[frozenset(corners[:k] + corners[k + 1:])].append((i, k))
    for face, sites in slots.items():
        i, k = sites[0]
        if face in exterior:
            assert len(sites) == 1
            old, other_k = exterior.pop(face)
            other = retained[old]
            other_corners = shaved.vertices(tri.tetrahedron(old), 3)
        else:
            assert len(sites) == 2
            j, other_k = sites[1]
            other, other_corners = cones[j], new_corners[j]
        perm = [other_k if z == k else other_corners.index(v) for z, v in enumerate(new_corners[i])]
        cones[i].join(k, other, R.Perm4(*perm))
    assert not exterior and result.isValid() and result.isClosed()
    images = defaultdict(set)
    for i, kept in retained.items():
        for k in range(4):
            images[tri.tetrahedron(i).vertex(k).index()].add(kept.vertex(k).index())
    assert all(len(vs) == 1 for vs in images.values())
    for name, vs in roles.items():
        roles[name] = set.union(*(images[v] for v in vs))
        assert len(vs) == len(roles[name])
    return result


def product_cells(tri, spatial, temporal):
    keys = {frozenset((*e, *f)) for e in pairwise(spatial) for f in pairwise(temporal)}
    cells = {tet.index() for tet in tri.tetrahedra() if frozenset(shaved.vertices(tet, 3)) in keys}
    assert len(cells) == len(keys)
    return cells


def build(order, choices):
    tri, roles, guards, records = construct(order)
    width = len(records)

    def one(name):
        return shaved.reset.one(roles, name)

    def clock():
        return [one(f'archived{i}') for i in range(width)] + [one('t')]

    def packet(rec):
        return [one('belt_' + q(r + k)) for r in rec[:2] for k in (0, 2)]

    assert len(choices) == width and choices[0] == 0
    for j, (rec, b) in enumerate(zip(records, choices)):
        if j:
            assert 0 <= b < j
            region = product_cells(tri, packet(rec), [one('H'), *clock()[:b + 1]])
            tri = pull_boundary_vertex(tri, region, one('H'), roles)
        tri = recone_suffix(tri, roles, rec, j, width)
        cone = one(f'suffix{j}')
        region = product_cells(tri, packet(rec)[1:3], [*clock()[b:j + 1], cone])
        tri = pull_boundary_vertex(tri, region, cone, roles)
    for j, rec in enumerate(records):
        edge, = true_edges(tri, *packet(rec)[1:3])
        assert edge.degree() == 8
        tri, image, mid = bisect_map(tri, edge)
        roles = {name: {image[v] for v in vs} for name, vs in roles.items()}
        roles[f'pointer{j}'] = {mid}
    return tri, roles, guards, records


def check(width, seed, choices=None):
    rng = Random(seed)
    order = list(range(width))
    rng.shuffle(order)
    choices = [0] + [rng.randrange(j) for j in range(1, width)] if choices is None else choices
    tri, roles, guards, records = build(order, choices)

    def one(name):
        return shaved.reset.one(roles, name)

    def belt(root):
        return one('belt_' + q(root))

    times = [one(f'archived{i}') for i in range(width)] + [one('t')]
    mids = {one(f'pointer{i}') for i in range(width)}
    assert all(true_edges(tri, a, b) for a, b in pairwise(times))
    axis, = true_edges(tri, one('u'), one('v'))
    actual = [f.simplex().vertex(f.vertices()[2]).index() for f in axis.embeddings()]
    word = [q(i) for i in range(3 * len(guards) // 2)]
    for j, (x, y, flank, printed) in enumerate(records):
        word.insert(word.index(flank) + (flank == q(x)), printed)
        word.insert(word.index(q(y)), f'pointer{j}')
    assert len(word) == len(actual)
    origin, sign = next((s, d) for s in range(len(word)) for d in (1, -1)
                        if all(actual[(s + d * i) % len(word)] in roles[z] for i, z in enumerate(word)))
    ordered = [actual[(origin + sign * i) % len(word)] for i in range(len(word))]
    red = {one('belt_' + name) for name in guards} | {one('H')}
    red.update(one(f'suffix{j}') for j in range(width))
    cells = shaved.cell_sets(tri, red)
    all_rims, sections, red_faces, weights = [], [], set(), []
    for j, (x, y, _, _) in enumerate(records):
        mid, cone = one(f'pointer{j}'), one(f'suffix{j}')
        time_neighbours = {t for t in times if true_edges(tri, t, mid)}
        assert time_neighbours == {times[choices[j]], times[-1]}
        assert mid == ordered[word.index(f'pointer{j}')]
        tips = {ordered[word.index(q(z + 1))] for z in (x, y)}
        for receiver in roles[f'receipt{j}']:
            assert len({tip for tip in tips if true_edges(tri, receiver, tip)}) == 1
            assert {v for v in times if true_edges(tri, v, receiver)} == {times[j]}
        assert all(sum(bool(true_edges(tri, receiver, tip)) for receiver in roles[f'receipt{j}']) == 1
                   for tip in tips)
        row, directions = [], []
        for root, inner in ((x, belt(x + 2)), (y, belt(y))):
            a, b = belt(root), belt(root + 2)
            spatial = faces(tri, (times[j], a, b))
            rim = boundary(tri, {face.index() for face in spatial})
            assert len(spatial) == 2 and rim == {e.index() for e in true_edges(tri, a, b)}
            directions.append({e.index() for v in (a, b) for e in true_edges(tri, times[j], v)})
            face, = faces(tri, (cone, a, b))
            red_faces.add(face.index())
            spent = shaved.base_edge(face, cone)
            spoke, = true_edges(tri, cone, inner)
            assert spent in rim
            row.append(rim)
            support = {spent, spoke.index()}
            length, cost = check_section(tri, red, support)
            assert length == 1 and cost == 5 + j - choices[j]
            sections.append(support)
            weights.append(cost)
        assert directions[0].isdisjoint(directions[1])
        rim_vertices = [belt(x + 2), one('H'), belt(y), cone]
        quad = [faces(tri, (mid, u, v)) for u, v in pairwise(rim_vertices + rim_vertices[:1])]
        assert all(len(pair) == 1 for pair in quad)
        rim = boundary(tri, {pair[0].index() for pair in quad})
        assert len(rim) == 4
        row.append(rim)
        all_rims.append(row)

    assert mids.isdisjoint(red)
    seed_faces = {i for i in cells[2] if one('H') in shaved.vertices(tri.triangle(i), 2)}
    assert len(seed_faces) == len(guards) - width
    assert cells[2] == red_faces | seed_faces and not cells[3]
    for d, support in enumerate(sections):
        expected = [[0, 0, 0] for _ in records]
        expected[d // 2][d % 2] = expected[d // 2][2] = 1
        assert [[len(support & rim) for rim in row] for row in all_rims] == expected
    assert len(set.union(*sections)) == 2 * len(sections)
    for i in cells[2]:
        edge_ids = {tri.triangle(i).edge(k).index() for k in range(3)}
        assert sum(bool(s & edge_ids) for s in sections) <= 1
    print(f'Ordered packets {order}; earlier times {choices}. The {2 * width} unit pivots '
          f'have {sum(weights)} total blue passages; each of the {width} clock rims is crossed twice.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=5)
    parser.add_argument('--seed', type=int, default=3)
    parser.add_argument('--choices', type=lambda s: [int(v) for v in s.split(',')])
    args = parser.parse_args()
    check(args.width, args.seed, args.choices)
