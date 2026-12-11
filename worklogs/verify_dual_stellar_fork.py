"""A true two-child fork, with separate third-pole directions tracked at run boundaries."""

from collections import defaultdict
from itertools import pairwise

from regina import engine as R

A, B, D, X, E = -4, -3, -2, -1, -5


def glue_face(lhs, rhs):
    t, labels, i = lhs
    s, other, j = rhs
    perm = R.Perm4(*(j if k == i else other.index(x) for k, x in enumerate(labels)))
    t.join(i, s, perm)


def fork(lengths, *, open_rail=False):
    n = sum(lengths)
    assert len(lengths) >= 2 and len(lengths) % 2 == 0 and min(lengths) >= 2
    mesh = R.Triangulation3()
    boundary = defaultdict(list)
    known, guards = {}, []
    start = 0
    for i, length in enumerate(lengths):
        rim = [k % n for k in range(start, start + length + 1)]
        guards.append(rim[0])
        start += length
        faces = defaultdict(list)
        live, short = (A, B) if i % 2 == 0 else (B, A)
        outer_a, outer_b = D, E if open_rail else D
        if live == B:
            outer_a, outer_b = outer_b, outer_a
        rows = [
            (((live, X), (live, outer_a), (X, outer_b)), list(pairwise(rim))),
            (((short, X), (short, outer_b), (X, outer_b)), [(rim[0], rim[-1])]),
        ]
        if open_rail:
            rows.append((((D, E),), list(pairwise(rim))))
        for poles, sectors in rows:
            for u, v in sectors:
                for p, q in poles:
                    labels = [p, q, u, v]
                    t = mesh.newTetrahedron()
                    for k, vtx in enumerate(labels):
                        known[vtx] = (t, k)
                        face = frozenset(labels[:k] + labels[k + 1 :])
                        faces[face].append((t, labels, k))
        for f, pair in faces.items():
            if len(pair) == 2:
                glue_face(*pair)
            else:
                assert len(pair) == 1
                boundary[f].extend(pair)
    for pair in boundary.values():
        assert len(pair) == 2
        glue_face(*pair)
    assert mesh.isSphere() and mesh.size() == (3 + int(open_rail)) * n + 3 * len(
        lengths
    )
    return mesh, known, guards


def vedge(mesh, u, v):
    return [e for e in mesh.edges() if {e.vertex(i).index() for i in (0, 1)} == {u, v}]


def moved(mesh, vertex, cell, move, discard=()):
    removed = {em.tetrahedron().index() for em in cell.embeddings()}
    held = {
        t.vertex(k).index(): (t, k)
        for t in mesh.tetrahedra()
        if t.index() not in removed
        for k in range(4)
    }
    assert move(cell)
    return {
        key: held[v][0].vertex(held[v][1]).index()
        for key, v in vertex.items()
        if key not in discard
    }


def rim_data(mesh, vertex, endpoint):
    (axis,) = vedge(mesh, vertex[endpoint], vertex[X])
    labels = {v: name for name, v in vertex.items()}
    chart = []
    ems = list(axis.embeddings())
    for i, ep in enumerate(ems):
        t, pm = ep.tetrahedron(), ep.vertices()
        a, x = pm[0], pm[1]
        if t.vertex(a).index() != vertex[endpoint]:
            a, x = x, a
        l, r = pm[2], pm[3]
        if t.adjacentTetrahedron(l) != ems[(i + 1) % len(ems)].tetrahedron():
            l, r = r, l
        apex = tuple(
            labels[t.adjacentTetrahedron(k).vertex(t.adjacentGluing(k)[k]).index()]
            for k in (x, a)
        )
        degrees = tuple(t.edge(R.Edge3.edgeNumber[k][r]).degree() for k in (a, x))
        chart.append((labels[t.vertex(r).index()], apex, degrees))
    return chart


def legal_faces(mesh, vertex, corners):
    required = {vertex[p] for p in corners}
    return [
        f
        for f in mesh.triangles()
        if {f.vertex(k).index() for k in range(3)} == required and mesh.hasPachner(f)
    ]


def check(lengths, *, open_rail=False):
    mesh, known, guards = fork(lengths, open_rail=open_rail)
    vertex = {name: t.vertex(k).index() for name, (t, k) in known.items()}
    n = sum(lengths)
    in_run = [i for i, length in enumerate(lengths) for _ in range(length)]
    for j, endpoint in enumerate((A, B)):
        rows = rim_data(mesh, vertex, endpoint)
        assert {g for g, _, _ in rows} == {
            g for g in range(n) if g in guards or in_run[g] % 2 == j
        }
        assert all(
            degs == (4, 4) if g not in guards else degs == (4, 8) for g, _, degs in rows
        )
    if open_rail:
        assert all(
            len(vedge(mesh, vertex[X], vertex[p])) == len(guards) // 2 for p in (D, E)
        )
        for g in guards:
            (f,) = legal_faces(mesh, vertex, (D, E, g))
            vertex = moved(mesh, vertex, f, mesh.pachner)
        data = [g for g in range(n) if g not in guards]
        assert all(
            vedge(mesh, vertex[u], vertex[v]) for u, v in pairwise(data + data[:1])
        )
        assert mesh.isSphere() and mesh.size() == 4 * (n + len(guards))
        return mesh.size(), len(guards)
    assert len(vedge(mesh, vertex[X], vertex[D])) == len(guards)
    for i, g in enumerate(guards[:-1]):
        (e,) = vedge(mesh, vertex[D], vertex[g])
        assert mesh.hasCollapseEdge(e)
        vertex = moved(mesh, vertex, e, mesh.collapseEdge, (g,))
        assert len(vedge(mesh, vertex[X], vertex[D])) == len(guards) - i - 1
    while True:
        faces = legal_faces(mesh, vertex, (A, X, D)) + legal_faces(
            mesh, vertex, (B, X, D)
        )
        if not faces:
            break
        vertex = moved(mesh, vertex, faces[0], mesh.pachner)
    for endpoint in (A, B):
        rows = rim_data(mesh, vertex, endpoint)
        assert all(apex == (D, D) for _, apex, _ in rows)
        assert [(g, degree) for g, _, degree in rows if degree != (4, 4)] == [
            (guards[-1], (4, 8))
        ]
    assert mesh.isSphere()
    return mesh.size(), len(guards)


if __name__ == "__main__":
    for lengths in ([3, 5], [3, 4, 5, 6], [4, 5, 4, 5, 4, 5], [3, 4, 2, 3, 6, 3, 4, 2]):
        print(lengths, check(lengths), check(lengths, open_rail=True), flush=True)
