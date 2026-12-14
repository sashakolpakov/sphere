"""Check the paired packet disks, their link sectors and the endpoint-disk attachment."""

from collections import Counter, defaultdict
from itertools import pairwise

from verify_dummy_ear_alignment import align, flip, print_midpoint
from verify_mirrored_clock_disks import sides
from verify_mirrored_ear_unlink import face_index, material
from verify_on_demand_guarded_ear_wedges import (
    R, activate, cycle, fill, front_slope, jobs, marked_spokes, private_site,
    routes, sphere_chart, subdivide, switch_private_arcs, true_edges,
)


def packet(slot, total):
    return tuple(f"q{(slot + k) % total}" for k in (-2, -1, 0, 1))


def build(order, spacing):
    total = 3 * len(order) * spacing
    rim = [f"q{i}" for i in range(total)]
    tri, names = sphere_chart(rim, [("H", a, b) for a, b in cycle(rim)])
    slots = range(0, total, spacing)
    for omit in (1, 2):
        for s in slots:
            g, d, e, f = packet(s, total)
            removed, left, right = (d, g, e) if omit == 1 else (e, g, f)
            names = flip(tri, names, ("m", "v", removed), (left, right))
            rim.remove(removed)

    schedule = [(spacing * a, spacing * b) for a, b in jobs(order)]
    for row, pair in enumerate(schedule):
        for slot in pair:
            g, _, e, f = packet(slot, total)
            left, tip, right = private_site(slot)
            names = flip(tri, names, ("v", g, f), ("m", e))
            rim.insert(rim.index(g) + 1, e)
            names = activate(tri, names, rim, slot, total, True)
            names = flip(tri, names, ("m", "v", "u"), (right, f))
            pos = rim.index(e)
            assert rim[pos + 1 : pos + 5] == [left, tip, right, "u"]
            rim.pop(pos + 4)
        tri, names = switch_private_arcs(tri, names, pair)
        front = front_slope(tri, names, rim, schedule, row, spacing=spacing)
        names, names_centre = fill(tri, names, front, True)
        names[f"C{row}"] = names_centre
        names[f"h{row}"] = names["middle"]
        rear = next(routes(tri, dict(names, t=names["v"]), ("middle", private_site(pair[0])[1])))
        names, rear_centre = fill(tri, names, rear, False)
        names[f"K{row}"] = rear_centre
        spokes = marked_spokes(tri, names, rim)
        assert len(set(spokes)) == len(spokes) - 1
        assert len({spokes[rim.index(private_site(s)[1])] for s in pair}) == 1

    tri, names = subdivide(tri, names, ("m", "v"), "front_mid")
    tri, names = subdivide(tri, names, ("front_mid", "v"), "rear_mid")
    for row, pair in enumerate(schedule):
        for s in pair:
            names = print_midpoint(tri, names, s, row, total)
    for row, pair in enumerate(schedule):
        for s in pair:
            names = align(tri, names, s, row)
    assert tri.isSphere()
    return tri, names, schedule, total


def disk_faces(tri, names, row, slot, total):
    g, _, e, f = (names[z] for z in packet(slot, total))
    left, tip, right = (names[z] for z in private_site(slot))
    u, h, k = (names[z] for z in ("u", f"h{row}", f"K{row}"))
    neighbours = {v.index() for edge in tri.edges() if k in material(edge)
                  for v in (edge.vertex(0), edge.vertex(1))}
    detours = neighbours - {k, h, tip, names["v"]}
    assert len(detours) == 2
    one = face_index(tri)
    outer = [
        (g, e, f), (u, e, f), (u, e, left), (u, right, f),
        (u, left, h), (u, right, h), (h, left, tip), (h, tip, right),
    ]
    core = [(a, b, q) for q in detours for a, b in ((h, tip), (k, h), (k, tip))]
    return {one(*word).index() for word in outer + core}, [g, e, left, tip, right, f]


def native_cells(tri, faces):
    return [
        (list(material(f)), [f.edge(j).index() for j in range(3)])
        for i in sorted(faces) for f in [tri.triangle(i)]
    ]


def normalize(cells):
    surface = R.Triangulation2()
    incidence = defaultdict(list)
    for i, (_, edges) in enumerate(cells):
        surface.newTriangle()
        for j, edge in enumerate(edges):
            incidence[edge].append((i, j))
    for flags in incidence.values():
        if len(flags) == 1:
            continue
        (i, j), (k, l) = flags
        old, new = cells[i][0], cells[k][0]
        permutation = [l if u == j else new.index(v) for u, v in enumerate(old)]
        surface.triangle(i).join(j, surface.triangle(k), R.Perm3(*permutation))
    assert surface.isValid() and surface.isConnected() and surface.isOrientable()
    projection = defaultdict(set)
    for i, (vertices, _) in enumerate(cells):
        for j, vertex in enumerate(vertices):
            projection[vertex].add(surface.triangle(i).vertex(j).index())
    return surface, projection, {edge for edge, hits in incidence.items() if len(hits) == 1}


def endpoint_disk(tri, rim, label):
    hub = ("hub", label)
    edges = [(true_edges(tri, a, b)[0]).index() for a, b in pairwise(rim)]
    edges.append(("chord", label))
    return [([hub, a, b], [edge, (hub, b), (hub, a)])
            for (a, b), edge in zip(cycle(rim), edges, strict=True)]


def components_at(tri, v, faces):
    return set.union(*sides(tri, v, faces).values())


def verify(order, spacing):
    tri, names, schedule, total = build(order, spacing)
    u, k = names["u"], names["k"]
    all_bands = set()
    for row, pair in enumerate(schedule):
        h, tip = names[f"h{row}"], names[private_site(pair[0])[1]]
        (left, rim_a), (right, rim_b) = [disk_faces(tri, names, row, slot, total) for slot in pair]
        hk = true_edges(tri, h, k)
        assert len(hk) == 2 and len(left) == len(right) == 14 and len(left & right) == 6
        core, projection, core_boundary = normalize(native_cells(tri, left & right))
        assert core.eulerChar() == 1 and core.countBoundaryComponents() == 1
        assert max(map(len, projection.values())) == 1
        assert core_boundary == {edge.index() for edge in true_edges(tri, h, tip)}
        assert len(core_boundary) == 2
        for fs, rim in ((left, rim_a), (right, rim_b)):
            surface, projection, boundary = normalize(native_cells(tri, fs))
            assert surface.eulerChar() == 1 and surface.countBoundaryComponents() == 1
            assert max(map(len, projection.values())) == 1
            assert all(len(true_edges(tri, a, b)) == 1 for a, b in cycle(rim))
            assert boundary == {true_edges(tri, a, b)[0].index() for a, b in cycle(rim)}
            shore = sides(tri, h, fs)
            assert shore[hk[0].index()].isdisjoint(shore[hk[1].index()])
        band = left ^ right
        cells = native_cells(tri, band)
        disk, projection, boundary = normalize(cells)
        assert disk.eulerChar() == 1 and disk.countBoundaryComponents() == 1 and len(boundary) == 12
        assert {v: len(ids) for v, ids in projection.items() if len(ids) > 1} == {tip: 2, u: 2}
        assert all(disk.vertex(i).isBoundary() for i in projection[tip])
        assert all(not disk.vertex(i).isBoundary() for i in projection[u])
        assert len(components_at(tri, tip, band)) == 1
        assert len(components_at(tri, u, band)) == 3
        shore = sides(tri, h, band)
        target = shore[hk[0].index()]
        assert len(target) == 1 and target == shore[hk[1].index()]
        (hc,) = true_edges(tri, h, names[f"C{row}"])
        assert target.isdisjoint(shore[hc.index()])
        assert all_bands.isdisjoint(band)
        all_bands.update(band)
        for s, rim in zip(pair, (rim_a, rim_b), strict=True):
            cells += endpoint_disk(tri, rim, s)
        annulus, projection, boundary = normalize(cells)
        assert annulus.eulerChar() == 0 and annulus.countBoundaryComponents() == 2
        assert all(c.countEdges() == 2 for c in annulus.boundaryComponents())
        assert {v for v, ids in projection.items() if len(ids) > 1} == {u}
        assert boundary == {("chord", s) for s in pair} | {
            true_edges(tri, rim[0], rim[-1])[0].index() for rim in (rim_a, rim_b)
        }
    assert len(components_at(tri, u, all_bands)) == 2 * len(schedule) + 1
    return tri.size(), len(schedule)


if __name__ == "__main__":
    for spacing in (3, 4):
        size, rows = verify([0, 2, 4, 1, 3], spacing)
        print(f"spacing={spacing} tetrahedra={size} disks={2 * rows} bands={rows} annuli={rows}")
