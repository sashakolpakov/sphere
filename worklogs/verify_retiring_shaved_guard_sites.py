"""Retire spent guards, check their four-sector diagonals and test a numerical clock."""

from argparse import ArgumentParser
from collections import defaultdict
from functools import partial

import verify_four_letter_guard_resets as reset
import verify_shaved_epoch_disks as shaved
from verify_mirrored_ear_unlink import q, true_edges
from verify_on_demand_numerical_clock import red_rank
from verify_printed_pair_on_private_radial_pages import local_move
from verify_repeated_radial_splices import bisect_map


def pachner(tri, roles, simplex):
    carried = local_move(tri, {v: v for v in range(tri.countVertices())}, partial(tri.pachner, simplex))
    assert carried is not None
    for name, vertices in roles.items():
        roles[name] = {carried[v] for v in vertices}


def faces(tri, materials):
    names = dict(zip("abc", materials))
    return [tri.triangle(i) for i in reset.ears.incident_faces(tri, names, ("a", "b", "c"))]


def flip_face(tri, roles, side, opposite):
    materials = [reset.one(roles, key) for key in side]
    allowed = set.union(*(roles[key] for key in opposite))
    face, = (f for f in faces(tri, materials)
             if {em.simplex().vertex(em.face()).index() for em in f.embeddings()} <= allowed)
    pachner(tri, roles, face)


def remove_edge(tri, roles, a, b):
    e, = true_edges(tri, reset.one(roles, a), reset.one(roles, b))
    assert e.degree() == 3
    pachner(tri, roles, e)


def retire(tri, roles, old, left, point, right, *, tip_on_frontier=None):
    a, x, y = shaved.frontier_materials(tri, roles, [point, left, right], tip_on_frontier)
    t, k, archived = (reset.one(roles, key) for key in ("t", "k", old))
    e, = true_edges(tri, t, a)
    ring = [em.simplex().vertex(em.vertices()[2]).index() for em in e.embeddings()]
    assert len(ring) == 4 and set(ring) == {k, x, archived, y}
    assert ring[(ring.index(k) + 2) % 4] == archived
    roles["retiring"] = {a}
    flip_face(tri, roles, ("t", "k", "retiring"), (left, right))
    remove_edge(tri, roles, "t", "retiring")
    assert not true_edges(tri, reset.one(roles, "t"), reset.one(roles, "retiring"))


def construct(width, seed, clock="none", *, sites_jobs=None):
    used_sites, jobs = reset.independent_orders(width, seed) if sites_jobs is None else sites_jobs
    sites = used_sites + 2 + (width if clock != "none" else 0)
    guards = [q(3 * i + j) for i in range(sites) for j in (0, 2)]
    frontier = list(guards)
    tri, names, _ = reset.ears.chart(sites)
    roles = {k: {v} for k, v in names.items()}
    records, preceding, clocks = [], {}, {}
    expected = 18 * sites
    for j, (source, target) in enumerate(jobs):
        hub = f"archived{j-1}" if j else "H"
        tri, names, record = reset.write(tri, roles, source, target, hub, j)
        reset.normalise(tri, roles, names, record, hub, j)
        shaved.shave(tri, roles, guards, record)
        records.append(record)
        install = clock == ("odd" if j % 2 else "even")
        if install:
            root = 3 * (used_sites + j // 2)
            a, tip, b = [q(root + d) for d in range(3)]
            remove_edge(tri, roles, "t", tip)
        shaved.archive(tri, roles, guards, records, j, frontier=frontier)
        old = f"archived{j}"
        expected += 83 + len(frontier)
        if install:
            left = frontier[frontier.index(a) - 1]
            right = frontier[(frontier.index(b) + 1) % len(frontier)]
            flip_face(tri, roles, ("t", a, b), ("k", old))
            flip_face(tri, roles, ("k", a, b), (tip, old))
            remove_edge(tri, roles, "t", a)
            remove_edge(tri, roles, "t", b)
            flip_face(tri, roles, ("t", "k", old), (left, right))
            frontier.remove(a)
            frontier.remove(b)
            clocks[j] = tip
        for root in (source, target):
            preceding[root] = frontier[frontier.index(q(root)) - 1]
            for point in (q(root), q(root + 2)):
                i = frontier.index(point)
                retire(tri, roles, old, frontier[i - 1], point, frontier[(i + 1) % len(frontier)])
                frontier.remove(point)
        assert tri.size() == expected
    shaved.check_receipts(tri, roles, sites, records)
    assert len(frontier) == 4 and tri.isValid() and tri.isClosed()
    return tri, roles, guards, records, preceding, clocks


def local_regions(tri, apex, blocked):
    link, inclusion, material = reset.link_data(tri, apex)
    labels = {}
    materials, cells = defaultdict(set), defaultdict(set)
    for face in link.triangles():
        start = face.index()
        if start in labels:
            continue
        stack = [start]
        labels[start] = start
        while stack:
            i = stack.pop()
            f = link.triangle(i)
            tet = tri.tetrahedron(inclusion.simpImage(i))
            perm = inclusion.facetPerm(i)
            cells[tet.index()].add(start)
            for v in shaved.vertices(f, 2):
                materials[material[v]].add(start)
            for k in range(3):
                if tet.triangle(perm[k]).index() in blocked:
                    continue
                nxt = f.adjacentTriangle(k).index()
                if nxt not in labels:
                    labels[nxt] = start
                    stack.append(nxt)
    return materials, cells


def red_materials(tri, roles, guards, records):
    red = set(shaved.guard_materials(tri, roles, guards)) | roles["H"]
    return red.union(*(roles[f"archived{i}"] for i in range(1, len(records), 2)))


def check(tri, roles, guards, records, preceding, clocks):
    red = red_materials(tri, roles, guards, records)
    genus = len(records) // 2 + sum(i % 2 == 0 for i in clocks)
    assert red_rank(tri, red) == genus
    vu, _ = reset.ears.rail(tri, {k: reset.one(roles, k) for k in ("v", "u")}, "v", "u")
    for j, tip in clocks.items():
        a, p = reset.one(roles, f"archived{j}"), reset.one(roles, tip)
        assert vu.count(p) == 1 and len(true_edges(tri, a, p)) == 1
        if a in red:
            barriers = {f.index() for f in tri.triangles() if set(shaved.vertices(f, 2)) <= red}
            sectors, _ = local_regions(tri, a, barriers)
            others = [reset.one(roles, f"archived{j-1}"),
                      reset.one(roles, f"archived{j+1}" if j+1 < len(records) else "t"),
                      *roles[f"receipt{j}"]]
            assert all(sectors[v].isdisjoint(sectors[p]) for v in others)
    for j, record in enumerate(records):
        for root in record[:2]:
            a, b, x = shaved.guard_materials(tri, roles, [q(root), q(root + 2), preceding[root]])
            pole, hub, k = (reset.one(roles, tag) for tag in (f"archived{j}", "H", "k"))
            hface, = faces(tri, (hub, a, b))
            old = shaved.base_edge(hface, hub)
            new, = (e for e in true_edges(tri, a, b) if e.index() != old)
            ring = [em.simplex().vertex(em.vertices()[2]).index() for em in new.embeddings()]
            assert len(ring) == 4 and {pole, x, k} <= set(ring)
            assert ring[(ring.index(pole) + 2) % 4] == k
            numerical, = set(ring) - {pole, x, k}
            assert faces(tri, (k, reset.one(roles, "u"), numerical))
            tri, carried, midpoint = bisect_map(tri, new)
            for tag, vs in roles.items():
                roles[tag] = {carried[v] for v in vs}
            roles[f"cut{root}"] = {midpoint}
    assert red_rank(tri, red_materials(tri, roles, guards, records)) == genus
    for j, record in enumerate(records):
        root = record[1]
        a, b, x = shaved.guard_materials(tri, roles, [q(root), q(root + 2), preceding[root]])
        pole, z, k, hub = (reset.one(roles, tag) for tag in (f"archived{j}", f"cut{root}", "k", "H"))
        hface, = faces(tri, (hub, a, b))
        old = shaved.base_edge(hface, hub)
        disk = {f.index() for f in faces(tri, (pole, a, b)) if shaved.base_edge(f, pole) == old}
        for v in (a, b):
            for apex in (x, pole):
                face, = faces(tri, (apex, z, v))
                disk.add(face.index())
        assert len(disk) == 5
        own_tip, = (p for p in roles[q(root + 1)] if faces(tri, (k, z, p)))
        assert faces(tri, (k, reset.one(roles, "u"), own_tip))
        c_target, = (c for c in roles[f"receipt{j}"] if true_edges(tri, own_tip, c))
        c_source, = roles[f"receipt{j}"] - {c_target}
        pole_sectors, pole_tets = local_regions(tri, pole, disk)
        mid_sectors, mid_tets = local_regions(tri, z, disk)
        transfer = {}
        for cell in pole_tets.keys() & mid_tets.keys():
            first, = pole_tets[cell]
            second, = mid_tets[cell]
            assert transfer.setdefault(first, second) == second
        assert len(transfer) == len(set(transfer.values())) == 2
        assert mid_sectors[k] == {transfer[v] for v in pole_sectors[c_target]}
        assert mid_sectors[k].isdisjoint(transfer[v] for v in pole_sectors[c_source])
    return genus


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=2)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--clock", choices=("none", "even", "odd"), default="none")
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    data = construct(args.width, args.seed, args.clock)
    if args.recognise:
        assert data[0].isSphere()
    rank = check(*data)
    print(f"{len(data[3])} writes, {data[0].size()} tetrahedra before bisection, "
          f"{2*len(data[3])} degree-four diagonals, {len(data[5])} clock marks, red rank {rank}.")
