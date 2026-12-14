"""Follow two numerical receipt corners through a self-loop print and a crossing slit."""

from collections import defaultdict
from functools import partial

from verify_private_radial_pages import stock, use_page, write
from verify_repeated_radial_splices import (
    R,
    finddisk,
    fix_duplicate,
    images,
    link_data,
    recontract,
    splice,
)


def points(tet):
    return [tet.vertex(j).index() for j in range(4)]


def true_edges(tri, first, second):
    return [
        edge
        for edge in tri.edges()
        if {edge.vertex(j).index() for j in (0, 1)} == {first, second}
    ]


def transport(vertices, change):
    return {name: change[v] for name, v in vertices.items() if v in change}


def local_move(tri, vertices, operation):
    before = R.Triangulation3(tri)
    for tet in tri.tetrahedra():
        tet.setDescription(str(tet.index()))
    if not operation():
        return None
    flags = {
        int(t.description()): [(t.index(), range(4))]
        for t in tri.tetrahedra()
        if t.description()
    }
    change = images(before, tri, flags)
    for tet in tri.tetrahedra():
        if tet.description():
            tet.setDescription(before.tetrahedron(int(tet.description())).description())
    return transport(vertices, {v: next(iter(out)) for v, out in change.items()})


def native_repairs(tri, vertices, max_flips):
    result = fix_duplicate(tri, vertices["v"])
    if result is not None:
        tri, change, _ = result
        vertices = transport(vertices, change)

    def visit(tri, vertices, left):
        link, inclusion, material = link_data(tri, vertices["v"])
        assert len(set(material.values())) == len(material)
        faces = defaultdict(list)
        for edge in link.edges():
            flag = edge.embedding(0)
            i = flag.simplex().index()
            tet = tri.tetrahedron(inclusion.simpImage(i))
            face = tet.triangle(inclusion.facetPerm(i)[flag.face()]).index()
            ends = frozenset(material[edge.vertex(j).index()] for j in (0, 1))
            faces[ends].append(face)
        duplicates = [group for group in faces.values() if len(group) > 1]
        if duplicates and left:
            for face in duplicates[0]:
                other = R.Triangulation3(tri)
                next_vertices = local_move(
                    other, vertices, partial(other.pachner, other.triangle(face))
                )
                if next_vertices is not None:
                    yield from visit(other, next_vertices, left - 1)
        elif not duplicates:
            tri, change, _ = recontract(
                tri, vertices["v"], vertices["u"], vertices["m0"], vertices["m1"]
            )
            vertices = transport(vertices, change)
            vertices["m"] = vertices["m0"]
            yield tri, vertices

    yield from visit(tri, vertices, max_flips)


def opened(state, site, age, sign, *, include_abh=True):
    host = use_page(state, site)
    donor = use_page(stock(["D", "don", "E"], age), "don")
    donor[1]["tip"] = donor[1]["tail"]
    tri, vertices, _, _, _ = splice(
        host, donor, site, via_tip=True, search_bypass=False, bank_sign=sign, include_abh=include_abh
    )
    flags = {i: [(i, range(4))] for i in range(host[0].size())}
    old = images(host[0], tri, flags)
    tips = old[host[1]["tip"]]
    assert len(tips) == 2
    return tri, vertices, tips


def gate(state, site, via_tip):
    tri, vertices = use_page(state, site)
    try:
        return finddisk(tri, vertices, site, via_tip=via_tip)
    except ValueError:
        return None


def receipt_wings(tri, vertices, tips):
    fixed = {vertices[c] for c in "kta"}
    answer = {}
    for tet in tri.tetrahedra():
        word = points(tet)
        extras = set(word) - fixed
        if not fixed <= set(word) or len(extras) != 1 or not extras <= tips:
            continue
        tip = next(iter(extras))
        cap = tet.adjacentTetrahedron(word.index(tip))
        if cap.description().startswith("receipt-"):
            answer[int(cap.description()[8:])] = tip
    return answer


def main():
    state = stock([f"x{i}" for i in range(8)])
    state = write(state, "x6", 1, True)
    state = write(state, "x4", 2, True)
    state[1]["tip"] = state[1]["tail_x4"]
    tri, v, tips = opened(state, "x2", 3, 1)
    (small,) = [p for p in tips if tri.vertex(p).degree() == 2]
    (v["tip"],) = tips - {small}
    assert receipt_wings(tri, v, tips) == {2: v["tip"], 3: v["tip"]}
    v = local_move(tri, v, lambda: tri.move20(tri.vertex(small)))
    assert v is not None
    sites = ["x0", "x1", "x3", "x5", "x7"]
    tri, v = next(
        (mesh, names)
        for mesh, names in native_repairs(tri, v, 2)
        if all(gate((mesh, names), site, True) for site in sites)
    )
    assert not gate((tri, v), "x3", False)
    assert len(true_edges(tri, v["k"], v["tip"])) == 2

    pages = [
        face
        for face in tri.triangles()
        if {face.vertex(j).index() for j in range(3)} == {v[c] for c in ("k", "t", "tip")}
    ]
    assert len(pages) == 2
    args = []
    for face in pages:
        corner = next(j for j in range(3) if face.vertex(j).index() == v["tip"])
        args.extend([face, corner])
    assert args[0].edge(args[1]) == args[2].edge(args[3])
    before = R.Triangulation3(tri)
    first = tri.size()
    assert tri.move02(*args)
    flag_map = images(before, tri, {i: [(i, range(4))] for i in range(first)})
    v = transport(v, {j: next(iter(out)) for j, out in flag_map.items()})
    tet = tri.tetrahedron(first)
    corners = [j for j, x in enumerate(points(tet)) if x == v["tip"]]
    assert len(corners) == 2 and tet.edge(*corners).degree() == 2
    tet.setDescription("arch")
    assert len(true_edges(tri, v["k"], v["t"])) == 2

    tri, v, tips = opened((tri, v), "x3", 4, -1)
    assert {tri.tetrahedron(first).vertex(j).index() for j in corners} == tips
    receipts = receipt_wings(tri, v, tips)
    assert {receipts[2], receipts[3]} == tips
    remaining = [site for site in sites if site != "x3"]
    tri, v = next(
        (mesh, names)
        for mesh, names in native_repairs(tri, v, 1)
        if all(gate((mesh, names), site, False) for site in remaining)
    )
    (arch,) = [t for t in tri.tetrahedra() if t.description() == "arch"]
    ends = {arch.vertex(j).index() for j in corners}
    assert len(ends) == 2
    receipts = receipt_wings(tri, v, ends)
    assert {receipts[2], receipts[3]} == ends and receipts[4] in ends
    assert len(true_edges(tri, v["k"], v["t"])) == 2
    (clock,) = true_edges(tri, v["a"], v["h"])
    order = [
        int(t.simplex().description()[8:])
        for t in clock.embeddings()
        if t.simplex().description().startswith("receipt-")
    ]
    zero = order.index(0)
    order = order[zero + 1 :] + order[:zero]
    assert order in ([1, 2, 4, 3], [3, 4, 2, 1])
    assert tri.size() == 335 and tri.isClosed() and tri.isValid() and tri.isSphere()
    print("335 tetrahedra; slots 4 and 2 joined; four ordinary gates; two kt edges")


if __name__ == "__main__":
    main()
