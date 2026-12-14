"""Check both archived tip receipts and the complementary two-face disk system."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import partial
from itertools import product

import verify_four_letter_guard_resets as reset
from verify_mirrored_ear_unlink import q, true_edges
from verify_printed_pair_on_private_radial_pages import local_move


def vertices(face, dimension):
    return tuple(face.vertex(i).index() for i in range(dimension + 1))


def guard_materials(tri, roles, guards):
    hub = reset.one(roles, "H")
    result = []
    for guard in guards:
        v, = (v for v in roles[guard] if true_edges(tri, hub, v))
        result.append(v)
    return result


def shave(tri, roles, guards, record):
    source, _, _, printed = record
    belt = set(guard_materials(tri, roles, guards))
    tips = roles[q(source + 1)]
    off, = roles[printed] - belt
    assert len(tips) == 2
    for j, v in enumerate([*sorted(tips), off]):
        roles[f"remove{j}"] = {v}
    changes = []
    for j in range(3):
        t, k, v = (reset.one(roles, z) for z in ("t", "k", f"remove{j}"))
        names = {"t": t, "k": k, "v": v}
        face_id, = reset.ears.incident_faces(tri, names, ("t", "k", "v"))
        face = tri.triangle(face_id)
        opposite = {em.simplex().vertex(em.face()).index() for em in face.embeddings()}
        assert len(opposite) == 2
        if opposite <= belt:
            changes.append(frozenset(guards[guard_materials(tri, roles, guards).index(u)] for u in opposite))
        carried = local_move(tri, {v: v for v in range(tri.countVertices())}, partial(tri.pachner, face))
        assert carried is not None
        for label, vs in roles.items():
            roles[label] = {carried[u] for u in vs}
        belt = {carried[u] for u in belt}
    assert set(changes) == {frozenset((q(x), q(x + 2))) for x in record[:2]}
    for j in range(3):
        del roles[f"remove{j}"]


def frontier_materials(tri, roles, letters, tip_on_frontier):
    if tip_on_frontier is None:
        return guard_materials(tri, roles, letters)
    return [reset.one(roles, z) if z == tip_on_frontier
            else guard_materials(tri, roles, [z])[0] for z in letters]


def archive(tri, roles, guards, records, epoch, *, frontier=None, tip_on_frontier=None):
    pole, k = (reset.one(roles, z) for z in ("t", "k"))
    link, inclusion, materials = reset.link_data(tri, pole)
    k_direction, = (v for v in link.vertices() if materials[v.index()] == k)
    active = {em.simplex().index() for em in k_direction.embeddings()}
    spent = {root for rec in records for root in rec[:2]}
    virgin = {
        frozenset(reset.one(roles, q(x + i)) for i in range(3))
        for x in range(0, 3 * len(guards) // 2, 3) if x not in spent
    }
    for f in link.triangles():
        if frozenset(materials[v] for v in vertices(f, 2)) in virgin:
            active.add(f.index())
    boundary = set()
    degrees = Counter()
    for e in link.edges():
        if sum(em.simplex().index() in active for em in e.embeddings()) != 1:
            continue
        degrees.update(vertices(e, 1))
        em = e.embedding(0)
        j = em.simplex().index()
        perm = inclusion.facetPerm(j)
        boundary.add((inclusion.simpImage(j), perm[em.edge()], perm[3]))
    belt = frontier_materials(tri, roles, guards if frontier is None else frontier, tip_on_frontier)
    assert len(degrees) == len(belt) and set(degrees.values()) == {2}
    assert {materials[u] for u in degrees} == set(belt)
    before = reset.R.Triangulation3(tri)
    reset.blowup(tri, pole, boundary)
    reset.transport(before, tri, roles)
    active_pole, = (v for v in roles["t"] if true_edges(tri, v, reset.one(roles, "k")))
    roles[f"archived{epoch}"] = roles["t"] - {active_pole}
    roles["t"] = {active_pole}
    assert len(roles[f"archived{epoch}"]) == 1


def cell_sets(tri, red):
    result = [set(red)]
    for d, layer in enumerate((tri.edges(), tri.triangles(), tri.tetrahedra()), 1):
        result.append({s.index() for s in layer if set(vertices(s, d)) <= red})
    return result


def base_edge(face, apex):
    edge, = (face.edge(j) for j in range(3) if apex not in vertices(face.edge(j), 1))
    return edge.index()


def cap_faces(tri, apex, belt):
    return {f.index(): base_edge(f, apex) for f in tri.triangles()
            if apex in vertices(f, 2) and set(vertices(f, 2)) - {apex} <= belt}


def check_complex(tri, roles, guards, records):
    ordered = guard_materials(tri, roles, guards)
    belt = set(ordered)
    assert len(belt) == len(guards)
    hub = reset.one(roles, "H")
    original = cap_faces(tri, hub, belt)
    guard_pairs = list(zip(ordered, ordered[1:] + ordered[:1]))
    old = {frozenset(vertices(tri.edge(e), 1)): e for e in original.values()}
    assert len(original) == len(guards) and set(old) == set(map(frozenset, guard_pairs))
    assert all(len(true_edges(tri, hub, g)) == 1 for g in belt)
    circle = set(old.values())
    red = belt | {hub}
    faces = set(original)
    edges = set(circle) | {true_edges(tri, hub, g)[0].index() for g in belt}
    disks = []
    for j, record in enumerate(records):
        previous = set(circle)
        epoch = reset.one(roles, f"archived{j}")
        cone = cap_faces(tri, epoch, belt)
        choices = []
        for root in record[:2]:
            a, b = (ordered[guards.index(q(root + d))] for d in (0, 2))
            old_edge = old[frozenset((a, b))]
            new, = (e.index() for e in true_edges(tri, a, b) if e.index() != old_edge)
            circle.remove(old_edge)
            circle.add(new)
            edges.add(new)
            chosen = {f for f, e in cone.items() if e in (old_edge, new)}
            assert len(chosen) == 2
            counts = Counter(tri.triangle(f).edge(k).index() for f in chosen for k in range(3))
            assert sorted(counts.values()) == [1, 1, 2, 2]
            assert {e for e, c in counts.items() if c == 1} == {old_edge, new}
            choices.append(chosen)
        assert len(cone) == len(guards) + 2 and set(cone.values()) == circle | previous
        spokes = [true_edges(tri, epoch, v) for v in ordered]
        assert all(len(es) == 1 for es in spokes)
        if j % 2:
            red.add(epoch)
            edges.update(es[0].index() for es in spokes)
            faces.update(cone)
        else:
            disks.append(choices)
    expected = [red, edges, faces, set()]
    assert cell_sets(tri, red) == expected
    return expected, disks


def collapses(tri, cells, disks):
    cells = [set(layer) for layer in cells]
    cells[2].update(f for disk in disks for f in disk)
    for f in cells[2]:
        cells[1].update(tri.triangle(f).edge(j).index() for j in range(3))
    for e in cells[1]:
        cells[0].update(vertices(tri.edge(e), 1))
    cofaces = [defaultdict(set) for _ in cells]
    boundary = {}
    for d, layer in enumerate(cells[1:3], 1):
        for v in layer:
            s = (tri.edge if d == 1 else tri.triangle)(v)
            bd = tuple(s.face(d - 1, j).index() for j in range(d + 1))
            assert len(set(bd)) == len(bd)
            boundary[d, v] = bd
            for u in bd:
                cofaces[d - 1][u].add(v)
    free = [(d, u) for d in (0, 1) for u in cells[d] if len(cofaces[d][u]) == 1]
    while free:
        d, u = free.pop()
        if u not in cells[d] or len(cofaces[d][u]) != 1:
            continue
        v, = cofaces[d][u]
        if cofaces[d + 1][v]:
            continue
        for dim, j in ((d, u), (d + 1, v)):
            cells[dim].remove(j)
            for a in boundary.get((dim, j), ()):
                cofaces[dim - 1][a].remove(j)
                if len(cofaces[dim - 1][a]) == 1:
                    free.append((dim - 1, a))
    assert [len(s) for s in cells] == [1, 0, 0, 0]


def check_receipts(tri, roles, sites, records):
    axis, = true_edges(tri, reset.one(roles, "v"), reset.one(roles, "u"))
    actual = [em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
    word = [q(i) for i in range(3 * sites)]
    for source, _, flank, printed in records:
        word.insert(word.index(flank) + (flank == q(source)), printed)
    assert len(actual) == len(word)
    start, direction = next(
        (s, d) for s in range(len(actual)) for d in (1, -1)
        if all(actual[(s + d * j) % len(actual)] in roles[z] for j, z in enumerate(word))
    )
    times = {reset.one(roles, f"archived{j}") for j in range(len(records))} | roles["t"]
    for j, record in enumerate(records):
        tips = {actual[(start + direction * word.index(q(x + 1))) % len(word)] for x in record[:2]}
        assert len(tips) == 2
        cones = roles[f"receipt{j}"]
        assert len(cones) == 2
        assert all(sum(bool(true_edges(tri, p, c)) for c in cones) == 1 for p in tips)
        for c in cones:
            assert sum(bool(true_edges(tri, p, c)) for p in tips) == 1
            assert {v for v in times if true_edges(tri, v, c)} == roles[f"archived{j}"]


def construct(width, seed):
    """Return the native table, material daughters, site count, guard names and writes."""
    sites, jobs = reset.independent_orders(width, seed)
    guards = [q(3 * site + d) for site in range(sites) for d in (0, 2)]
    tri, names, _ = reset.ears.chart(sites)
    roles = {k: {v} for k, v in names.items()}
    records = []
    for j, (source, target) in enumerate(jobs):
        hub = f"archived{j - 1}" if j else "H"
        tri, names, rec = reset.write(tri, roles, source, target, hub, j)
        reset.normalise(tri, roles, names, rec, hub, j)
        shave(tri, roles, guards, rec)
        records.append(rec)
        archive(tri, roles, guards, records, j)
    assert len(records) % 2 == 0 and tri.isValid() and tri.isClosed()
    assert tri.size() == 18 * sites + (83 + 2 * sites) * len(records)
    return tri, roles, sites, guards, records


def run(width, seed, recognise=False, all_choices=False):
    tri, roles, sites, guards, records = construct(width, seed)
    check_receipts(tri, roles, sites, records)
    cells, disks = check_complex(tri, roles, guards, records)
    selections = product(*disks) if all_choices else [[d[j % 2] for j, d in enumerate(disks)]]
    count = 0
    for selected in selections:
        collapses(tri, cells, selected)
        count += 1
    if recognise:
        assert tri.isSphere()
    print(f"{len(records)} writes, {tri.size()} tetrahedra, {2 * len(records)} archived tips, "
          f"{len(disks)} disjoint two-face disks, {count} checked disk systems.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=2)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--all-choices", action="store_true")
    parser.add_argument("--recognise", action="store_true")
    opts = parser.parse_args()
    run(opts.width, opts.seed, opts.recognise, opts.all_choices)
