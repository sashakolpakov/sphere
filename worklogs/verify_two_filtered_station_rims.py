"""Compare both sides of the guarded 4-to-4 peel with the pocket normal form."""

from itertools import combinations, pairwise, product

from regina import engine as regina

W, P, D = -3, -2, -1


def tet(*vertices):
    assert len(set(vertices)) == 4
    return frozenset(vertices)


def circle_edges(vertices):
    return [frozenset(e) for e in pairwise([*vertices, vertices[0]])]


def axial_join(rim):
    return {
        edge | face for edge in circle_edges([W, P, D]) for face in circle_edges(rim)
    }


def link_edges(mesh, a, b):
    edge = frozenset((a, b))
    return {cell - edge for cell in mesh if edge <= cell}


def triangulate(mesh):
    rows = []
    seams = {}
    out = regina.Triangulation3()
    for cell in sorted(tuple(sorted(t)) for t in mesh):
        te = out.newTetrahedron()
        rows.append(cell)
        for j in range(4):
            f = cell[:j] + cell[j + 1 :]
            if f in seams:
                other, k = seams.pop(f)
                prior = rows[other.index()]
                te.join(
                    j,
                    other,
                    regina.Perm4(
                        *(k if i == j else prior.index(v) for i, v in enumerate(cell))
                    ),
                )
            else:
                seams[f] = (te, j)
    assert not seams
    return out


def check(lengths, *, recognise=False):
    guards = []
    active = []
    runs = []
    for i, size in enumerate(lengths):
        a = len(active)
        guards.append(a)
        run = list(range(a + 1, a + size + 1))
        runs.append(run)
        active += [a, *run]
    actual = axial_join(active)
    pockets = axial_join(guards)
    for i, run in enumerate(runs):
        a, b = guards[i], guards[(i + 1) % len(runs)]
        centre, opposite = (P, D) if i % 2 == 0 else (D, P)
        for g, y in pairwise(run + [b]):
            old = {tet(centre, z, v, g) for z in (W, opposite) for v in (a, y)}
            assert {c for c in actual if {centre, g} <= c} == old
            assert all(not {a, y} <= c for c in actual)
            actual.difference_update(old)
            actual.update(tet(a, y, c, z) for c in (centre, g) for z in (W, opposite))
        tail = b
        for g in reversed(run):
            parent = tet(W, opposite, a, tail)
            pockets.remove(parent)
            pockets.update(tet(g, *face) for face in combinations(parent, 3))
            tail = g
    assert actual == pockets and len(actual) == 3 * len(active)
    for i, pole in enumerate((D, P)):
        rim = [
            x
            for j, (a, run) in enumerate(zip(guards, runs, strict=True))
            for x in [a, *(run if i == j % 2 else [])]
        ]
        assert link_edges(actual, W, pole) == set(circle_edges(rim))
    assert link_edges(actual, D, P) == set(circle_edges(guards))
    assert all(any(edge <= cell for cell in actual) for edge in circle_edges(active))
    if recognise:
        tri = triangulate(actual)
        assert tri.isClosed() and tri.isValid() and tri.isSphere()
        return tri.size()


if __name__ == "__main__":
    for lengths in product(range(1, 5), repeat=4):
        check(lengths)
    size = check([5, 7, 2, 4, 7, 3, 9, 4], recognise=True)
    print(
        f"256 two-sided peel schedules; exact pocket tables, all three axial links and rail edges agree. Regina recognises the {size}-tetrahedron sphere."
    )
