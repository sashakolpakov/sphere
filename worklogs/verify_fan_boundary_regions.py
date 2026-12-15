"""Compute the complementary regions of both horizontal fan graphs on the genuine ideal vertex link.

The fixture records one neutral and two numerical pole faces at both ends of
each packet. A tree in a disk may be contracted without changing the surface
complement. We apply this to the separate numerical star and chronological
combs at each pole, and to the two tripods at each packet.
"""

import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

from regina import engine as R


def circles(successor):
    remaining = set(successor)
    result = []
    while remaining:
        start = next(iter(remaining))
        row = []
        dart = start
        while dart in remaining:
            remaining.remove(dart)
            row.append(dart)
            dart = successor[dart]
        assert dart == start
        result.append(row)
    return result


def rotation(rows):
    return {a: b for row in rows for a, b in zip(row, row[1:] + row[:1])}


def read_link(table, pole):
    vertex = table.vertex(pole)
    link = vertex.buildLink()
    inclusion = vertex.buildLinkInclusion()
    assert link.isClosed() and link.isOrientable()
    turns = {}
    ray = {}
    local_face = defaultdict(set)
    for triangle in link.triangles():
        index = triangle.index()
        source = table.tetrahedron(inclusion.simpImage(index))
        perm = inclusion.facetPerm(index)
        for i in range(3):
            true_face = source.triangle(perm[i]).index()
            local_face[true_face].add(triangle.edge(i).index())
            ray[triangle.vertex(i).index()] = source.edge(perm[3], perm[i]).index()
        corners = (0, 1, 2) if triangle.orientation() > 0 else (2, 1, 0)
        for i, corner in enumerate(corners):
            away = []
            for target in (corners[(i + 1) % 3], corners[(i + 2) % 3]):
                opposite = 3 - corner - target
                endpoint = triangle.edgeMapping(opposite).inverse()[corner]
                assert endpoint in (0, 1)
                away.append(2 * triangle.edge(opposite).index() + endpoint)
            turns[away[0]] = away[1]
    other = {d: d ^ 1 for d in range(2 * link.countEdges())}
    assert set(turns) == set(turns.values()) == set(other)
    return link, turns, other, ray, local_face


def separate_interval(row, interval, turns, other):
    """Peel one contiguous group of true ports into its own vertex disk."""
    ports = [i for i, d in enumerate(row) if d in interval]
    changes = [i for j, i in enumerate(ports) if interval[row[i]] != interval[row[ports[j - 1]]]]
    assert len(changes) == 2, 'The requested disjoint vertex disks interlace'
    i, j = sorted(changes)
    dart = len(other)
    other[dart], other[dart + 1] = dart + 1, dart
    first = row[i:j] + [dart]
    second = row[j:] + row[:i] + [dart + 1]
    turns.update(rotation([first, second]))
    keep = next(d for d, peel in interval.items() if not peel)
    return first if keep in first else second


def region_profile(turns, other, marked, page_darts):
    """Cut a cellular map along a marked subgraph, leaving its full surface complement."""
    faces = circles({d: turns[other[d]] for d in other})
    face_of = {d: i for i, face in enumerate(faces) for d in face}
    parent = list(range(len(faces)))

    def representative(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for a, b in other.items():
        if a < b and a not in marked:
            parent[representative(face_of[a])] = representative(face_of[b])
    region = {d: representative(i) for d, i in face_of.items()}
    chi = Counter(representative(i) for i in range(len(faces)))
    for a, b in other.items():
        if a < b and a not in marked:
            chi[region[a]] -= 1
    vertices = circles(turns)
    marked_turns = {}
    for row in vertices:
        ports = [d for d in row if d in marked]
        if ports:
            marked_turns.update(rotation([ports]))
        else:
            chi[region[row[0]]] += 1
    # At a marked vertex one sector survives for each incident marked dart.
    # Its +1 cancels the copied boundary side belonging to that same dart.
    cuffs = Counter()
    cuff_of = {}
    for index, walk in enumerate(circles({d: marked_turns[other[d]] for d in marked})):
        sides = {region[d] for d in walk}
        assert len(sides) == 1
        piece = sides.pop()
        cuffs[piece] += 1
        for dart in walk:
            cuff_of[dart] = (piece, index)
    if page_darts:
        rims = [{cuff_of[d] for d in darts} for darts in page_darts]
        assert len(rims) == 2 and all(len(rim) == 1 for rim in rims)
        (one, first), (two, second) = [next(iter(rim)) for rim in rims]
        assert first != second
        if one == two:
            assert cuffs[one] == 2 and chi[one] == 0
        else:
            assert sorted((cuffs[one], cuffs[two])) == [1, 3]
    profile = Counter()
    for i, euler in chi.items():
        defect = 2 - cuffs[i] - euler
        assert defect >= 0 and defect % 2 == 0
        profile[defect // 2, cuffs[i]] += 1
    return profile, len(vertices) - len(other) // 2 + len(faces)


def sew_pages(source, data, pages, order):
    copies = len(order) // 2
    assert set(order) == {(h, i) for h in range(copies) for i in (0, 1)}
    table = R.Triangulation3()
    for _ in range(copies):
        table.insertTriangulation(source)
    size = source.size()
    banks = {}
    for h in range(copies):
        for i, page in enumerate(pages):
            seam = []
            for tetrahedron, facet in data['pages'][page]:
                local = table.tetrahedron(h * size + tetrahedron)
                across = local.adjacentTetrahedron(facet)
                seam.append((local.index(), facet, across.index(), local.adjacentGluing(facet)))
                local.unjoin(facet)
            banks[h, i] = seam
    for (h, i), (k, j) in zip(order, order[1:] + order[:1]):
        for old, new in zip(banks[h, 1 - i], banks[k, j]):
            _, _, across, permutation = old
            cell, facet, _, _ = new
            table.tetrahedron(cell).join(facet, table.tetrahedron(across), permutation)
    assert table.isValid() and table.isOrientable()
    return table


def audit(source, data, pages=None, order=None, extra_cuts=()):
    table = source if order is None else sew_pages(source, data, pages, order)
    copies = 1 if order is None else len(order) // 2

    def at(flag, h=0):
        cell, corner = flag
        return table.tetrahedron(cell + h * source.size()), corner

    def material(flag, h=0):
        simplex, corner = at(flag, h)
        return simplex.vertex(corner).index()

    def face(flag, h=0):
        simplex, corner = at(flag, h)
        return simplex.triangle(corner).index()

    pole, u, v = [material(flag) for flag in data['poles']]
    for flag in data['poles']:
        assert len({material(flag, h) for h in range(copies)}) == 1
    link, turns, other, rays, local_faces = read_link(table, pole)
    groups = defaultdict(dict)
    selected = set()
    for h in range(copies):
        for packet in data['packets']:
            site = material(packet['site'], h)
            rows = [(('C', h), packet['neutral'])] + [('W', f) for f in packet['numerical']]
            for role, pair in rows:
                for end, flag in enumerate(pair):
                    edge_id, = local_faces[face(flag, h)]
                    edge = link.edge(edge_id)
                    for k in (0, 1):
                        link_vertex = edge.vertex(k).index()
                        ray = table.edge(rays[link_vertex])
                        tip, = {ray.vertex(j).index() for j in (0, 1)} - {pole}
                        dart = 2 * edge_id + k
                        assert dart not in selected
                        selected.add(dart)
                        if tip == site:
                            groups[link_vertex][dart] = end
                        else:
                            assert tip == (u, v)[end]
                            groups[link_vertex][dart] = role
    for row in circles(turns):
        vertex = link.edge(row[0] // 2).vertex(row[0] % 2).index()
        ports = groups.get(vertex)
        if not ports:
            continue
        roles = set(ports.values())
        # When several copies share a pole, each private chronological comb
        # sits in a single interval among the spokes of the one numerical star.
        keep = 'W' if 'W' in roles else min(roles)
        for role in sorted(roles - {keep}):
            selection = {d: ports[d] == role for d in row if d in ports}
            row = separate_interval(row, selection, turns, other)
    page_darts = []
    for page in extra_cuts:
        assert copies == 1
        darts = set()
        for flag in data['pages'][page]:
            cell, facet = at(flag)
            triangle = cell.triangle(facet)
            if pole in {triangle.vertex(i).index() for i in range(3)}:
                edge, = local_faces[triangle.index()]
                darts.update((2 * edge, 2 * edge + 1))
        assert len(darts) == 4 and darts.isdisjoint(selected)
        selected.update(darts)
        page_darts.append(darts)
    profile, euler = region_profile(turns, other, selected, page_darts)
    assert euler == link.eulerChar()
    return profile


def main():
    path = Path(__file__).with_name('fixtures') / 'fan-boundary-regions.json.gz'
    with gzip.open(path, 'rt') as handle:
        data = json.load(handle)
    source = R.Triangulation3.tightDecoding(data['triangulation'])
    interleaved = [(0, 0), (1, 0), (0, 1), (1, 1)]
    stacked = [(0, 0), (0, 1), (1, 0), (1, 1)]
    three = [(0, 0), (1, 0), (2, 0), (1, 1), (0, 1), (2, 1)]
    examples = [
        ('base', {}, {(0, 2): 8, (0, 4): 1}),
        ('base cut at 2,5', {'extra_cuts': (2, 5)}, {(0, 2): 7, (0, 3): 1, (0, 1): 1}),
        ('base cut at 0,3', {'extra_cuts': (0, 3)}, {(0, 2): 9}),
        ('base cut at 5,6', {'extra_cuts': (5, 6)}, {(0, 2): 9}),
        ('two copies mixed at 2,5', {'pages': (2, 5), 'order': interleaved}, {(0, 2): 14, (0, 6): 1}),
        ('two copies stacked at 2,5', {'pages': (2, 5), 'order': stacked}, {(0, 2): 15, (0, 4): 2}),
        ('two copies mixed at 0,3', {'pages': (0, 3), 'order': interleaved}, {(0, 2): 16, (2, 2): 1}),
        ('three copies mixed at 0,3', {'pages': (0, 3), 'order': three}, {(0, 2): 24, (2, 4): 1}),
    ]
    for label, kwargs, expected in examples:
        found = audit(source, data, **kwargs)
        assert found == expected, (label, found, expected)
        print(label, dict(sorted(found.items())))


if __name__ == '__main__':
    main()
