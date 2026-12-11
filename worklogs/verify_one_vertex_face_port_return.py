"""Recover planted Matveev arch pairs from unlabelled one-vertex sphere tables."""

from itertools import combinations
from random import Random

from verify_independent_face_port_geometry import (
    IDENTITY,
    ORDERS,
    Example3,
    Perm4,
    Triangulation3,
    boundary_edges,
    doubled_triangles,
    make_host,
)


def components_after(adjacency, first, second):
    unseen = set(adjacency) - {first, second}
    components = []
    while unseen:
        stack = [unseen.pop()]
        component = set()
        while stack:
            i = stack.pop()
            component.add(i)
            for j in adjacency[i]:
                if j in unseen:
                    unseen.remove(j)
                    stack.append(j)
        components.append(component)
    return components


def peel_leaf_pairs(adjacency, minimum):
    adjacency = {i: list(row) for i, row in adjacency.items()}
    answer = set()
    while True:
        folds = [i for i, row in adjacency.items() if i in row]
        chosen = None
        for i, j in combinations(folds, 2):
            pieces = components_after(adjacency, i, j)
            if len(pieces) != 2:
                continue
            for leaf in pieces:
                if minimum + 4 <= len(leaf) <= minimum + 9:
                    chosen = (i, j, leaf)
                    break
            if chosen:
                break
        if not chosen:
            return answer, len(adjacency)
        i, j, leaf = chosen
        answer.add(frozenset((i, j)))
        inside = {i, j} | leaf
        inner = [next(t for t in adjacency[a] if t not in inside) for a in (i, j)]
        assert inner[0] != inner[1]
        outside_inner = inside | set(inner)
        outer = [next(t for t in adjacency[a] if t not in outside_inner) for a in inner]
        assert outer[0] != outer[1]
        removed = outside_inner | set(outer)
        original = [next(t for t in adjacency[a] if t not in removed) for a in outer]
        adjacency = {
            a: [t for t in row if t not in removed]
            for a, row in adjacency.items()
            if a not in removed
        }
        x, y = original
        adjacency[x].append(y)
        adjacency[y].append(x)
        assert all(len(row) == 4 for row in adjacency.values())


def plant_arch(tri, bank, edge):
    tet, f = bank
    p = tet.adjacentGluing(f)
    other = tet.adjacentTetrahedron(f)
    x, y = edge
    assert tet.vertex(x) != tet.vertex(y)
    z = next(v for v in IDENTITY if v not in (f, x, y))
    tet.unjoin(f)
    arch = tri.newTetrahedron()
    left = Perm4(f, z, x, y)
    right = Perm4(p[z], p[f], p[x], p[y])
    arch.join(0, tet, left)
    arch.join(1, other, right)
    arch.join(2, arch, Perm4(0, 1, 3, 2))
    return arch.index()


def strip_arch(tri, idx):
    arch = tri.tetrahedron(idx)
    a, b = [f for f in IDENTITY if arch.adjacentTetrahedron(f) != arch]
    left, right = arch.adjacentTetrahedron(a), arch.adjacentTetrahedron(b)
    p, q = arch.adjacentGluing(a), arch.adjacentGluing(b)
    tri.removeTetrahedron(arch)
    left.join(p[a], right, q * Perm4(a, b) * p.inverse())


def verify(pieces, degrees, arcs, twist, rng):
    tri, seam_sets, _ = make_host(
        list(zip(pieces, degrees, strict=True)), arcs, rng, [twist] * len(arcs), False
    )
    ns, k = [p.size() for p in pieces], len(pieces)
    n = min(ns)
    assert tri.size() == sum(ns) + 8 * (k - 1)
    assert tri.countVertices() == 2 * k - 1
    raw_signature = tri.isoSig()
    sites = []
    for seam in seam_sets:
        banks = []
        for face in sorted(seam):
            emb = tri.triangle(face).embedding(0)
            banks.append((emb.simplex(), emb.face()))
        first, f = banks[0]
        corners = [i for i in IDENTITY if i != f]
        rng.shuffle(corners)
        u, v, w = corners
        assert len(boundary_edges(first, corners)) == 3
        label = {i: first.vertex(i).index() for i in corners}
        other, g = banks[1]
        match = {other.vertex(i).index(): i for i in IDENTITY if i != g}
        sites.append([(banks[0], (u, v)), (banks[1], (match[label[u]], match[label[w]]))])
    all_arches = []
    for pair in sites:
        old_vertices = tri.countVertices()
        marks = []
        for stage, (bank, edge) in enumerate(pair, 1):
            marks.append(plant_arch(tri, bank, edge))
            assert tri.isClosed() and tri.isValid()
            assert tri.countVertices() == old_vertices - stage
        all_arches.append(marks)
    assert tri.size() == sum(ns) + 10 * (k - 1) and tri.countVertices() == 1 and tri.isSphere()
    iso = tri.randomiseLabelling(False)
    truth = {frozenset(iso.simpImage(i) for i in pair) for pair in all_arches}
    adjacency = {
        tet.index(): [tet.adjacentTetrahedron(f).index() for f in IDENTITY]
        for tet in tri.tetrahedra()
    }
    folds = [i for i, neighbours in adjacency.items() if i in neighbours]
    if min(ns) == max(ns):
        equal_size = set()
        for i, j in combinations(folds, 2):
            sides = components_after(adjacency, i, j)
            if len(sides) == 2 and all((len(s) + 6) % (n + 10) == 0 for s in sides):
                equal_size.add(frozenset((i, j)))
        assert equal_size == truth
    if max(ns) <= n + 5:
        answer, last_size = peel_leaf_pairs(adjacency, n)
        assert answer == truth and last_size in ns
    else:
        # These bodies have at most one folded tetrahedron each, so every site qualifies.
        for piece in pieces:
            assert sum(
                any(tet.adjacentTetrahedron(f) == tet for f in IDENTITY)
                for tet in piece.tetrahedra()
            ) <= 1
        answer = {
            frozenset((i, j))
            for i, j in combinations(folds, 2)
            if len(components_after(adjacency, i, j)) == 2
        }
        assert answer == truth
    for i in sorted((i for pair in answer for i in pair), reverse=True):
        strip_arch(tri, i)
    assert tri.isoSig() == raw_signature
    assert len(doubled_triangles(tri)) == k - 1
    return len(folds) - 2 * (k - 1)


def main():
    rng = Random(838)
    double_fold = Example3.threeSphere()
    old_folds = Triangulation3.fromIsoSig("eLAkabcddbcgaf")
    assert double_fold.size() == 1
    assert sum(
        tet.adjacentTetrahedron(f) == tet
        for tet in double_fold.tetrahedra()
        for f in IDENTITY
    ) == 4
    assert old_folds.isSphere() and old_folds.countVertices() == 1
    assert sum(
        any(tet.adjacentTetrahedron(f) == tet for f in IDENTITY)
        for tet in old_folds.tetrahedra()
    ) == 3
    wide_body = Example3.bingsHouse()
    construction_rng = Random(84)
    for _ in range(11):
        faces = list(wide_body.triangles())
        construction_rng.shuffle(faces)
        assert any(wide_body.pachner(face) for face in faces)
    assert wide_body.size() == 13 and wide_body.countVertices() == 1
    cases = old_in_outputs = 0
    for twist in ORDERS:
        for body, degrees, arcs in [
            (double_fold, [1, 1], [(0, 0, 1, 0)]),
            (double_fold, [1, 2, 2, 1], [(0, 0, 1, 0), (1, 1, 2, 0), (2, 1, 3, 0)]),
            (
                old_folds,
                [3, 2, 1, 1, 1],
                [(0, 0, 1, 0), (0, 1, 2, 0), (0, 2, 3, 0), (1, 1, 4, 0)],
            ),
        ]:
            old_in_outputs += verify([body] * len(degrees), degrees, arcs, twist, rng)
            cases += 1
        arcs = [(0, 0, 1, 0), (0, 1, 2, 0), (0, 2, 3, 0), (1, 1, 4, 0)]
        pieces = [old_folds, old_folds, double_fold, old_folds, double_fold]
        old_in_outputs += verify(pieces, [3, 2, 1, 1, 1], arcs, twist, rng)
        pieces = [wide_body, wide_body, double_fold, double_fold, double_fold]
        old_in_outputs += verify(pieces, [3, 2, 1, 1, 1], arcs, twist, rng)
        cases += 2
    assert old_in_outputs > 0
    print(f"{cases} one-vertex return spheres, {old_in_outputs} surviving old folded tetrahedra.")
    print("All true arch pairs recovered; stripping returned the exact precursor sphere signature.")


if __name__ == "__main__":
    main()
