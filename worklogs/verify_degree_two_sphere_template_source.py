"""Check native double subdivisions, marked weights, and their inverse."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from verify_binary_sphere_template_catalogue import Triangulation3, has_four_connected_dual


def subdivide_two_edge(tri, edge):
    # Stellar subdivision is 1→4 in one incident tetrahedron, then 3→2 on
    # the original edge. Its other original tetrahedron survives the first
    # move and supplies a stable handle on the edge even when both ends agree.
    a, b = edge.embeddings()
    donor, other, reference = a.simplex(), b.simplex(), b.face()
    assert donor != other and tri.pachner(donor)
    old_edge = other.edge(reference)
    assert old_edge.degree() == 3 and tri.pachner(old_edge)
    assert has_four_connected_dual(tri)


def endpoints(edge):
    return [edge.vertex(i) for i in range(2)]


def make_patches(old, selected):
    tri = Triangulation3(old)
    anchors = []
    for edge_index in selected:
        reference = tri.edge(edge_index).embedding(0)
        anchors.append((reference.simplex(), reference.face()))
    for cell, reference in anchors:
        subdivide_two_edge(tri, cell.edge(reference))
        p = max(tri.vertices(), key=lambda v: v.degree())
        # The sole unfinished patch has two longitudinal edges from its new
        # midpoint to p. The earlier, finished patches have only one per tip.
        segments = [e for e in tri.edges() if e.degree() == 2 and p in endpoints(e)
                    and e.vertex(0) != e.vertex(1)]
        neighbours = Counter(v.index() for e in segments for v in endpoints(e) if v != p)
        midpoint, = (i for i, freq in neighbours.items() if freq == 2)
        chosen = next(e for e in segments if tri.vertex(midpoint) in endpoints(e))
        subdivide_two_edge(tri, chosen)
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    assert tri.size() == old.size() + 4 * len(selected)
    assert tri.countVertices() == 2 * len(selected) + 1
    p = max(tri.vertices(), key=lambda v: v.degree())
    assert p.degree() == 4 * old.size() + 8 * len(selected)
    assert all(v.degree() == 4 for v in tri.vertices() if v != p)
    pairs = []
    for e in tri.edges():
        a, b = endpoints(e)
        if a == b or p in (a, b):
            continue
        assert e.degree() == 2
        faces = [f.index() for f in tri.triangles()
                 if {f.vertex(i).index() for i in range(3)} == {p.index(), a.index(), b.index()}]
        assert len(faces) == 2
        pairs.append(faces)
    assert len(pairs) == len(selected)

    restored = Triangulation3(tri)
    while restored.countVertices() > 1:
        segment = next(e for e in restored.edges() if e.degree() == 2 and e.vertex(0) != e.vertex(1))
        assert restored.collapseEdge(segment)
    assert restored.isoSig() == old.isoSig()
    return tri, pairs


def image_of_faces(source, faces, iso, canonical):
    images = []
    for f in faces:
        emb = source.triangle(f).embedding(0)
        i = emb.simplex().index()
        cell = canonical.tetrahedron(iso.simpImage(i))
        images.append(cell.triangle(iso.facetPerm(i)[emb.face()]).index())
    return tuple(sorted(images))


def check():
    seeds = ('dLQbcccaacj', 'dLQbcccaacr', 'dLQbcccaigs', 'eLPkbcdddacbgr',
             'fLLQcbcdeeeabbiii', 'fLLQcbeddeeaaccla', 'fLMPcbcdeeeaaaagj')
    marked_weights = {}
    expected = Counter()
    source_flags = 0
    for seed in seeds:
        old = Triangulation3.fromIsoSig(seed)
        assert old.isValid() and old.isClosed() and old.isSphere()
        assert old.countVertices() == 1 and has_four_connected_dual(old)
        edges = [e for e in old.edges() if e.degree() == 2]
        order = len(old.findAllIsomorphisms(old))
        for h in range(1, len(edges) + 1):
            for selection in combinations(edges, h):
                cells = {emb.simplex().index() for e in selection for emb in e.embeddings()}
                if len(cells) < 2 * h:
                    continue
                tri, options = make_patches(old, [e.index() for e in selection])
                sig = tri.isoSig()
                canonical = Triangulation3.fromIsoSig(sig)
                maps = tri.findAllIsomorphisms(canonical)
                expected[old.size(), h] += Fraction(2**h, order)
                for faces in product(*options):
                    source_flags += 1
                    images = [image_of_faces(tri, faces, iso, canonical) for iso in maps]
                    word = min(images)
                    weight = Fraction(1, images.count(word))
                    key = old.size(), h, sig, word
                    if key in marked_weights:
                        assert marked_weights[key] == (seed, weight)
                    marked_weights[key] = seed, weight
    actual = Counter()
    for (n, h, sig, word), (_, weight) in marked_weights.items():
        actual[n, h] += weight
    assert actual == expected
    return source_flags, len(marked_weights), sorted(actual.items())


if __name__ == '__main__':
    flags, classes, weights = check()
    print(f'{flags} source choices; {classes} distinct marked types; (old size, arity) mass {weights}')
