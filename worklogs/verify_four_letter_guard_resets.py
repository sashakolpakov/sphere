"""Replay the four folds and check the spatial guard disk using true incidences."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import product

import verify_split_guard_ear_sequence as ears
from verify_folding_an_embedded_bigon import fold_bigon
from verify_mirrored_ear_unlink import q, true_edges
from verify_printed_rose_exterior_disks import independent_orders, template_disk
from verify_repeated_radial_splices import R, blowup, images, link_data


def one(roles, key):
    value, = roles[key]
    return value


def transport(before, after, roles):
    unchanged = {i: [(i, range(4))] for i in range(before.size())}
    children = images(before, after, unchanged)
    for key, values in roles.items():
        roles[key] = set().union(*(children[v] for v in values))


def fold(tri, roles, faces, pole, tip):
    before = R.Triangulation3(tri)
    base = tri.size()
    fold_bigon(tri, [f.index() for f in faces], pole, tip)
    transport(before, tri, roles)
    return {tri.tetrahedron(base + j * (len(faces) + 2)).vertex(3).index() for j in (0, 1)}


def guard_circle(tri, roles, guards):
    link, inclusion, material = link_data(tri, one(roles, "t"))
    directions = defaultdict(list)
    for edge in link.edges():
        u, v = (edge.vertex(j).index() for j in (0, 1))
        directions[material[u], material[v]].append((u, v, edge))
        directions[material[v], material[u]].append((v, u, edge))
    choices = [
        [arc for u in roles[a] for v in roles[b] for arc in directions[u, v]]
        for a, b in zip(guards, guards[1:] + guards[:1])
    ]
    circle, = (
        arcs for arcs in product(*choices)
        if all(a[1] == b[0] for a, b in zip(arcs, arcs[1:] + arcs[:1]))
        and len({a[0] for a in arcs}) == len(arcs)
    )
    return inclusion, circle, [material[a] for a, _, _ in circle]


def check_disk(tri, roles, rim):
    hub = one(roles, "H")
    red = set(rim) | {hub}
    assert len(red) == len(rim) + 1
    consecutive = list(zip(rim, rim[1:] + rim[:1]))
    expected_edges = consecutive + [(hub, v) for v in rim]
    for dimension, cells, expected in [
        (1, tri.edges(), expected_edges),
        (2, tri.triangles(), [(hub, a, b) for a, b in consecutive]),
        (3, tri.tetrahedra(), []),
    ]:
        materials = [tuple(sorted(c.vertex(j).index() for j in range(dimension + 1))) for c in cells]
        assert Counter(v for v in materials if set(v) <= red) == Counter(tuple(sorted(v)) for v in expected)


def archive(tri, roles, guards, epoch):
    inclusion, circle, _ = guard_circle(tri, roles, guards)
    boundary = set()
    for _, _, edge in circle:
        emb = edge.embedding(0)
        j = emb.simplex().index()
        perm = inclusion.facetPerm(j)
        boundary.add((inclusion.simpImage(j), perm[emb.edge()], perm[3]))
    before = R.Triangulation3(tri)
    blowup(tri, one(roles, "t"), boundary)
    transport(before, tri, roles)
    active, = (v for v in roles["t"] if true_edges(tri, v, one(roles, "k")))
    roles[f"archived{epoch}"] = roles["t"] - {active}
    roles["t"] = {active}
    assert len(roles[f"archived{epoch}"]) == 1


def write(tri, roles, source, target, hub, epoch):
    # The primitive ear moves transport single vertices. Give every live daughter
    # its own temporary name while they transport the whole set of old materials.
    tracked = {f"tracked{v}": v for v in set.union(*roles.values())}
    names = {key: min(values) for key, values in roles.items()}
    names.update(tracked)
    names["H"] = one(roles, hub)
    names["m"], = (v for v in roles["m"] if true_edges(tri, v, one(roles, "v")))
    for root in (source, target):
        names = ears.prepare_ear(tri, names, tuple(q(root + j) for j in range(3)))
    tri, names = ears.switch_ears(tri, names, q(source + 1), q(target + 1))
    front = next(ears.routes_with_pole(tri, names, "m", ("middle", q(source + 1))))
    names, _ = ears.fill(tri, names, front, direct=False)
    tri, names, _, flank, printed, length = ears.choose_row(
        tri, names, [(source, target)], 0, set(), {}, False
    )
    assert length == 4
    for key, values in roles.items():
        roles[key] = {names[f"tracked{v}"] for v in values}
    roles[f"centre{epoch}"] = {names["time0"]}
    names["h0"] = names["middle"]
    return tri, names, (source, target, flank, printed)


def normalise(tri, roles, names, record, hub, epoch):
    source, target, _, _ = record
    pole, centre = names["t"], names["time0"]
    axis = true_edges(tri, pole, centre)[0]
    letters = [em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
    source_guard, = (q(j) for j in (source, source + 2) if names[q(j)] in letters)
    target_guard, = (q(j) for j in (target, target + 2) if names[q(j)] in letters)
    assert set(letters) == {names["middle"], names[hub], names[source_guard], names[target_guard]}
    disk = template_disk(tri, names, [record], 0, {pole, centre})[0]
    assert len(disk) == 10
    roles[f"receipt{epoch}"] = fold(tri, roles, disk, pole, centre)
    for guard in (hub, source_guard, target_guard):
        pole = one(roles, "t")
        disks = []
        for v in roles[guard]:
            for z in roles[f"centre{epoch}"]:
                labels = {"t": pole, "r": v, "z": z}
                faces = [tri.triangle(j) for j in ears.incident_faces(tri, labels, ("t", "r", "z"))]
                if len(faces) != 2:
                    continue
                multiplicity = Counter(f.edge(j).index() for f in faces for j in range(3))
                rim = [tri.edge(j) for j, amount in multiplicity.items() if amount == 1]
                if len(rim) == 2 and all({e.vertex(i).index() for i in (0, 1)} == {pole, v} for e in rim):
                    disks.append((faces, v))
        (faces, v), = disks
        fold(tri, roles, faces, pole, v)


def run(width, seed, recognise):
    sites, jobs = independent_orders(width, seed)
    guards = [q(3 * site + d) for site in range(sites) for d in (0, 2)]
    tri, names, _ = ears.chart(sites)
    roles = {key: {v} for key, v in names.items()}
    records = []
    for epoch, (source, target) in enumerate(jobs):
        if epoch:
            archive(tri, roles, guards, epoch - 1)
        hub = f"archived{epoch - 1}" if epoch else "H"
        tri, names, record = write(tri, roles, source, target, hub, epoch)
        normalise(tri, roles, names, record, hub, epoch)
        records.append(record)
        _, _, guard_materials = guard_circle(tri, roles, guards)
        check_disk(tri, roles, guard_materials)
        assert tri.size() == 18 * sites + 80 * (epoch + 1) + 2 * sites * epoch
    numerical, = true_edges(tri, one(roles, "v"), one(roles, "u"))
    positions = [em.simplex().vertex(em.vertices()[2]).index() for em in numerical.embeddings()]
    for epoch, (source, target, _, _) in enumerate(records):
        tips = roles[q(source + 1)]
        assert tips == roles[q(target + 1)] and len(tips) == 2
        cones = roles[f"receipt{epoch}"]
        assert len(cones) == 2 and all(positions.count(v) == 1 for v in tips)
        assert all(sum(bool(true_edges(tri, c, v)) for c in cones) == 1 for v in tips)
        assert all(sum(bool(true_edges(tri, c, v)) for v in tips) == 1 for c in cones)
        for c in cones:
            assert true_edges(tri, c, one(roles, "t"))
            assert all(not true_edges(tri, c, one(roles, f"archived{j}")) for j in range(len(records) - 1))
    assert tri.isValid() and tri.isClosed()
    if recognise:
        assert tri.isSphere()
    print(f"{len(records)} writes, {tri.size()} tetrahedra, {len(guards)} guard edges; "
          f"all {2 * len(records)} receipt cones meet the final active pole.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=2)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    run(args.width, args.seed, args.recognise)
