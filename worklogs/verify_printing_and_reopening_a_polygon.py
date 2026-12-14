"""Check a printed numerical edge and the cost of exposing a pivot under arbitrary sectors."""

from collections import defaultdict
from functools import partial

from verify_compressed_radial_scar import compress, rotation
from verify_repeated_radial_splices import R, cycle, glue, images, link_data
from verify_zero_span_radial_pairs import (
    local_move,
    material,
    points,
    stock,
    true_edges,
)


def join_circles(first, second):
    tri = R.Triangulation3()
    cells, sides = {}, defaultdict(list)
    for a in cycle(first):
        for b in cycle(second):
            word = a + b
            i = tri.newTetrahedron().index()
            cells[i] = (0, word)
            for j in range(4):
                sides[frozenset(word[:j] + word[j + 1 :])].append((i, j))
    for left, right in sides.values():
        glue(tri, cells, left, right)
    names = {
        v: tri.tetrahedron(i).vertex(j).index()
        for i, (_, word) in cells.items()
        for j, v in enumerate(word)
    }
    assert tri.isSphere()
    return tri, names


def incident_face(tri, names, four, opposite):
    ids = {names[n] for n in four}
    (tet,) = [t for t in tri.tetrahedra() if set(points(t)) == ids]
    return tet.triangle(points(tet).index(names[opposite]))


def canonical(word):
    return min(tuple(w[i:] + w[:i]) for w in (word, word[::-1]) for i in range(len(w)))


def check_print():
    tri, names = stock([f"x{i}" for i in range(14)])
    for j in (3, 4, 5, 7, 8, 9):
        tri, names = compress((tri, names), f"x{j}")
    link, _, _ = link_data(tri, names["u"])
    before = link.isoSig()
    result = R.Triangulation3(tri)
    faces = [
        incident_face(result, names, ("u", "v", "x6", k), "u") for k in ("x2", "x10")
    ]
    corners = [material(f).index(names[k]) for f, k in zip(faces, ("x2", "x10"))]
    assert faces[0].edge(corners[0]) == faces[1].edge(corners[1])
    assert result.move02(faces[0], corners[0], faces[1], corners[1])
    table = images(tri, result, {i: [(i, range(4))] for i in range(tri.size())})
    names = {n: next(iter(table[j])) for n, j in names.items()}
    new_link, _, _ = link_data(result, names["u"])
    assert result.isSphere() and result.size() == tri.size() + 2
    assert new_link.isoSig() == before
    (printed,) = true_edges(result, names["x2"], names["x10"])
    assert printed.degree() == 2
    assert all(names["u"] not in points(em.simplex()) for em in printed.embeddings())
    assert all(
        true_edges(result, names[f"x{i}"], names[f"x{i + 1}"]) for i in range(13)
    )


def check_expansion(h):
    extra = [f"z{i}" for i in range(h)]
    tri, names = join_circles(("x", "y", "t"), ("u", "v", *extra, "p", "k"))
    initial = tri.size()
    for a in ("x", "y"):
        (edge,) = true_edges(tri, names[a], names["p"])
        before = rotation(edge)
        assert len(before) == 4
    for face in (("k", "p"), ("u", "v")):
        pivot, other = face
        f = incident_face(tri, names, ("x", "y", pivot, other), other)
        names = local_move(tri, names, partial(tri.pachner, f))
        assert names is not None
    assert tri.isSphere() and tri.size() == initial + 2
    (old,) = true_edges(tri, names["x"], names["y"])
    assert canonical(rotation(old)) == canonical([names[n] for n in ("v", *extra, "p")])
    for side, opposite in (("x", "y"), ("y", "x")):
        (edge,) = true_edges(tri, names[side], names["p"])
        assert canonical(rotation(edge)) == canonical(
            [names[n] for n in ("k", "u", "v", opposite, extra[-1], "t")]
        )
    for n in ("x", "y"):
        assert incident_face(tri, names, ("u", "p", n, "v"), "u")
        assert incident_face(tri, names, ("u", "p", n, "k"), "u")


if __name__ == "__main__":
    check_print()
    for h in (1, 2, 8, 32):
        check_expansion(h)
    print("The printed edge and the +2 expansion at 1, 2, 8 and 32 extra sectors pass.")
