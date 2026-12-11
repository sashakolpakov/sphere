"""Verify the chamber-only lune inverse and safe 2--3 cleanup in folded spheres."""

from itertools import combinations
from random import Random

from verify_doubled_fan_pair_merger import R
from verify_mixed_size_arch_stars import ORDERS, components_after, dual, make_star


def bad_pairs(tri):
    graph = dual(tri)
    folds = [i for i, row in graph.items() if i in row]
    return {
        frozenset((a, b))
        for a, b in combinations(folds, 2)
        if len(components_after(graph, a, b)) > 1
    }


def minimum_cover(bad):
    vertices = sorted(set().union(*bad))
    for size in range(len(vertices) + 1):
        for cover in combinations(vertices, size):
            if all(set(cover) & pair for pair in bad):
                return set(cover)
    raise AssertionError("missing vertex cover")


def copy_table(tri, out, ports):
    """Translate the face map along its two actual transported parameter frames."""
    original = {}
    for (i, f), (j, p) in ports.items():
        original[j, p[f]] = (i, f)
    for (i, f), (j, p) in ports.items():
        from_tet = tri.tetrahedron(j)
        old = from_tet.adjacentGluing(p[f])
        k = from_tet.adjacentTetrahedron(p[f]).index()
        a, g = original[k, old[p[f]]]
        if out.tetrahedron(i).adjacentTetrahedron(f) is None:
            target = ports[a, g][1]
            out.tetrahedron(i).join(f, out.tetrahedron(a), target.inverse() * old * p)


def place(tri, selected):
    out = R.Triangulation3()
    for _ in range(tri.size() + 2 * len(selected)):
        out.newTetrahedron()
    marks = []
    access = {}
    for i in range(tri.size()):
        tet = tri.tetrahedron(i)
        external = [i] * 4
        if i in selected:
            first = tri.size() + 2 * len(marks)
            marks.append(first)
            internal = [
                (f, tet.adjacentFacet(f))
                for f in range(4)
                if tet.adjacentTetrahedron(f) == tet
            ]
            chosen = next(
                pair
                for pair in combinations(range(4), 2)
                if all((f in pair) != (g in pair) for f, g in internal)
            )
            for f in range(4):
                if f in chosen:
                    out.tetrahedron(i).join(f, out.tetrahedron(first), R.Perm4())
                    external[f] = first + 1
                else:
                    out.tetrahedron(first).join(
                        f, out.tetrahedron(first + 1), R.Perm4()
                    )
        for f, j in enumerate(external):
            access[i, f] = j
    for (i, f), j in access.items():
        a = tri.tetrahedron(i)
        g = a.adjacentGluing(f)
        k = a.adjacentTetrahedron(f).index()
        if out.tetrahedron(j).adjacentTetrahedron(f) is None:
            out.tetrahedron(j).join(f, out.tetrahedron(access[k, g[f]]), g)
    return out, marks


def recover(tri, marks):
    out = R.Triangulation3()
    used = set()
    ports = {}
    for middle in marks:
        t = tri.tetrahedron(middle)
        near = [t.adjacentTetrahedron(f).index() for f in range(4)]
        frames = {a: t.adjacentGluing(near.index(a)) for a in set(near)}
        assert len(frames) == 2
        assert all(near.count(a) == 2 for a in frames)
        assert all(t.adjacentGluing(f) == frames[a] for f, a in enumerate(near))
        assert not used.intersection({middle, *frames})
        used.update({middle, *frames})
        i = out.newTetrahedron().index()
        for f in range(4):
            (a,) = [a for a in frames if a != near[f]]
            ports[i, f] = a, frames[a]
    for t in tri.tetrahedra():
        if t.index() not in used:
            i = out.newTetrahedron().index()
            for f in range(4):
                ports[i, f] = t.index(), R.Perm4()
    copy_table(tri, out, ports)
    return out


def check(tri, selected):
    bad = bad_pairs(tri)
    out, marks = place(tri, selected)
    assert out.isSphere() and out.countVertices() == 1
    assert bad_pairs(out) == {pair for pair in bad if not pair & selected}
    assert out.size() == tri.size() + 2 * len(selected)
    iso = out.randomiseLabelling(False)
    assert recover(out, [iso.simpImage(i) for i in marks]).isoSig() == tri.isoSig()
    moves = 0
    for a in set().union(*bad):
        graph = dual(tri)
        neighbours = set(graph[a]) - {a}
        assert len(neighbours) == 2
        for b in neighbours:
            clean = R.Triangulation3(tri)
            old_folds = sum(i in row for i, row in graph.items())
            f = graph[a].index(b)
            assert clean.pachner(clean.tetrahedron(a).triangle(f))
            fresh = dual(clean)
            assert clean.isSphere() and clean.countVertices() == 1
            assert clean.size() == tri.size() + 1
            assert sum(i in row for i, row in fresh.items()) == old_folds - 1 - (
                b in graph[b]
            )
            moves += 1
    return moves


def main():
    rng = Random(343)
    tiny = R.Example3.threeSphere()
    two = R.Example3.bingsHouse()
    four = R.Triangulation3.fromIsoSig("eLAkabcddbcgaf")
    nested, _, _ = make_star(two, [tiny, four], rng, ORDERS[0])
    larger, _, _ = make_star(nested, [nested], rng, ORDERS[1], "any")
    cases = moves = 0
    for tri in (tiny, two, four, nested, larger):
        graph = dual(tri)
        folds = {i for i, row in graph.items() if i in row}
        for selected in (folds, minimum_cover(bad_pairs(tri))):
            moves += check(tri, selected)
            cases += 1
    print(
        f"{cases} bidirectional chamber-marked lune checks; "
        f"{moves} legal incident 2--3 moves with exact fold losses."
    )


if __name__ == "__main__":
    main()
