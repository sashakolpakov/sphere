"""Check the shared numerical tip and its linking with the missing three-edge cap."""

from functools import partial
from itertools import product

from verify_printed_pair_on_private_radial_pages import receipt_wings
from verify_zero_span_radial_pairs import (
    disk,
    images,
    link_data,
    local_move,
    material,
    sew_disks,
    stock,
    true_edges,
    use_page,
    write,
)


def notched_disk(state, site):
    faces, words, _ = disk(state, site, True, False)
    keep = [
        (face, word)
        for face, word in zip(faces, words)
        if set(word) not in ({"m", "tip", "a"}, {"m", "a", "b"})
    ]
    assert len(keep) == 9
    return tuple(zip(*keep))


def check_triangle(tri, names):
    link, inclusion, labels = link_data(tri, names["tip"])
    directions = {
        name: [d for d, end in labels.items() if end == names[name]]
        for name in ("a", "m", "v", "k")
    }
    assert len(directions["k"]) == 2

    def edges(x, y):
        return [
            e
            for e in link.edges()
            if {e.vertex(j).index() for j in (0, 1)} == {x, y}
        ]

    cycles = []
    for a, m, v in product(*(directions[key] for key in ("a", "m", "v"))):
        for am, mv, va in product(edges(a, m), edges(m, v), edges(v, a)):
            fence = {edge.index() for edge in (am, mv, va)}
            side, todo = {0}, [0]
            while todo:
                cell = link.triangle(todo.pop())
                for j in range(3):
                    other = cell.adjacentTriangle(j).index()
                    if cell.edge(j).index() not in fence and other not in side:
                        side.add(other)
                        todo.append(other)
            hits = [
                link.vertex(k).embedding(0).simplex().index() in side
                for k in directions["k"]
            ]
            assert sorted(hits) == [False, True]
            flag = mv.embedding(0)
            tet = tri.tetrahedron(inclusion.simpImage(flag.simplex().index()))
            vertices = inclusion.facetPerm(flag.simplex().index())
            face = tet.triangle(vertices[flag.face()])
            true_mv = face.edge(material(face).index(names["tip"]))
            direct = [
                f.edge(material(f).index(names["a"])).index()
                for f in tri.triangles()
                if set(material(f)) == {names[k] for k in ("m", "v", "a")}
            ]
            assert direct and true_mv.index() not in direct
            cycles.append(tuple(sorted((len(side), link.size() - len(side)))))
    assert cycles == [(13, 13)]


def shared_tip_stock():
    state = write(stock([f"x{i}" for i in range(22)]), "x21", 1, True)
    state = write(state, "x16", 2, True, include_abh=False)
    host, v = use_page(state, "x3")
    v["tip"] = v["tail_x16"]
    donor, w = use_page(stock(["D", "don", "E"], 3), "don")
    w["tip"] = w["tail"]
    first, second = notched_disk((host, v), "x3"), notched_disk((donor, w), "don")
    for sign in (-1, 1):
        joined = sew_disks((host, v), (donor, w), first, second, sign)
        flags = {i: [(i, range(4))] for i in range(host.size())}
        mapping = images(host, joined, flags)
        names = {
            key: next(iter(mapping[k])) for key, k in v.items() if len(mapping[k]) == 1
        }
        assert "tip" in names and "m" in names
        eligible = [
            e.index()
            for e in true_edges(joined, names["v"], names["tip"])
            if e.degree() == 2 and joined.has20(e)
        ]
        if not eligible:
            continue
        (edge,) = eligible
        names = local_move(joined, names, partial(joined.move20, joined.edge(edge)))
        assert joined.size() == 410 and joined.isSphere()
        assert receipt_wings(joined, names, {names["tip"]}) == {
            2: names["tip"],
            3: names["tip"],
        }
        assert len(true_edges(joined, names["k"], names["tip"])) == 2
        assert len(true_edges(joined, names["m"], names["v"])) == 2
        check_triangle(joined, names)
        return joined, names
    raise AssertionError("the two small tetrahedra were not joined")


if __name__ == "__main__":
    tri, _ = shared_tip_stock()
    print(f"{tri.size()} tetrahedra, two receipts at one tip, missing cap linked once mod 2")
