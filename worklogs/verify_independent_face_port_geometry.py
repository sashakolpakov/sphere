"""Read fused-face tree seams and mixed-size dual bonds after relabelling."""

from collections import defaultdict
from itertools import combinations
from random import Random

from verify_pillow_slit_words import (
    IDENTITY,
    ORDERS,
    Example3,
    Perm4,
    Triangulation3,
    boundary_edges,
    pillow,
)


def face_choices(tri, rng):
    choices = []
    for face in tri.triangles():
        emb = face.embedding(rng.randrange(2))
        i, f = emb.simplex().index(), emb.face()
        front = [a for a in IDENTITY if a != f]
        rng.shuffle(front)
        choices.append((i, tuple(front) + (f,)))
    rng.shuffle(choices)
    return choices


def new_port(tri, flag):
    i, (a, b, c, d) = flag
    u = pillow(tri, i, d)
    v = pillow(tri, u, c)
    return v, (c, d, a, b)


def open_port(tri, port):
    i, frame = port
    tet = tri.tetrahedron(i)
    opposite = tet.adjacentTetrahedron(frame[3]).index()
    p = tet.adjacentGluing(frame[3])
    far = opposite, tuple(p[a] for a in frame)
    tet.unjoin(frame[3])
    return port, far


def join_ports(tri, left, right, transport):
    l1, l2 = open_port(tri, left)
    r1, r2 = open_port(tri, right)
    seams = []
    for (i, old), (j, new) in ((l1, r1), (l2, r2)):
        target = tuple(new[k] for k in transport) + (new[3],)
        mapping = tuple(target[old.index(a)] for a in IDENTITY)
        tri.tetrahedron(i).join(old[3], tri.tetrahedron(j), Perm4(*mapping))
        seams.append((i, old[3]))
    return seams


def make_host(pieces, attachments, rng, maps, path):
    tri = Triangulation3()
    ports = []
    local_cut_counts = []
    for block, degree in pieces:
        batch = face_choices(block, rng)[:degree]
        assert len(batch) == degree
        prepared = Triangulation3(block)
        offset = tri.size()
        local = [new_port(prepared, flag) for flag in batch]
        if path:
            local_cut_counts.append(
                len(separating_pairs(prepared, local[0][0], local[1][0], True))
            )
        tri.insertTriangulation(prepared)
        ports.append([(offset + i, frame) for i, frame in local])
    seams = []
    guards = []
    for edge, transport in zip(attachments, maps, strict=True):
        i, x, j, y = edge
        left, right = ports[i][x], ports[j][y]
        if path:
            guards.append((guard_faces(tri, left), guard_faces(tri, right)))
        seams.append(join_ports(tri, left, right, transport))
    ends = (ports[0][0][0], ports[-1][1][0]) if path else ()
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    iso = tri.randomiseLabelling(False)
    def relabel(pair):
        return frozenset(
            tri.tetrahedron(iso.simpImage(i)).triangle(iso.facetPerm(i)[f]).index()
            for i, f in pair
        )

    expected = [relabel(pair) for pair in seams]
    ends = tuple(iso.simpImage(i) for i in ends)
    if path:
        cuts = [p for _, p in separating_pairs(tri, *ends, True)]
        assert len(cuts) == sum(local_cut_counts) + len(attachments)
        for seam, (left, right) in zip(expected, guards, strict=True):
            index = cuts.index(seam)
            assert cuts[index - 1 : index + 2] == [relabel(left), seam, relabel(right)]
    return tri, expected, ends


def guard_faces(tri, port):
    i, frame = port
    tet = tri.tetrahedron(i)
    j = tet.adjacentTetrahedron(frame[3]).index()
    p = tet.adjacentGluing(frame[3])
    return (i, frame[0]), (j, p[frame[0]])


def doubled_triangles(tri):
    triples = defaultdict(list)
    for face in tri.triangles():
        emb = face.embedding(0)
        tet, f = emb.simplex(), emb.face()
        corners = tuple(v for v in IDENTITY if v != f)
        if len({tet.vertex(a).index() for a in corners}) == 3:
            triples[boundary_edges(tet, corners)].append(face.index())
    assert all(len(value) <= 2 for value in triples.values())
    return {frozenset(value) for value in triples.values() if len(value) == 2}


def separating_pairs(tri, start, end, unique):
    adjacency = [[] for _ in range(tri.size())]
    faces = []
    for face in tri.triangles():
        u, v = (face.embedding(i).simplex().index() for i in range(2))
        if u != v:
            faces.append(face.index())
            adjacency[u].append((v, face.index()))
            adjacency[v].append((u, face.index()))
    partners = defaultdict(set)
    result = []
    for left, right in combinations(faces, 2):
        seen, stack = {start}, [start]
        while stack:
            for other, edge in adjacency[stack.pop()]:
                if edge != left and edge != right and other not in seen:
                    seen.add(other)
                    stack.append(other)
        if len(seen) == tri.size():
            continue
        partners[left].add(right)
        partners[right].add(left)
        if end not in seen:
            result.append((len(seen), frozenset((left, right))))
    return sorted(
        (size, pair)
        for size, pair in result
        if not unique or all(len(partners[face]) == 1 for face in pair)
    )


def main():
    rng = Random(37)
    small = Example3.threeSphere()
    one = Example3.bingsHouse()
    large = Example3.simplicialSphere()
    assert small.countVertices() == one.countVertices() == 1
    cases = 0
    for twist in ORDERS:
        for arcs, degrees in [
            ([(0, 0, 1, 0)], [1, 1]),
            ([(0, 0, 1, 0), (0, 1, 2, 0), (0, 2, 3, 0), (1, 1, 4, 0)], [3, 2, 1, 1, 1]),
        ]:
            pieces = [
                (one if d > 2 or j % 2 else small, d) for j, d in enumerate(degrees)
            ]
            maps = [twist] + [rng.choice(ORDERS) for _ in arcs[1:]]
            tri, truth, _ = make_host(pieces, arcs, rng, maps, False)
            assert doubled_triangles(tri) == set(truth)
            assert tri.countVertices() == 1 + 2 * len(arcs)
            cases += 1
        # Both duals have all chamber vertices in a single 3-edge class.
        chain = [(small, 2), (large, 2), (small, 2)]
        arcs = [(0, 1, 1, 0), (1, 1, 2, 0)]
        tri, truth, ends = make_host(
            chain, arcs, rng, [twist, rng.choice(ORDERS)], True
        )
        cuts = separating_pairs(tri, *ends, False)
        assert len(cuts) == 5 * len(chain) - 1 and [p for _, p in cuts[4::5]] == truth
        # Create an input with an original two-edge neck and any sites.
        host = Triangulation3(one)
        pillow(host, 0, 0)
        chain = [(host, 2)] * 3
        tri, truth, ends = make_host(
            chain, arcs, rng, [twist, rng.choice(ORDERS)], True
        )
        cuts = separating_pairs(tri, *ends, True)
        assert [p for s, p in cuts if s % (host.size() + 8) == 0] == truth
        # Mix unrestricted sites and bodies with different original necks.
        other = Triangulation3(host)
        pillow(other, 1, 3)
        make_host([(host, 2), (small, 2), (other, 2)], arcs, rng, [twist] * 2, True)
        cases += 3
    print(
        f"{cases} relabelled sphere assemblies, six rim maps, leaf and branching cases, planted joins and ordered guards recovered."
    )


if __name__ == "__main__":
    main()
