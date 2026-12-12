"""Check the two-address, eight-cell 4-edge-connected join and its terminal inverse."""

from itertools import permutations
from random import Random
from regina import engine as R

from verify_five_cell_primitive_join import join
from verify_one_lune_chain_closure import cuts
from verify_pillow_slit_words import Example3, IDENTITY, ORDERS, Triangulation3, key


def edge(tet, a, b):
    return tet.edge(R.Edge3.edgeNumber[a][b])


def formal_site(tri, ref):
    i, f, a, b = ref
    tet = tri.tetrahedron(i)
    face = tet.triangle(f)
    emb = next(x for x in face.embeddings() if x.simplex() == tet and x.face() == f)
    p = emb.vertices()
    side = next(c for c in range(3) if {p[j] for j in range(3) if j != c} == {a, b})
    assert face.edge(side) == edge(tet, a, b)
    return face, side


def remote(tri, cells, target):
    result = []
    for face in tri.triangles():
        banks = list(face.embeddings())
        if not all(b.simplex().index() in cells for b in banks):
            continue
        emb = banks[0]
        p = emb.vertices()
        for c in range(3):
            if face.edge(c) == target:
                a, b = (p[j] for j in range(3) if j != c)
                result.append((emb.simplex().index(), emb.face(), a, b))
    return result


def repair(parent, child, rng):
    raw = key(child, rng.randrange(child.size()), rng.choice(list(permutations(IDENTITY))))
    joined, first = join(parent, (rng.randrange(parent.size()), rng.randrange(4)), raw, rng.choice(ORDERS))
    chosen = rng.randrange(2)
    a, b = first + chosen, first + chosen + 2
    left = range(parent.size(), parent.size() + child.size())
    right = range(parent.size())
    left_options = remote(joined, left, edge(joined.tetrahedron(a), 0, 1))
    right_options = remote(joined, right, edge(joined.tetrahedron(b), 0, 3))
    if not left_options or not right_options:
        return None

    opened_left = rng.choice(left_options)
    opened_right = rng.choice(right_options)
    start = joined.size()
    tri = Triangulation3(joined)
    assert len(cuts(tri)) == 3
    assert tri.move02(*formal_site(tri, (a, 2, 0, 1)), *formal_site(tri, opened_left))
    assert len(cuts(tri)) == 2
    first_lune_sig = tri.isoSig()
    near = tri.tetrahedron(b)
    first_new = near.adjacentTetrahedron(2)
    phi = near.adjacentGluing(2)
    incoming = phi[2]
    i, j = phi[0], phi[3]
    interior = next(f for f in range(4) if f not in (i, j, incoming))
    assert {first_new.index(), first_new.adjacentTetrahedron(interior).index()} == {start, start + 1}
    anchor = first_new.index(), interior, i, j
    assert tri.move02(*formal_site(tri, anchor), *formal_site(tri, opened_right))
    assert tri.size() == parent.size() + child.size() + 8
    assert tri.isValid() and tri.isClosed() and tri.countVertices() == 1 and tri.isSphere()
    assert len(cuts(tri)) == 0
    repaired = Triangulation3(tri)

    # Root at the marked bank of the terminal lune, then discard all construction indices.
    tet = tri.tetrahedron(anchor[0])
    last = tet.adjacentTetrahedron(interior)
    g = tet.adjacentGluing(interior)
    root = last.index(), g[interior], g[i], g[j]
    iso = tri.randomiseLabelling(False)
    perm = iso.facetPerm(root[0])
    last = tri.tetrahedron(iso.simpImage(root[0]))
    f, i, j = (perm[k] for k in root[1:])
    first_new = last.adjacentTetrahedron(f)
    interior = last.adjacentFacet(f)
    unused = [v for v in range(4) if v not in (i, j)]
    assert tri.move20(edge(last, *unused))
    assert tri.isoSig() == first_lune_sig
    twin = first_new.adjacentTetrahedron(interior)
    twin_facets = [f for f in range(4) if first_new.adjacentTetrahedron(f) == twin]
    assert len(twin_facets) == 2
    unused = [v for v in range(4) if v not in twin_facets]
    assert tri.move20(edge(first_new, *unused))
    assert tri.isoSig() == joined.isoSig()
    return repaired


def run():
    rng = Random(567)
    primitive = [Example3.threeSphere()]
    checked = 0
    for step in range(65):
        parent = rng.choice(primitive)
        child = rng.choice(primitive)
        if parent.size() + child.size() > 29:
            continue
        new = repair(parent, child, rng)
        if new is not None:
            checked += 1
            if len(primitive) < 10:
                primitive.append(new)
    assert checked >= 12 and max(x.size() for x in primitive) >= 19
    print(f"Verified {checked} two-address repairs, including recursive donors up to {max(x.size() for x in primitive)} tetrahedra, all cut counts, and both inverse moves after random relabelling.")


if __name__ == "__main__":
    run()
