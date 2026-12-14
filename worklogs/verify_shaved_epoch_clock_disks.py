"""Check the third meridian and the chronological prefix on the shaved guard bank."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import pairwise

import verify_shaved_epoch_disks as shaved
from verify_mirrored_ear_unlink import q, true_edges
from verify_repeated_radial_splices import bisect_map
from verify_scar_forest_windows import Components


def rim_edges(tri, vertices):
    result = []
    for a, b in zip(vertices, vertices[1:] + vertices[:1]):
        edge, = true_edges(tri, a, b)
        result.append(edge.index())
    return result


def boundary_word(edges):
    value = 0
    for edge in edges:
        value ^= 1 << edge
    return value


def reduce_word(value, basis):
    while value and (pivot := value.bit_length() - 1) in basis:
        value ^= basis[pivot]
    return value


def check_red_spine(tri, cells, banks, levels, records, material):
    vertices, edges, faces, tetrahedra = (set(layer) for layer in cells)
    assert not tetrahedra
    incident = defaultdict(set)
    for number in faces:
        face = tri.triangle(number)
        for k in range(3):
            incident[face.edge(k).index()].add(number)

    def remove_face(edge):
        number, = incident[edge]
        assert edge in edges and number in faces
        edges.remove(edge)
        faces.remove(number)
        for k in range(3):
            incident[tri.triangle(number).edge(k).index()].remove(number)

    def old_diagonal(root):
        a, b = material[q(root)], material[q(root + 2)]
        face, = (f for f in tri.triangles()
                 if set(shaved.vertices(f, 2)) == {levels[0], a, b})
        return shaved.base_edge(face, levels[0])

    for bank, even_side in zip(banks, (0, 1)):
        for k, pole in enumerate(levels):
            if k:
                for root in records[2 * k - 1][:2]:
                    if material[q(root)] in bank:
                        remove_face(old_diagonal(root))
            if 2 * k < len(records):
                root = records[2 * k][even_side]
                slit = bank.index(material[q(root)])
                remove_face(old_diagonal(root))
            else:
                slit = 0
                end_edge, = true_edges(tri, bank[0], bank[1])
                remove_face(end_edge.index())
            for position in [*range(slit, 0, -1), *range(slit + 1, len(bank) - 1)]:
                radial, = true_edges(tri, pole, bank[position])
                remove_face(radial.index())
    assert not faces
    # The remaining numerical trees are each attached to one sentinel.
    keep = set(levels) | {banks[0][0], banks[0][-1]}
    star = defaultdict(set)
    for edge in edges:
        for v in shaved.vertices(tri.edge(edge), 1):
            star[v].add(edge)
    leaves = [v for v in vertices - keep if len(star[v]) == 1]
    while leaves:
        v = leaves.pop()
        edge, = star[v]
        vertices.remove(v)
        edges.remove(edge)
        for w in shaved.vertices(tri.edge(edge), 1):
            star[w].remove(edge)
            if w not in keep and len(star[w]) == 1:
                leaves.append(w)
    assert vertices == keep
    expected = {true_edges(tri, end, pole)[0].index() for end in (banks[0][0], banks[0][-1])
                for pole in levels}
    assert edges == expected


def check(width, seed):
    tri, roles, sites, guards, records = shaved.construct(width, seed)
    original, old_disks = shaved.check_complex(tri, roles, guards, records)
    shaved.collapses(tri, original, [choices[0] for choices in old_disks])
    ordered = dict(zip(guards, shaved.guard_materials(tri, roles, guards)))
    red = original[0]
    times = [shaved.reset.one(roles, f"archived{j}") for j in range(len(records))]
    hub = shaved.reset.one(roles, "H")
    exterior_vertex = shaved.reset.one(roles, "v")
    assert sites == 4 * width
    sentinels = []
    for first in (3 * width, 6 * width):
        edge, = true_edges(tri, ordered[q(first - 1)], ordered[q(first)])
        word = [emb.simplex().vertex(emb.vertices()[2]).index() for emb in edge.embeddings()]
        prefix = [hub, *times]
        assert any(all(word[(s + d * j) % len(word)] == v for j, v in enumerate(prefix))
                   for d in (1, -1) for s in range(len(word)))
        tri, moved, midpoint = bisect_map(tri, edge)
        red = {moved[v] for v in red} | {midpoint}
        times = [moved[v] for v in times]
        ordered = {k: moved[v] for k, v in ordered.items()}
        hub, exterior_vertex = moved[hub], moved[exterior_vertex]
        sentinels = [moved[v] for v in sentinels] + [midpoint]

    a, b = sentinels
    inner = [ordered[z] for z in guards[2 * width:4 * width]]
    outer = [ordered[z] for z in guards[4 * width:] + guards[:2 * width]]
    banks = [[a, *inner, b], [b, *outer, a]]
    red_cells = shaved.cell_sets(tri, red)
    check_red_spine(tri, red_cells, banks, [hub, *times[1::2]], records, ordered)
    red_faces = red_cells[2]
    basis = {}
    for number in red_faces:
        face = tri.triangle(number)
        value = reduce_word(boundary_word(face.edge(k).index() for k in range(3)), basis)
        if value:
            basis[value.bit_length() - 1] = value

    disks = {}
    prefix = 0
    previous = hub
    for j in range(0, len(records), 2):
        apex, following = times[j:j + 2]
        circles = []
        for side, root in enumerate(records[j][:2]):
            a, b = (ordered[q(root + k)] for k in (0, 2))
            edges = true_edges(tri, a, b)
            assert len(edges) == 2
            faces = [f for f in tri.triangles() if set(shaved.vertices(f, 2)) == {a, b, apex}]
            assert len(faces) == 2
            counts = Counter(f.edge(k).index() for f in faces for k in range(3))
            bigon = {edge.index() for edge in edges}
            assert {e for e, count in counts.items() if count == 1} == bigon
            circles.append({e for e, count in counts.items() if count == 2})
            disks[j, side] = {f.index() for f in faces}
            if side == 0:
                prefix ^= boundary_word(bigon)

        a, b = sentinels
        outer = [a, previous, b, following]
        faces = []
        for x, y in pairwise(outer + outer[:1]):
            face, = (f for f in tri.triangles() if set(shaved.vertices(f, 2)) == {x, y, apex})
            faces.append(face)
        counts = Counter(f.edge(k).index() for f in faces for k in range(3))
        assert sorted(counts.values()) == [1] * 4 + [2] * 4
        assert {e for e, count in counts.items() if count == 1} == set(rim_edges(tri, outer))
        circles.append({e for e, count in counts.items() if count == 2})
        assert sum(map(len, circles)) == len(set.union(*circles))
        disks[j, 2] = {f.index() for f in faces}
        assert reduce_word(prefix ^ boundary_word(rim_edges(tri, [a, following, b, hub])), basis) == 0
        previous = following

    blocked = set.union(*disks.values())
    chambers = Components()
    for tet in tri.tetrahedra():
        for i in range(4):
            face = tet.triangle(i)
            if face.index() not in blocked and set(shaved.vertices(face, 2)) - red:
                chambers.join(tet.index(), tet.adjacentTetrahedron(i).index())
    root = chambers.root(tri.vertex(exterior_vertex).embedding(0).simplex().index())
    nodes = set()
    central = 0
    for j in range(0, len(records), 2):
        links = []
        for side in range(3):
            pairs = {tuple(sorted(chambers.root(em.simplex().index()) for em in tri.triangle(f).embeddings()))
                     for f in disks[j, side]}
            pair, = pairs
            links.append(pair)
        vertices = set().union(*links)
        nodes.update(vertices)
        assert len(vertices) == 3 and len(set(links)) == 3 and all(x != y for x, y in links)
        central += root in vertices
    assert len(nodes) == 2 * width + 1
    print(f"{width} independent prefixes, {width} four-face clock disks, "
          f"{len(nodes)} triple-cut balls, {central} disk triangles incident to the numerical ball.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=2)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()
    check(args.width, args.seed)
