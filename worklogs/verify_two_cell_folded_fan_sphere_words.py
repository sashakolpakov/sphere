"""Recover every letter of a folded-fan sphere word from an interleaved corner flag."""

from itertools import permutations, product
from random import Random

from regina import engine as R
from verify_pillow_slit_words import IDENTITY, from_key, key

FOLD = R.Perm4(0, 1, 3, 2)
# The two shell facets and two transverse facets have their own orders.
INTERLEAVINGS = tuple(p for p in permutations(IDENTITY)
                      if p.index(0) < p.index(1) and p.index(2) < p.index(3))


def circle(raws):
    tri = R.Triangulation3()
    centres, blanks = [], []
    for raw in raws:
        if raw:
            donor = from_key(raw)
            old = tri.size()
            tri.insertTriangulation(donor)
            first = tri.tetrahedron(old)
            second, g = first.adjacentTetrahedron(3), first.adjacentGluing(3)
            first.unjoin(3)
        b, l = tri.newTetrahedra(2)
        centres.append(b)
        blanks.append(l)
        if raw:
            b.join(2, first, FOLD)
            b.join(3, second, g)
        else:
            b.join(2, b, FOLD)
        l.join(2, l, FOLD)
        b.join(0, l, FOLD)
    for blank, centre in zip(blanks, centres[1:] + centres[:1], strict=True):
        blank.join(1, centre, FOLD)
    return tri, centres, blanks


def shell_facets_at_centre(tri, b, frame):
    """Choose the component seen through the facet named by the first root corner."""
    excluded = b.index()
    root = b.adjacentTetrahedron(frame[0]).index()
    seen = {root}
    queue = [root]
    for i in queue:
        tet = tri.tetrahedron(i)
        for f in range(4):
            j = tet.adjacentTetrahedron(f).index()
            if j != excluded and j not in seen:
                seen.add(j)
                queue.append(j)
    result = [f for f in range(4) if b.adjacentTetrahedron(f).index() in seen]
    assert len(result) == 2
    return result


def propagate(g, chart):
    # All edge-folded bridge maps are FOLD in the native parameter frames.
    return tuple(g[chart[FOLD[i]]] for i in range(4))


def read_donor(b, chart, tri):
    first, second = b.adjacentTetrahedron(chart[2]), b.adjacentTetrahedron(chart[3])
    p, q = b.adjacentGluing(chart[2]), b.adjacentGluing(chart[3])
    source = propagate(p, chart)
    target = tuple(q[a] for a in chart)
    cap = R.Perm4(*(target[source.index(i)] for i in range(4)))
    b.unjoin(chart[2])
    b.unjoin(chart[3])
    first.join(source[3], second, cap)
    return key(tri, first.index(), source)


def decode(tri, root, frame):
    tet = tri.tetrahedron(root)
    self_facets = [f for f in range(4) if tet.adjacentTetrahedron(f) == tet]
    if self_facets:
        assert len(self_facets) == 2
        shell = [f for f in range(4) if f not in self_facets]
        root_type = 'blank'
    else:
        shell = shell_facets_at_centre(tri, tet, frame)
        root_type = 'centre'
    chart = tuple(f for f in frame if f in shell) + tuple(f for f in frame if f not in shell)
    root_order = tuple(chart.index(f) for f in frame)
    if root_type == 'blank':
        across = tet.adjacentGluing(chart[1])
        tet, chart = tet.adjacentTetrahedron(chart[1]), propagate(across, chart)

    first = tet.index()
    letters = []
    while True:
        blank = tet.adjacentTetrahedron(chart[0])
        next_chart = propagate(tet.adjacentGluing(chart[0]), chart)
        letters.append(read_donor(tet, chart, tri))
        g = blank.adjacentGluing(next_chart[1])
        tet, chart = blank.adjacentTetrahedron(next_chart[1]), propagate(g, next_chart)
        if tet.index() == first:
            break
    return letters, root_type, root_order


def main():
    for k in range(1, 9):
        tri, centres, blanks = circle([None] * k)
        assert tri.isClosed() and tri.isValid() and tri.isSphere()
        assert tri.size() == 2 * k and tri.countVertices() == 2 * k + 1
        portals = [{c.vertex(i).index() for i in (0, 1, 3)} for c in centres]
        assert all(len(u) == 3 for u in portals)
        assert len(set.union(*portals)) == 2 * k + 1
        assert all(len(p & q) == 1 for i, p in enumerate(portals) for q in portals[i+1:])

    stock = {}
    for tri in (R.Example3.threeSphere(), R.Example3.bingsHouse(), R.Example3.sphere(),
                R.Example3.simplicialSphere()):
        for tet in tri.tetrahedra():
            for frame in permutations(IDENTITY):
                stock.setdefault(key(tri, tet.index(), frame), tri.countVertices())

    donors = list(stock)
    rng = Random(440)
    tests = [[raw] for raw in donors]
    for length in range(2, 8):
        for _ in range(12):
            tests.append([rng.choice(donors) for _ in range(length)])
    total = 0
    for inputs in tests:
        tri, centres, blanks = circle(inputs)
        assert tri.isValid() and tri.isClosed() and tri.isSphere()
        assert tri.size() == sum(2 + len(r) // 4 for r in inputs)
        assert tri.countVertices() == 1 + sum(stock[raw] - 1 for raw in inputs)
        for kind, root, orders in (('blank', blanks[-1].index(), INTERLEAVINGS),
                                   ('centre', centres[0].index(),
                                    [p for p in INTERLEAVINGS if p[0] == 0])):
            for frame in orders:
                t = R.Triangulation3(tri)
                iso = t.randomiseLabelling(False)
                r = iso.simpImage(root)
                p = iso.facetPerm(root)
                recovered = decode(t, r, tuple(p[f] for f in frame))
                assert recovered == (inputs, kind, frame)
                total += 1
    print(f"Eight native kernel topologies and incidence trees; {len(donors)} donor flags; "
          f"{total} exact flagged sphere-word round trips.")


if __name__ == "__main__":
    main()
