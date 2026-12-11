"""Recover simultaneous three-vertex ball substitutions after a random relabelling."""

from collections import defaultdict

from verify_negative_cost_socket_words import (
    IDENTITY,
    Example3,
    Perm4,
    Triangulation3,
    direct_exterior,
    framed_ball_key,
)


def rainbow_classes(tri):
    classes = defaultdict(list)
    for face in tri.triangles():
        if len({face.vertex(i).index() for i in range(3)}) == 3:
            rim = tuple(sorted(face.edge(i).index() for i in range(3)))
            classes[rim].append(face)
    return classes


def simple_centres(tri):
    classes = rainbow_classes(tri)
    assert all(
        len(fs) == 1 or all(f.isBoundary() for f in fs) for fs in classes.values()
    )
    return [fs[0] for fs in classes.values() if len(fs) == 1]


def banks(tri):
    faces = [face for face in tri.triangles() if face.isBoundary()]
    (left,), (right,) = [list(f.embeddings()) for f in faces]
    tet, f = left.simplex(), left.face()
    first = tuple(x for x in IDENTITY if x != f)
    ids = [tet.vertex(x).index() for x in first]
    far, g = right.simplex(), right.face()
    other = tuple(
        next(x for x in IDENTITY if x != g and far.vertex(x).index() == v) for v in ids
    )
    return [(tet.index(), first + (f,)), (far.index(), other + (g,))]


def enrich(host, length):
    tri, _ = direct_exterior(host, (0, 1, 2))
    r = len(simple_centres(tri))
    assert r == 1
    for j in range(length):
        for site in tri.triangles():
            if site.isBoundary() or not tri.hasPachner(site):
                continue
            near, far = list(site.embeddings())
            corners = tuple(site.vertex(i).index() for i in range(3))
            apices = [e.simplex().vertex(e.face()).index() for e in (near, far)]
            five = corners + tuple(apices)
            multiplicities = sorted(five.count(x) for x in set(five))
            if (
                len(set(corners)) == 2
                and len(set(apices)) == 2
                and multiplicities == [1, 1, 3]
                and sum(c not in apices for c in corners) == 1
            ):
                break
        else:
            raise AssertionError("No eligible two-tetrahedron collar.")
        assert tri.pachner(site)
        assert len(simple_centres(tri)) == r + j + 1
    assert tri.isBall() and tri.countVertices() == 3
    assert (
        sum(
            len({tet.vertex(i).index() for i in IDENTITY}) == 1
            for tet in tri.tetrahedra()
        )
        == host.size()
    )
    return tri


def insert(tri, face, payload, pair):
    e = face.embedding(0)
    near, f = e.simplex(), e.face()
    far, g = near.adjacentTetrahedron(f), near.adjacentFacet(f)
    corners = tuple(a for a in IDENTITY if a != f)
    p = near.adjacentGluing(f)
    charts = [(near, corners + (f,)), (far, tuple(p[a] for a in corners) + (g,))]
    old = tri.size()
    tri.insertTriangulation(payload)
    near.unjoin(f)
    for (tet, chart), (i, incoming) in zip(charts, pair, strict=True):
        tet.join(
            chart[3],
            tri.tetrahedron(old + i),
            Perm4(*(incoming[chart.index(a)] for a in IDENTITY)),
        )
    return frozenset(range(old, tri.size()))


def concat(payloads):
    tri = Triangulation3()
    last = None
    banks_out = []
    for payload, pair in payloads:
        offset = tri.size()
        tri.insertTriangulation(payload)
        incoming, outgoing = [(tri.tetrahedron(offset + i), frame) for i, frame in pair]
        if last is not None:
            t, frame = last
            q, other = incoming
            t.join(frame[3], q, Perm4(*(other[frame.index(a)] for a in IDENTITY)))
        else:
            banks_out.append(incoming)
        last = outgoing
    banks_out.append(last)
    return tri, [(t.index(), frame) for t, frame in banks_out]


def maximal_regions(tri):
    candidates = []
    for fs in rainbow_classes(tri).values():
        if len(fs) < 2 or fs[0].isBoundary() or any(f.isBoundary() for f in fs):
            continue
        stop = {f.index() for f in fs}
        visited = {
            tet.index()
            for tet in tri.tetrahedra()
            if any(tet.adjacentTetrahedron(f) is None for f in IDENTITY)
        }
        queue = list(visited)
        for i in queue:
            tet = tri.tetrahedron(i)
            for f in IDENTITY:
                other = tet.adjacentTetrahedron(f)
                if (
                    other is not None
                    and other.index() not in visited
                    and tet.triangle(f).index() not in stop
                ):
                    queue.append(other.index())
                    visited.add(other.index())
        inside = frozenset(range(tri.size())) - visited
        assert inside
        candidates.append(inside)
    for a in candidates:
        for b in candidates:
            assert not (a & b) or a <= b or b <= a
    return {a for a in candidates if not any(a < b for b in candidates)}


def erase(tri, regions):
    repaired = []
    for group in regions:
        border = []
        for i in group:
            tet = tri.tetrahedron(i)
            for f in IDENTITY:
                other = tet.adjacentTetrahedron(f)
                if other is not None and other.index() not in group:
                    border.append((other, tet.adjacentFacet(f)))
        (t, f), (s, g) = border
        p = Perm4(
            *(
                g
                if a == f
                else next(b for b in IDENTITY if b != g and s.vertex(b) == t.vertex(a))
                for a in IDENTITY
            )
        )
        repaired.append((t, f, s, p))
    for i in sorted(set().union(*regions), reverse=True):
        tri.removeTetrahedronAt(i)
    for t, f, s, p in repaired:
        t.join(f, s, p)


def main():
    base = Example3.bingsHouse()
    total = 0
    for length in (0, 1, 3, 8, 18):
        core = enrich(base, length)
        whole = Triangulation3(core)
        core_banks = banks(whole)
        core_key = framed_ball_key(whole, core_banks)
        slots = [
            (f.embedding(0).simplex().index(), f.embedding(0).face())
            for f in simple_centres(whole)
        ]
        marks = [(whole.tetrahedron(i), fr) for i, fr in core_banks]
        planted = set()
        for position, (i, f) in enumerate(slots):
            interior = enrich(Example3.threeSphere(), position % 3)
            nested_site = simple_centres(interior)[0]
            small, pair = direct_exterior(base, (1, 2, 0))
            insert(interior, nested_site, small, pair)
            payload = concat([(interior, banks(interior))] * (1 + position % 3))
            planted.add(insert(whole, whole.tetrahedron(i).triangle(f), *payload))
        assert whole.isBall() and whole.countVertices() == 3
        old_marks = [(t.index(), fr) for t, fr in marks]
        iso = whole.randomiseLabelling(False)
        marked = [
            (
                whole.tetrahedron(iso.simpImage(i)),
                tuple(iso.facetPerm(i)[a] for a in fr),
            )
            for i, fr in old_marks
        ]
        expected = {frozenset(iso.simpImage(i) for i in group) for group in planted}
        found = maximal_regions(whole)
        assert found == expected
        erase(whole, found)
        assert framed_ball_key(whole, [(t.index(), f) for t, f in marked]) == core_key
        total += len(found)
    print(
        f"Recovered {total} occupied rainbow faces in five cores, with nested and concatenated balls and complete framed-core recovery."
    )


if __name__ == "__main__":
    main()
