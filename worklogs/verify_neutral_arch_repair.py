"""Check the neutral two-move arch repair and its bounded local inverse in Regina."""

from collections import Counter
from itertools import combinations, permutations
from random import Random

from verify_independent_face_port_geometry import (
    IDENTITY,
    ORDERS,
    Example3,
    face_choices,
    join_ports,
    make_host,
    new_port,
)
from verify_mixed_size_arch_stars import dual
from verify_one_vertex_face_port_return import (
    Triangulation3,
    components_after,
    plant_arch,
)


def neighbours(tet):
    return [tet.adjacentTetrahedron(f) for f in IDENTITY]


def common_faces(tet, other):
    return [f for f in IDENTITY if tet.adjacentTetrahedron(f) == other]


def eligible(tri):
    graph = dual(tri)
    folds = [i for i, row in graph.items() if i in row]
    return all(
        len(components_after(graph, i, j)) <= 1 for i, j in combinations(folds, 2)
    )


def arch_sites(tri, seam, order):
    left, right = (tri.triangle(f).embedding(0) for f in sorted(seam))
    p, f = left.simplex(), left.face()
    q, g = right.simplex(), right.face()
    rim = [i for i in IDENTITY if i != f]
    x, y, z = (rim[i] for i in order)
    remote = {q.vertex(i).index(): i for i in IDENTITY if i != g}
    other_edge = remote[p.vertex(x).index()], remote[p.vertex(z).index()]
    return ((p, f), (x, y)), ((q, g), other_edge)


def repair(tri, a, b, bank):
    """Return the marked route from B for inversion and whether F folds."""
    p = neighbours(a)[bank]
    assert p != a
    (f,) = common_faces(a, p)
    (mate,) = [
        i
        for i, count in Counter(t.index() for t in neighbours(p)).items()
        if count == 2
    ]
    q = tri.tetrahedron(mate)
    old_bc = q.edge(*(i for i in IDENTITY if i not in common_faces(q, p)))
    # Keep a local edge of the surviving Q through the first move.
    q_edge = next(emb for emb in old_bc if emb.simplex() == q)
    u, v = q_edge.vertices()[0], q_edge.vertices()[1]
    assert old_bc.degree() == 2
    old = {t.description() for t in tri.tetrahedra()}
    assert "" not in old
    assert tri.pachner(a.triangle(f))
    bc = q.edge(u, v)
    assert bc.degree() == 3
    replacing = {emb.simplex().index() for emb in bc if emb.simplex() != q}
    assert len(replacing) == 2
    (d,) = [
        t
        for t in tri.tetrahedra()
        if t.description() not in old and t.index() not in replacing
    ]
    middle = [i for i in IDENTITY if d.adjacentTetrahedron(i).index() in replacing]
    # Other faces may meet these tetrahedra too via the arch self-pairing.
    # The common diagonal of the three 2->3 output cells uses one face to each.
    ab_options = [
        tuple(i for i in IDENTITY if i not in (f1, f2))
        for f1, f2 in combinations(middle, 2)
        if d.adjacentTetrahedron(f1) != d.adjacentTetrahedron(f2)
    ]
    fresh = replacing | {d.index()}
    (ab,) = [
        pair
        for pair in ab_options
        if d.edge(*pair).degree() == 3
        and {emb.simplex().index() for emb in d.edge(*pair)} == fresh
    ]
    d.setDescription("D-" + b.description())
    assert tri.pachner(bc)
    (e,) = [
        t
        for t in tri.tetrahedra()
        if not t.description() and len(common_faces(t, d)) == 2
    ]
    (tip,) = [t for t in tri.tetrahedra() if not t.description() and t != e]
    bt = common_faces(b, tip)[0]
    (te,) = common_faces(tip, e)
    de = common_faces(e, d)[0]
    assert len(common_faces(e, tip)) == 1
    fold = bool(common_faces(tip, tip))
    assert len(common_faces(tip, d)) == (0 if fold else 1)
    e.setDescription("E-" + b.description())
    tip.setDescription("F-" + b.description())
    inferred = set(local_inverses(tip, b))
    assert (te, de, ab) in inferred and len(inferred) <= 2
    return (bt, te, de, ab), fold


def local_inverses(tip, anchor):
    """One or two possible tip-face indices; their other inverse data are forced."""
    neighbours_here = {
        t.index(): t for t in neighbours(tip) if t != anchor and t != tip
    }
    if common_faces(tip, tip):
        candidates = list(neighbours_here.values())
    else:
        candidates = [
            x
            for x in neighbours_here.values()
            if any(
                len(common_faces(x, y)) == 2 for y in neighbours_here.values() if x != y
            )
        ]
    for e in candidates:
        (te,) = common_faces(tip, e)
        (d,) = [
            x
            for x in {neighbour.index() for neighbour in neighbours(e)}
            if len(common_faces(e, e.triangulation().tetrahedron(x))) == 2
        ]
        d = e.triangulation().tetrahedron(d)
        de = common_faces(e, d)[0]
        ab = tuple(i for i in IDENTITY if i not in common_faces(d, e))
        yield te, de, ab


def undo_shore(tip, route):
    tri = tip.triangulation()
    te, de, ab = route
    e = tip.adjacentTetrahedron(te)
    d = e.adjacentTetrahedron(de)
    assert tri.pachner(tip.triangle(te))
    assert tri.pachner(d.edge(*ab))
    for t in tri.tetrahedra():
        if not t.description():
            t.setDescription("restored-" + str(t.index()))


def undo(b, mark):
    bt, *route = mark
    undo_shore(b.adjacentTetrahedron(bt), route)


def run(base, pairs, choices):
    tri = Triangulation3(base)
    # Descriptions only track persistent tetrahedra across native index changes.
    for tet in tri.tetrahedra():
        tet.setDescription(str(tet.index()))
    tets = {t.index(): t for t in tri.tetrahedra()}
    marks, shapes = [], Counter()
    for pair, (which, side) in zip(pairs, choices, strict=True):
        a, b = (tets[pair[which]], tets[pair[1 - which]])
        banks = [f for f in IDENTITY if a.adjacentTetrahedron(f) != a]
        routing, fold = repair(tri, a, b, banks[side])
        marks.append((b, routing))
        shapes[fold] += 1
    assert tri.size() == base.size() and tri.countVertices() == 1
    assert tri.isClosed() and tri.isValid() and tri.isSphere() and eligible(tri)
    for b, route in reversed(marks):
        undo(b, route)
    assert tri.isoSig() == base.isoSig()
    return shapes


def double_repair(base, pair, first_bank, keep=False):
    tri = Triangulation3(base)
    for t in tri.tetrahedra():
        t.setDescription(str(t.index()))
    a, b = (tri.tetrahedron(i) for i in pair)
    banks = [f for f in IDENTITY if a.adjacentTetrahedron(f) != a]
    left, folded = repair(tri, a, b, banks[first_bank])
    if folded:
        return False
    tip_left = b.adjacentTetrahedron(left[0])
    (other_bank,) = [
        f for f in IDENTITY if b.adjacentTetrahedron(f) not in (b, tip_left)
    ]
    right, folded = repair(tri, b, tip_left, other_bank)
    if folded:
        return False
    tip_right = tip_left.adjacentTetrahedron(right[0])
    assert len(common_faces(tip_left, tip_right)) == 2
    assert len(set(local_inverses(tip_left, tip_right))) == 2
    assert len(set(local_inverses(tip_right, tip_left))) == 2
    assert tri.size() == base.size() and tri.countVertices() == 1 and tri.isSphere()
    assert (
        sum(i in row for i, row in dual(tri).items())
        == sum(i in row for i, row in dual(base).items()) - 2
    )
    if keep:
        return tri, frozenset((tip_left.index(), tip_right.index()))
    undo_shore(tip_right, right[1:])
    undo_shore(tip_left, left[1:])
    assert tri.isoSig() == base.isoSig()
    return True


def separating_candidates(tri, root):
    graph = dual(tri)
    away = {}
    for i, j in combinations(graph, 2):
        if graph[i].count(j) != 2:
            continue
        for a, b in ((i, j), (j, i)):
            x, y = (v for v in graph[a] if v != b)
            if x == y or graph[x].count(y) < 2:
                break
        else:
            stack, seen = [root], {root}
            while stack:
                a = stack.pop()
                for b in graph[a]:
                    if (a, b) in ((i, j), (j, i)) or b in seen:
                        continue
                    seen.add(b)
                    stack.append(b)
            if len(seen) < tri.size():
                away[frozenset((i, j))] = set(graph) - seen
    return away


def join_at(centre, centre_face, leaf, leaf_face):
    tri, ports = Triangulation3(), []
    for body, selected in ((centre, centre_face), (leaf, leaf_face)):
        part = Triangulation3(body)
        flag = next(
            flag
            for flag in face_choices(part, Random(11))
            if part.tetrahedron(flag[0]).triangle(flag[1][3]).index() == selected
        )
        j, frame = new_port(part, flag)
        ports.append((tri.size() + j, frame))
        tri.insertTriangulation(part)
    banks = join_ports(tri, *ports, ORDERS[0])
    seam = {tri.tetrahedron(i).triangle(f).index() for i, f in banks}
    for assignment in ORDERS:
        base = Triangulation3(tri)
        pair = [
            plant_arch(base, bank, edge)
            for bank, edge in arch_sites(base, seam, assignment)
        ]
        step = double_repair(base, pair, 0, keep=True)
        if step:
            return step
    raise AssertionError("No doubly unfolded repair")


def renewal(seed):
    old, old_pair = join_at(seed, 0, seed, 0)
    assert set(separating_candidates(old, 0)) == {old_pair}
    reserve = {
        old.tetrahedron(t).triangle(f).index() for t in old_pair for f in IDENTITY
    }
    assert len(reserve) == 6
    # The leaf contains a pre-existing qualified cut outside its incoming port.
    leaf_face = old.tetrahedron(0).triangle(0).index()
    for f in reserve:
        tri, new_pair = join_at(old, f, old, leaf_face)
        away = separating_candidates(tri, 0)
        maximal = {
            p
            for p, side in away.items()
            if not any(side < other for other in away.values())
        }
        assert len(away) == 2 and maximal == {new_pair}
    print(
        "All six mandatory-face choices erased the old central cut and recovered the new branch over its older internal cut."
    )


def main():
    rng = Random(43029)
    cases = 0
    shapes = Counter()
    full = 0
    for twist in ORDERS:
        twist_total = 0
        block = Example3.threeSphere()
        base, (seam,), _ = make_host(
            [(block, 1), (block, 1)], [(0, 0, 1, 0)], rng, [twist], False
        )
        for assignment in permutations(range(3)):
            tri = Triangulation3(base)
            pair = [
                plant_arch(tri, bank, edge)
                for bank, edge in arch_sites(tri, seam, assignment)
            ]
            assert not eligible(tri)
            for arch in range(2):
                for shore in range(2):
                    shapes.update(run(tri, [pair], [(arch, shore)]))
                    cases += 1
            for bank in range(2):
                twist_total += double_repair(tri, pair, bank)
        assert twist_total in (4, 6)
        full += twist_total
    print(f"{full} doubly unfolded repairs recovered through local tip pairs.")
    print(
        f"{cases} individual repairs, {shapes[True]} folded and {shapes[False]} unfolded tips."
    )
    # A fold-free one-vertex block gives a clean port on every face.
    large = Example3.bingsHouse()
    while any(i in row for i, row in dual(large).items()):
        assert any(large.pachner(face) for face in large.triangles())
    renewal(large)
    for k in range(3):
        block = Example3.threeSphere()
        pieces = [(large, 3), (block, 1), (block, 1), (large, 1)]
        arcs = [(0, 0, 1, 0), (0, 1, 2, 0), (0, 2, 3, 0)]
        tri, seams, _ = make_host(
            pieces, arcs, rng, [ORDERS[(k + i) % 6] for i in range(3)], False
        )
        sites = [
            arch_sites(tri, seam, ORDERS[(k + 2 * i) % 6])
            for i, seam in enumerate(seams)
        ]
        pairs = [[plant_arch(tri, bank, edge) for bank, edge in pair] for pair in sites]
        run(tri, pairs, [((i + k) % 2, i % 2) for i in range(3)])
    print(
        "Three mixed-size three-join trees passed the simultaneous inversion and eligibility checks."
    )


if __name__ == "__main__":
    main()
