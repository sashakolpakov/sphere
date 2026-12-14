"""Preserve matched rim vertices through simplification by putting them on distinct sphere boundaries."""

from argparse import ArgumentParser
from collections import defaultdict

from verify_compressed_radial_scar import rotation
from verify_crossing_ear_matchings import construct, factorial_jobs
from verify_repeated_radial_splices import R


def normalise(word):
    classes = {}
    return tuple(classes.setdefault(v, len(classes)) for v in word)


def find_root(tri, expected):
    n = len(expected)
    target = normalise(expected)
    for edge in tri.edges():
        if edge.degree() != n:
            continue
        rim = rotation(edge)
        for i, emb in enumerate(edge.embeddings()):
            p = emb.vertices()
            for step, start, corner in ((1, i, p[2]), (-1, i + 1, p[3])):
                word = [rim[(start + step * k) % n] for k in range(n)]
                if normalise(word) == target:
                    flag = (p[0], p[1], corner)
                    return edge, emb.simplex().index(), flag, set(word[1::3])
    raise AssertionError("No flag reads the prescribed matching")


def read(tet, flag):
    u, v, corner = flag
    edge = tet.edge(u, v)
    rim = rotation(edge)
    for i, emb in enumerate(edge.embeddings()):
        if emb.simplex() == tet and {emb.vertices()[0], emb.vertices()[1]} == {u, v}:
            step, start = (1, i) if emb.vertices()[2] == corner else (-1, i + 1)
            return [rim[(start + step * k) % len(rim)] for k in range(len(rim))]
    raise AssertionError("The locked tetrahedron disappeared from its edge link")


def perforated_cell(corner):
    """Three stellar moves followed by deletion of the child at the indicated original corner."""
    current = (0, 1, 2, 3)
    cells = [current]
    for private, omit in zip((4, 5, 6), sorted(set(current) - {corner})):
        cells.remove(current)
        children = [
            tuple(private if z == old else z for z in current) for old in current
        ]
        cells.extend(children)
        current = children[current.index(omit)]
    cells.remove(current)
    return cells


def puncture(tri, sites, axis, head):
    locked = {emb.simplex().index() for emb in axis.embeddings()}
    choices, missing = {}, set(sites)
    for tet in tri.tetrahedra():
        if tet.index() in locked:
            continue
        corners = [i for i in range(4) if tet.vertex(i).index() in sites]
        if len(corners) == 1:
            j = corners[0]
            site = tet.vertex(j).index()
            if site in missing:
                choices[tet.index()] = j
                missing.remove(site)
    assert not missing

    out = R.Triangulation3()
    exterior = {}
    for old in tri.tetrahedra():
        n = old.index()
        cells = perforated_cell(choices[n]) if n in choices else [(0, 1, 2, 3)]
        sides = defaultdict(list)
        for word in cells:
            tet = out.newTetrahedron()
            if n in locked:
                tet.lock()
            if n == head:
                tet.setDescription("root")
            for j in range(4):
                sides[frozenset(word[:j] + word[j + 1 :])].append((tet, j, word))
        for side, rows in sides.items():
            if len(rows) == 2:
                (a, i, left), (b, j, right) = rows
                a.join(
                    i,
                    b,
                    R.Perm4(
                        *(j if k == i else right.index(z) for k, z in enumerate(left))
                    ),
                )
            elif max(side) < 4:
                (omitted,) = set(range(4)) - side
                exterior[n, omitted] = rows[0]
    for (n, facet), (tet, i, left) in exterior.items():
        if tet.adjacentTetrahedron(i) is None:
            old = tri.tetrahedron(n)
            p = old.adjacentGluing(facet)
            b, j, right = exterior[old.adjacentTetrahedron(facet).index(), p[facet]]
            tet.join(
                i,
                b,
                R.Perm4(
                    *(j if k == i else right.index(p[z]) for k, z in enumerate(left))
                ),
            )
    assert out.size() == tri.size() + 8 * len(sites)
    return out


def verify(width, seed):
    jobs = factorial_jobs(width, seed)
    tri, _ = construct(4 * width, jobs, False)
    expected = list(range(12 * width))
    for i, j in jobs:
        expected[3 * i + 1] = expected[3 * j + 1]
    edge, head, flag, sites = find_root(tri, expected)
    punctured = puncture(tri, sites, edge, head)
    initial = punctured.size()
    target = normalise(expected[1::3])

    def check(boundary):
        (root,) = [t for t in punctured.tetrahedra() if t.description() == "root"]
        rim = read(root, flag)
        assert len(rim) == len(expected) and normalise(rim[1::3]) == target
        assert punctured.isValid()
        if boundary:
            components = list(punctured.boundaryComponents())
            assert len(components) == len(sites) and all(
                c.eulerChar() == 2 for c in components
            )
            labels = [
                punctured.vertex(v).boundaryComponent().index() for v in rim[1::3]
            ]
            assert normalise(labels) == target

    check(True)
    R.RandomEngine.reseedWithDefault()
    punctured.simplify()
    check(True)
    small = punctured.size()
    faces = sum(c.countTriangles() for c in punctured.boundaryComponents())
    assert punctured.makeIdeal()
    assert punctured.size() == small + faces and punctured.isClosed()
    check(False)
    punctured.unlockAll()
    compact = R.Triangulation3(punctured)
    compact.simplify()
    assert compact.isSphere()
    return tri.size(), initial, small, punctured.size()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int, nargs="?", default=6)
    parser.add_argument("--seed", type=int, default=13)
    args = parser.parse_args()
    if args.width < 1:
        parser.error("width must be positive")
    raw, holes, compact, capped = verify(args.width, args.seed)
    print(
        f"Original {raw}, punctured {holes}, simplified {compact}, capped sphere {capped}"
    )
