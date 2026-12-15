"""Cut the marked spheres in the face table and read which permutation entries survive."""

from collections import defaultdict
import json
from pathlib import Path

import regina as R

from verify_bulk_meridian_transfer import graph_cap, pages, reading
from verify_bulk_permutation_edge_registers import between, cyclic
from verify_chronological_meridian_transfers import PERMUTATION, STEPS, replay


def cap_scar_banks(tri, spheres):
    """Cone both sides of oriented face spheres meeting only at vertices.

    Each triangle must have three distinct material vertices. Each sphere is embedded
    and its link trace at a shared vertex must be disjoint from the other traces.
    """
    assert tri.isClosed() and tri.isOrientable() and not tri.isIdeal()
    result = R.Triangulation3(tri)
    start = tri.size()
    outside, inside = [], []
    cut_faces = set()
    for faces in spheres:
        by_edge = defaultdict(list)
        vertices = []
        for i, face in enumerate(faces):
            assert face.index() not in cut_faces
            cut_faces.add(face.index())
            names = [face.vertex(j).index() for j in range(3)]
            assert len(set(names)) == 3
            vertices.append(names)
            for j in range(3):
                a, b = names[(j + 1) % 3], names[(j + 2) % 3]
                by_edge[face.edge(j).index()].append((i, j, a, b))

        graph = defaultdict(list)
        for (i, j, a, b), (k, ell, c, d) in by_edge.values():
            assert (a, b) in ((c, d), (d, c))
            sign = -1 if (a, b) == (c, d) else 1
            graph[i].append((k, sign))
            graph[k].append((i, sign))
            gluing = [0, 0, 0, 3]
            for slot in range(3):
                gluing[slot] = ell if slot == j else vertices[k].index(vertices[i][slot])
            for shore in (0, 1):
                inside.append((start + 2*i + shore, j, start + 2*k + shore, R.Perm4(*gluing)))

        orientation = {0: 1}
        stack = [0]
        while stack:
            i = stack.pop()
            for k, sign in graph[i]:
                value = orientation[i] * sign
                if k not in orientation:
                    orientation[k] = value
                    stack.append(k)
                assert orientation[k] == value
        assert len(orientation) == len(faces)
        for i, face in enumerate(faces):
            for emb in face.embeddings():
                cell, perm = emb.simplex(), emb.vertices()
                sign = cell.orientation() * perm.sign() * orientation[i]
                outside.append((start + 2*i + int(sign > 0), cell.index(), perm))
        start += 2*len(faces)

    assert {k for k, _, _ in outside} == set(range(tri.size(), start))
    result.newTetrahedra(start - tri.size())
    for _, cell, perm in outside:
        result.tetrahedron(cell).unjoin(perm[3])
    for new, cell, perm in outside:
        result.tetrahedron(new).join(3, result.tetrahedron(cell), perm)
    for a, facet, b, perm in inside:
        result.tetrahedron(a).join(facet, result.tetrahedron(b), perm)
    assert result.isValid() and result.isClosed() and result.isOrientable() and not result.isIdeal()
    return result


def singleton_scars(tri, permutation, hub=None):
    _, h, d, _, rims = reading(tri, permutation)
    stock_size = 24 * len(permutation)
    if hub is None:
        hub = tri.tetrahedron(stock_size).vertex(3).index()
    old_vertices = {tri.tetrahedron(k).vertex(j).index()
                    for k in range(stock_size) for j in range(4)}
    labels = {rim: i for i, rim in enumerate(rims)}
    buckets = defaultdict(list)
    for face in tri.triangles():
        vertices = [face.vertex(j).index() for j in range(3)]
        if len(set(vertices)) != 3 or h not in vertices or d not in vertices:
            continue
        corner = next(j for j, v in enumerate(vertices) if v not in (h, d))
        tip = vertices[corner]
        if tip == hub or tip in old_vertices:
            continue
        rim = face.edge(corner).index()
        if rim in labels:
            sides = tuple(sorted(face.edge(j).index() for j in range(3)))
            buckets[labels[rim], tip, sides].append(face)
    result = {}
    for (label, tip, _), faces in buckets.items():
        if len(faces) == 2:
            assert label not in result
            result[label] = (tip, faces)
    assert set(result) == set(range(len(rims)))
    return result


def cap_unused_banks(tri, permutation, unused):
    for label in unused:
        q, h, d, _, rims = reading(tri, permutation)
        first, second = [entry for entry in pages(tri, q, h, d) if entry[2] == rims[label]]
        assert first[:2] == second[:2]
        before = tri.vertex(q).linkEulerChar()
        graph_cap(tri, [first[3], second[3]])
        assert tri.vertex(q).linkEulerChar() == before + 2
    assert tri.isClosed() and not tri.isIdeal()


def exterior_registers(before, after, permutation):
    """Transport the two actual sector walks at the reference edge through the cuts."""
    _, h, d, ref, rims = reading(before, permutation)
    labels = {rim: i for i, rim in enumerate(rims)}
    orbit, bank_rims, letters = set(), {h: {}, d: {}}, {h: [], d: []}
    for emb in before.edge(ref).embeddings():
        cell, order = emb.simplex(), emb.vertices()
        new = after.tetrahedron(cell.index())
        orbit.add(new.edge(order[0], order[1]).index())
        tip = cell.vertex(order[2]).index()
        if tip in bank_rims:
            base, = [order[k] for k in (0, 1) if cell.vertex(order[k]).index() != tip]
            label = labels[cell.edge(base, order[2]).index()]
            letters[tip].append(label)
            bank_rims[tip][label] = new.edge(base, order[2]).index()
    axis, = orbit
    assert after.edge(axis).degree() == before.edge(ref).degree()
    assert cyclic(letters[d]) == cyclic(list(range(len(rims))))
    assert cyclic(letters[h]) == cyclic(sorted(range(len(rims)), key=permutation.__getitem__))
    return bank_rims[d], bank_rims[h]


def scar_copies(before, after, permutation, scars):
    host, donor = exterior_registers(before, after, permutation)
    copies = {}
    for label, (tip, faces) in scars.items():
        face = faces[0]
        corner, = [j for j in range(3) if face.vertex(j).index() == tip]
        by_rim = {}
        for emb in face.embeddings():
            cell, p = after.tetrahedron(emb.simplex().index()), emb.vertices()
            rim = cell.edge(p[(corner + 1) % 3], p[(corner + 2) % 3]).index()
            by_rim[rim] = cell.vertex(p[corner]).index()
        copies[label] = by_rim[host[label]], by_rim[donor[label]]
    return copies


def read_marked_sectors(path, names):
    """Collect numerical edge positions and receipt pairs from the sphere alone."""
    with path.open() as stream:
        certificate = json.load(stream)
    tri = R.Triangulation3.tightDecoding(certificate["sphere"])
    assert tri.isValid() and tri.isClosed() and not tri.isIdeal()
    cell, a, b = certificate["reference"]
    axis = tri.tetrahedron(cell).edge(a, b)
    around = [emb.simplex().triangle(emb.vertices()[3]).index() for emb in axis.embeddings()]
    registers = []
    for name in names:
        markings = certificate[name]
        by_face = {}
        for cell, facet, base, tip in markings["flags"]:
            tet = tri.tetrahedron(cell)
            assert base != tip and facet not in (base, tip)
            face, rim = tet.triangle(facet).index(), tet.edge(base, tip).index()
            assert face not in by_face
            by_face[face] = rim
        order = [face for face in around if face in by_face]
        assert len(order) == len(set(order)) == len(by_face)
        cell, facet, _, _ = markings["start"]
        if not markings["forward"]:
            order.reverse()
        k = order.index(tri.tetrahedron(cell).triangle(facet).index())
        rims = [by_face[face] for face in order[k:] + order[:k]]
        assert len(rims) == len(set(rims))
        registers.append({rim: i for i, rim in enumerate(rims)})
    receipts = defaultdict(list)
    for cell, facet, tip in certificate["read_faces"]:
        tet = tri.tetrahedron(cell)
        assert facet != tip
        a, b = [j for j in range(4) if j not in (facet, tip)]
        receipts[tet.vertex(tip).index()].append(tet.edge(a, b).index())
    assert all(len(rims) == 2 for rims in receipts.values())
    return tri, registers, receipts.values()


def read_block_certificate(path):
    tri, (host, donor), receipts = read_marked_sectors(path, ("source", "target"))
    assert host.keys().isdisjoint(donor)
    packets = {}
    for rims in receipts:
        source, = [host[rim] for rim in rims if rim in host]
        target, = [donor[rim] for rim in rims if rim in donor]
        assert source // 2 not in packets
        packets[source // 2] = target // 2
    assert set(packets) == set(packets.values()) == set(range(len(host) // 2))
    return tri, [packets[i] for i in range(len(packets))]


def read_target_matching(path):
    tri, (donor,), receipts = read_marked_sectors(path, ("target",))
    matching = sorted(tuple(sorted(donor[rim] for rim in pair)) for pair in receipts)
    assert sorted(v for pair in matching for v in pair) == list(range(len(donor)))
    return tri, matching


if __name__ == "__main__":
    before = replay(PERMUTATION, STEPS)
    scars = singleton_scars(before, PERMUTATION)
    sphere = cap_scar_banks(before, [faces for _, faces in scars.values()])
    assert sphere.size() == 200 and sphere.countComponents() == 1
    copies = scar_copies(before, sphere, PERMUTATION, scars)
    assert all(a != b for a, b in copies.values())
    order = [j for j, _, _ in STEPS]
    sides = []
    for i, j in zip(order, order[1:]):
        entry, = [(a, b) for a in (0, 1) for b in (0, 1)
                  if between(sphere, copies[i][a], copies[j][b])]
        sides.append(entry)
    assert sides == [(0, 0), (0, 0), (0, 1), (1, 0)]
    probe = R.Triangulation3(sphere)
    probe.simplify()
    assert probe.isSphere()
    print(f"200-tetrahedron sphere, chronological edge sides {sides}")
    prefix = replay(PERMUTATION, STEPS[:-1])
    cap_unused_banks(prefix, PERMUTATION, [order[-1]])
    prefix_scars = singleton_scars(prefix, PERMUTATION)
    completed = cap_scar_banks(prefix, [faces for _, faces in prefix_scars.values()])
    prefix_copies = scar_copies(prefix, completed, PERMUTATION, prefix_scars)
    assert between(completed, prefix_copies[2][0], prefix_copies[0][1])
    assert completed.size() == 192
    completed.simplify()
    assert completed.isSphere()
    print("192-tetrahedron sphere, source 2 to target 0 retained through direct completion")
    packet_sphere, order = read_block_certificate(Path(__file__).with_name("four-crossed-permutation-blocks.json"))
    assert packet_sphere.size() == 322 and order == [1, 3, 2, 0]
    packet_sphere.simplify()
    assert packet_sphere.isSphere()
    print(f"322-tetrahedron sphere, directly decoded packet permutation {order}")
    target_sphere, matching = read_target_matching(Path(__file__).with_name("five-pairs-on-one-sphere-register.json"))
    assert target_sphere.size() == 394 and matching == [(0, 7), (1, 6), (2, 4), (3, 8), (5, 9)]
    target_sphere.simplify()
    assert target_sphere.isSphere()
    print(f"394-tetrahedron sphere, target matching {matching}")
