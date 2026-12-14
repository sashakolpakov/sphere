"""Read the two original slots across the private radial return with a second pillow."""

from collections import defaultdict
from functools import partial
from itertools import combinations

from verify_private_axis_radial_print import (
    R,
    face_flag,
    finddisk,
    fix_duplicate,
    images,
    ka_readings,
    local_move,
    material,
    native_repairs,
    opened,
    points,
    private_print,
    sew_disks,
    side,
    stock,
    triangles,
    true_edges,
    use_page,
    write,
)


def check_disk(tri, faces):
    """Reconstruct the surface from its actual ambient incidences."""
    surface = R.Triangulation2()
    facets = [surface.newTriangle() for _ in faces]
    visits = defaultdict(list)
    for i, fi in enumerate(faces):
        f = tri.triangle(fi)
        word = material(f)
        assert len(set(word)) == 3
        for k in range(3):
            visits[f.edge(k).index()].append((i, k, word))
    assert len(set(faces)) == len(faces)
    for pair in visits.values():
        if len(pair) == 1:
            continue
        (i, k, left), (j, h, right) = pair
        facets[i].join(
            k,
            facets[j],
            R.Perm3(*(h if q == k else right.index(left[q]) for q in range(3))),
        )
    vertex_map = defaultdict(set)
    for i, fi in enumerate(faces):
        for j, v in enumerate(material(tri.triangle(fi))):
            vertex_map[v].add(facets[i].vertex(j).index())
    assert all(len(slots) == 1 for slots in vertex_map.values())
    assert surface.countVertices() == len(vertex_map)
    assert surface.isValid() and surface.isConnected() and surface.isOrientable()
    assert surface.eulerChar() == 1 and surface.countBoundaryComponents() == 1


def connect_tip_directions(tri, v, disk):
    faces, words = disk
    flags = [face_flag(tri.triangle(i)) for i in faces]
    candidates = triangles(tri, {v["a"], v["b"], v["tip"]})
    for left, right in combinations(candidates, 2):
        if side(left, v["a"], v["b"]) != side(right, v["a"], v["b"]):
            continue
        result = R.Triangulation3(tri)
        first = result.size()
        ok = result.move02(
            result.triangle(left.index()),
            material(left).index(v["tip"]),
            result.triangle(right.index()),
            material(right).index(v["tip"]),
        )
        if not ok:
            continue
        moved = images(tri, result, {i: [(i, range(4))] for i in range(first)})
        assert all(len(values) == 1 for values in moved.values())
        names = {k: next(iter(moved[j])) for k, j in v.items()}
        new_faces = [result.tetrahedron(i).triangle(k).index() for i, k in flags]
        check_disk(result, new_faces)
        yield result, names, (new_faces, words), first


def corners(table, i, v):
    return [j for j in range(4) if table.tetrahedron(i).vertex(j).index() == v]


def replay():
    slots = [f"x{i}" for i in range(21)]
    state = write(stock(slots), "x20", 1, True)
    state = write(state, "x14", 2, True)
    state[1]["tip"] = state[1]["tail_x14"]
    raw, marks, tips = opened(state, "x3", 3, 1)
    (small,) = [r for r in tips if raw.vertex(r).degree() == 2]
    (marks["tip"],) = tips - {small}
    marks = local_move(raw, marks, partial(raw.move20, raw.vertex(small)))
    for table, host_marks in native_repairs(raw, marks, 2):
        try:
            finddisk(
                *use_page((table, host_marks), "x4"),
                "x4",
                via_tip=True,
                include_abh=False,
            )
        except ValueError:
            continue
        break
    fresh, donor_marks = stock(["D", "don", "E"], 4)
    donor_marks["tip"] = donor_marks["tail"]
    (fresh, donor_marks), donor_disk, donor_arch = private_print(
        (fresh, donor_marks), "don", donor=True, include_abh=False
    )
    check_disk(fresh, donor_disk[0])
    donor_ends = (
        corners(fresh, donor_arch, donor_marks["k"])[0],
        corners(fresh, donor_arch, donor_marks["dust"])[0],
    )
    (donor_tip,) = corners(fresh, donor_arch, donor_marks["tip"])
    fresh.tetrahedron(donor_arch).setDescription("donor pair")
    (table, host_marks), disk, host_arch = private_print(
        (table, host_marks), "x4", include_abh=False
    )
    host_ends = corners(table, host_arch, host_marks["k"])
    (host_tip,) = corners(table, host_arch, host_marks["tip"])
    table.tetrahedron(host_arch).setDescription("host pair")
    remaining = set(slots) - {"x20", "x14", "x3", "x4"}
    for host, v, host_disk, new in connect_tip_directions(table, host_marks, disk):
        ends = corners(host, new, v["tip"])
        assert len(ends) == 2
        host.tetrahedron(new).setDescription("tip pair")
        out = sew_disks((host, v), (fresh, donor_marks), host_disk, donor_disk, -1)
        change = images(host, out, {i: [(i, range(4))] for i in range(host.size())})
        marks = {k: next(iter(change[x])) for k, x in v.items() if len(change[x]) == 1}
        marks["m0"], marks["m1"] = sorted(change[v["m"]])
        old = next(t for t in out.tetrahedra() if t.description() == "receipt-0")
        (marks["k"],) = change[v["k"]].intersection(points(old))
        while correction := fix_duplicate(out, marks["v"]):
            out, change, _ = correction
            marks = {k: change[x] for k, x in marks.items()}
        for result, names in native_repairs(out, marks, 3):
            noted = {t.description(): t for t in result.tetrahedra() if t.description()}
            h, d, pair = [noted[k] for k in ("host pair", "donor pair", "tip pair")]
            actual = {pair.vertex(z).index() for z in ends}
            expected = {h.vertex(host_tip).index(), d.vertex(donor_tip).index()}
            if len(actual) != 2 or actual != expected:
                continue
            assert ka_readings(result, names["a"], h.edge(*host_ends)) == {3, 4}
            assert ka_readings(result, names["a"], d.edge(*donor_ends)) == {2}
            (rail,) = true_edges(result, names["k"], names["t"])
            receipts = [
                em.simplex().description()
                for em in rail.embeddings()
                if em.simplex().description().startswith("receipt-")
            ]
            origin = receipts.index("receipt-0")
            row = receipts[origin:] + receipts[:origin]
            assert row in (
                ["receipt-0", "receipt-1", "receipt-2", "receipt-3"],
                ["receipt-0", "receipt-3", "receipt-2", "receipt-1"],
            )
            for s in remaining:
                finddisk(*use_page((result, names), s), s, include_abh=False)
            assert result.isValid() and result.isClosed() and result.isSphere()
            return result.size(), len(remaining)
    raise AssertionError("the two printable directions did not separate")


if __name__ == "__main__":
    size, unused = replay()
    print(
        f"{size} tetrahedra; original slots 14 and 3 recovered; {unused} ordinary nine-face disks"
    )
