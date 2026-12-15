"""Check the two fillings of the private torus and their simultaneous substitutions."""

from verify_private_four_page_sphere import (
    R,
    at,
    cap,
    cap_pages,
    fold_bigon,
    stock,
    triangle_flag,
)
from verify_relative_frontiers_of_ghost_packets import mate


def torus_patch(tri, width, source, i, filling):
    first = tri.size()
    mark = cap_pages(tri, width, source, i, incoming_a=True)
    q, d, p = [at(tri, z) for z in ((0, 2), (0, 0), (first + 6, 3))]
    assert tri.vertex(p).linkEulerChar() == 0
    disk = [(first + 8, 1), (7 * i + 2, 1), (first + 9, 2), (first + 9, 0)]
    fold_bigon(tri, disk, q, p)
    q, d, p = [at(tri, z) for z in ((0, 2), (0, 0), (first + 6, 3))]
    if filling == "lambda":
        flags = [
            triangle_flag(tri.tetrahedron(first + j).triangle(0), (d, q, p))
            for j in (23, 13)
        ]
        shores = cap(tri, flags, require_sphere=False)
        q, d = at(tri, (0, 2)), at(tri, (0, 0))
        fold_bigon(tri, [(cell, 2) for cell, _ in shores], q, d)
    elif filling == "beta":
        flags = []
        for c, facet in ((first + 7, 0), (first + 21, 1), (first + 23, 2)):
            f = tri.tetrahedron(c).triangle(facet)
            others = [f.vertex(j).index() for j in range(3) if f.vertex(j).index() != p]
            flags.append(triangle_flag(f, (*others, p)))
        cap(tri, flags, require_sphere=False)
    else:
        raise ValueError(filling)
    return mark


def check_mark(tri, width, source, i, target, mark):
    a, b = 7 * i + 4, 7 * target + 5
    r, h, u = [
        at(tri, pt) for pt in ((source + 7, 2), (3 * width + a, 3), (3 * width, 0))
    ]
    edge = tri.tetrahedron(source + 7).edge(0, 2)
    assert {edge.vertex(j).index() for j in range(2)} == {h, r}
    tet = tri.tetrahedron(mark)
    (rc,) = [j for j in range(4) if tet.vertex(j).index() == r]
    (uc,) = [j for j in range(4) if tet.vertex(j).index() == u]
    assert any(tri.tetrahedron(mark + 1).edge(j) == tet.edge(rc, uc) for j in range(6))
    axis = tri.tetrahedron(3 * width).edge(0, 2)
    sites = [em.simplex().index() for em in axis.embeddings()]
    relevant = [z for z in sites if 3 * width <= z < 4 * width or z in (mark, mark + 1)]
    assert len(relevant) == width + 2
    start = relevant.index(mark)
    before = (3 * width + (b - 1) % width, 3 * width + b)
    for step in (1, -1):
        if relevant[(start + step) % len(relevant)] == mark + 1:
            ends = (
                relevant[(start - step) % len(relevant)],
                relevant[(start + 2 * step) % len(relevant)],
            )
            assert set(ends) == set(before)
            break
    else:
        raise AssertionError("the two stamp cells lost their donor sector")


def check_sphere_intersection(tri, source, width, mark):
    """Lift the material read loop to the double cover dual to the six-face sphere."""
    switched = {383, 688, 689, 694, 721, 724}
    parent = list(range(8 * tri.size()))

    def root(a):
        while a != parent[a]:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def lift(c, u, sheet):
        return root(8 * c + 2 * u + sheet)

    for tet in tri.tetrahedra():
        c = tet.index()
        for f in range(4):
            peer, perm = mate(tri, c, f)
            if (c, f) > (peer, perm[f]):
                continue
            cross = tet.triangle(f).index() in switched
            for u in range(4):
                if u != f:
                    for sheet in (0, 1):
                        parent[lift(c, u, sheet)] = lift(peer, perm[u], sheet ^ cross)

    r, h, u = [
        at(tri, pt) for pt in ((source + 7, 2), (3 * width + 4, 3), (3 * width, 0))
    ]
    stamp = tri.tetrahedron(mark)
    corners = {stamp.vertex(j).index(): j for j in range(4)}
    edges = [
        tri.tetrahedron(source + 7).edge(0, 2),
        tri.tetrahedron(3 * width + 4).edge(0, 3),
        stamp.edge(corners[u], corners[r]),
    ]
    current = lift(source + 7, 2, 0)
    for x, y, edge in zip((r, h, u), (h, u, r), edges, strict=True):
        em = edge.embedding(0)
        tet = em.simplex()
        a, b = em.vertices()[0], em.vertices()[1]
        if tet.vertex(a).index() != x:
            a, b = b, a
        assert tet.vertex(a).index() == x and tet.vertex(b).index() == y
        (sheet,) = [s for s in (0, 1) if lift(tet.index(), a, s) == current]
        current = lift(tet.index(), b, sheet)
    assert current == lift(source + 7, 2, 1) != lift(source + 7, 2, 0)


def native_template(filling):
    sample = [1, 4, 5, 3, 0, 2]
    stock_tri, n, offsets = stock(sample)
    tri = R.Triangulation3(stock_tri)
    mark = torus_patch(tri, n, offsets[0], 0, filling)
    check_mark(tri, n, offsets[0], 0, sample[0], mark)
    if filling == "lambda":
        check_sphere_intersection(tri, offsets[0], n, mark)
    changed = [
        (c, f)
        for c in range(stock_tri.size())
        for f in range(4)
        if mate(stock_tri, c, f) != mate(tri, c, f)
    ]
    group = tri.fundamentalGroup()
    group.simplify()
    assert (group.countGenerators(), group.countRelations()) == (
        (16 if filling == "lambda" else 15),
        0,
    )
    assert [v.linkEulerChar() for v in tri.vertices() if v.isIdeal()] == [-28]
    return stock_tri, tri, changed, mark


def translate(c, original_size, new_start, width, source, i, target):
    if c >= original_size:
        return new_start + (c - original_size)
    if c >= 168:
        assert 168 <= c < 196
        return source + c - 168
    row, slot = divmod(c, 42)
    for reference, destination, first, last in (
        (0, 7 * i, -1, 4),
        (12, 7 * target + 5, -1, 0),
    ):
        offset = (slot - reference + 1) % 42 - 1
        if first <= offset <= last:
            return row * width + (destination + offset) % width
    raise AssertionError((c, i))


def simultaneous(permutation, choices, templates):
    """Paste face pairings. Exterior mates of potentially adjacent jobs must be disjoint."""
    tri, width, sources = stock(permutation)
    end = tri.size()
    plans = []
    exposed = set()
    marks = {}
    for i, kind in enumerate(choices):
        stock_tri, native, altered, mark = templates[kind]
        old = stock_tri.size()
        address = (old, end, width, sources[i], i, permutation[i])
        flags = {(translate(c, *address), f) for c, f in altered}
        assert exposed.isdisjoint(flags)
        exposed.update(flags)
        plans.append((native, altered, address))
        marks[i] = translate(mark, *address)
        end += native.size() - old
    for c, f in exposed:
        if tri.tetrahedron(c).adjacentTetrahedron(f):
            tri.tetrahedron(c).unjoin(f)
    tri.newTetrahedra(end - tri.size())
    for native, altered, address in plans:
        additions = [(c, f) for c in range(address[0], native.size()) for f in range(4)]
        for c, f in altered + additions:
            tet = tri.tetrahedron(translate(c, *address))
            if tet.adjacentTetrahedron(f):
                continue
            peer, perm = mate(native, c, f)
            tet.join(f, tri.tetrahedron(translate(peer, *address)), perm)
    assert tri.isValid() and tri.isOrientable() and tri.isConnected()
    for i, mark in marks.items():
        check_mark(tri, width, sources[i], i, permutation[i], mark)
    return tri


def verify():
    templates = {kind: native_template(kind) for kind in ("lambda", "beta")}
    p = [(i + 4) % 8 for i in range(8)]
    for number, boundary, generators, relators in [
        (0, [], 8, 0),
        (1, [], 7, 0),
        (2, [0, 0], 8, 1),
        (4, [-2, -2], 8, 1),
    ]:
        tri = simultaneous(p, ["beta"] * number + ["lambda"] * (8 - number), templates)
        assert (
            sorted(v.linkEulerChar() for v in tri.vertices() if v.isIdeal()) == boundary
        )
        g = tri.fundamentalGroup()
        g.simplify()
        assert (g.countGenerators(), g.countRelations()) == (generators, relators)
        assert g.abelianisation().isFree(generators)
        print(
            number,
            "beta fillings",
            tri.size(),
            "tetrahedra",
            boundary,
            "link Euler characteristics",
        )


if __name__ == "__main__":
    verify()
