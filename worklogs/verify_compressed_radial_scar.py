"""Reopen a compressed radial interval and drill its companion loop."""

from functools import partial

from verify_linking_at_a_notched_radial_pair import notched_disk
from verify_printed_pair_on_private_radial_pages import receipt_wings
from verify_repeated_radial_splices import bisect_map
from verify_zero_span_radial_pairs import (
    R,
    disk,
    images,
    local_move,
    native_repairs,
    points,
    sew_disks,
    stock,
    true_edges,
    use_page,
    write,
)


def rotation(edge):
    return [
        emb.simplex().vertex(emb.vertices()[2]).index() for emb in edge.embeddings()
    ]


def four_four(state, edge, desired):
    tri, names = state
    x, y = (names[n] for n in desired)
    count = len(true_edges(tri, x, y))
    for axis in (0, 1):
        out = R.Triangulation3(tri)
        fresh = local_move(
            out, names, partial(out.move44, out.edge(edge.index()), axis)
        )
        if fresh and len(true_edges(out, *(fresh[n] for n in desired))) == count + 1:
            return out, fresh
    raise AssertionError("no requested alternative diagonal")


def compress(state, site):
    tri, names = state
    (edge,) = true_edges(tri, names["v"], names[site])
    assert edge.degree() == 4
    rim = set(rotation(edge)) - {names["m"], names["u"]}
    assert len(rim) == 2
    neighbours = [next(n for n, val in names.items() if val == x) for x in rim]
    return four_four(state, edge, neighbours)


def repaired_fixture():
    state = write(stock([f"x{i}" for i in range(22)]), "x21", 1, True)
    state = write(state, "x16", 2, True, include_abh=False)
    for i in range(5, 15):
        state = compress(state, f"x{i}")
    host, names = use_page(state, "x3")
    names["tip"] = names["tail_x16"]
    guest, guest_names = use_page(stock(["D", "don", "E"], 3), "don")
    guest_names["tip"] = guest_names["tail"]
    joined = sew_disks(
        (host, names),
        (guest, guest_names),
        notched_disk((host, names), "x3"),
        notched_disk((guest, guest_names), "don"),
        1,
    )
    change = images(host, joined, {i: [(i, range(4))] for i in range(host.size())})
    names = {n: next(iter(change[x])) for n, x in names.items() if len(change[x]) == 1}
    (ear,) = (
        e for e in true_edges(joined, names["v"], names["tip"]) if joined.has20(e)
    )
    names = local_move(joined, names, lambda: joined.move20(ear))
    choices = sorted(
        true_edges(joined, names["v"], names["m"]), key=lambda e: e.degree()
    )
    assert [e.degree() for e in choices] == [7, 26]
    divided, change, mid = bisect_map(joined, choices[0])
    names = {n: change[x] for n, x in names.items()}
    names["m0"], names["m1"] = names["m"], mid
    out, names = next(native_repairs(divided, names, 4))
    assert out.isSphere() and out.size() == 423
    assert receipt_wings(out, names, {names["tip"]}) == {
        2: names["tip"],
        3: names["tip"],
    }
    return out, names


def verify():
    out, names = repaired_fixture()
    (loop,) = true_edges(out, names["m"], names["m"])
    assert loop.degree() == 7
    drilled = R.Triangulation3(out)
    drilled.pinchEdge(drilled.edge(loop.index()))
    drilled.simplify()
    assert drilled.isSolidTorus()

    (mouth,) = true_edges(out, names["x4"], names["x15"])
    assert sorted(rotation(mouth)) == sorted(
        names[n] for n in ("m", "m", "v", "u", "x14")
    )
    for outer in ("v", "x14"):
        base = {names[n] for n in ("x4", "x15", "m", outer)}
        (cell,) = (
            e.simplex() for e in mouth.embeddings() if set(points(e.simplex())) == base
        )
        face = cell.triangle(points(cell).index(names[outer])).index()
        mesh = R.Triangulation3(out)
        fresh = local_move(mesh, names, partial(mesh.pachner, mesh.triangle(face)))
        assert fresh is not None
        (exposed,) = true_edges(mesh, fresh["x4"], fresh["x15"])
        assert sorted(rotation(exposed)) == sorted(
            fresh[n] for n in ("m", "v", "u", "x14")
        )
        vm = true_edges(mesh, fresh["v"], fresh["m"])
        if outer == "v":
            assert len(vm) == 2 and min(e.degree() for e in vm) == 3
        else:
            assert len(vm) == 1
            opened, final = four_four((mesh, fresh), exposed, ("v", "x14"))
            assert opened.isSphere() and opened.size() == out.size() + 1
            (child,) = true_edges(opened, final["x4"], final["x14"])
            assert sorted(rotation(child)) == sorted(
                final[n] for n in ("u", "v", "m", "m", "x13")
            )
            assert disk((opened, final), "x17", False, False)
            assert not disk((opened, final), "x14", False, False)
            assert receipt_wings(opened, final, {final["tip"]}) == {
                2: final["tip"],
                3: final["tip"],
            }


if __name__ == "__main__":
    verify()
    print("423 tetrahedra, unknotted degree-seven loop, both pentagon moves verified")
