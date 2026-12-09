"""Build the two-sheet diamond weld and check its sphere and unmarked readout.

Run with Regina's Python module. The arguments are the alphabet size k and
the chosen station in each traversed block, in order. The last block is omitted.
"""

import argparse
from collections import defaultdict
from itertools import combinations, pairwise

import regina


def simplex(*vertices):
    return tuple(sorted(vertices))


def build_input(k, choices):
    p = len(choices) + 1
    n, s = "north", "south"
    hubs = [f"h{i}" for i in range(p)]
    left = [f"l{i}" for i in range(p)]
    right = [f"r{i}" for i in range(p)]
    tetrahedra = []
    core = []
    for i in range(p):
        core.append(simplex(right[i - 1], hubs[i], left[i]))
    inner_rim = [v for i in range(p) for v in (left[i], right[i])]
    for u, v in pairwise(inner_rim[1:]):
        core.append(simplex(inner_rim[0], u, v))
    for pole in (n, s):
        tetrahedra.extend(simplex(pole, *f) for f in core)

    slit = set()
    for i in range(p):
        a, b = hubs[i], hubs[(i + 1) % p]
        l, r = left[i], right[i]
        stations = [n] + [f"u{i}_{j}" for j in range(1, k + 1)] + [s]
        cells = [simplex(x, y, u, v) for x, y in pairwise((a, l, r, b))
                 for u, v in pairwise(stations)]
        if i < len(choices):
            u, c = stations[choices[i]], f"c{i}"
            old_face = simplex(l, r, u)
            subdivided = []
            for cell in cells:
                if set(old_face).issubset(cell):
                    for omitted in old_face:
                        subdivided.append(simplex(c, *(v for v in cell if v != omitted)))
                else:
                    subdivided.append(cell)
            cells = subdivided
            slit.update((simplex(a, l, u), simplex(l, c, u),
                         simplex(c, r, u), simplex(r, b, u)))
            if i:
                slit.add(simplex(right[i - 1], a, l))
        tetrahedra.extend(cells)
    slit.add(simplex(n, hubs[0], left[0]))
    slit.add(simplex(right[p - 2], hubs[p - 1], s))
    return tetrahedra, slit


def assemble(cells, slit, cap):
    faces = defaultdict(list)
    for t, cell in enumerate(cells):
        for f, vertex in enumerate(cell):
            faces[tuple(v for v in cell if v != vertex)].append((t, f))
    assert all(len(faces[triangle]) == 2 for triangle in slit)
    assert all(1 <= len(occ) <= 2 for occ in faces.values())
    tri = regina.Triangulation3()
    index = [[tri.newTetrahedron() for _ in cells] for _ in range(2)]
    boundary = []
    for face, occ in faces.items():
        if len(occ) == 1:
            boundary.append((face, *occ[0]))
            continue
        (t, f), (u, g) = occ
        relabelling = regina.Perm4(*[g if i == f else cells[u].index(v)
                                     for i, v in enumerate(cells[t])])
        for sheet in range(2):
            target = sheet ^ int(face in slit)
            index[sheet][t].join(f, index[target][u], relabelling)
    if not cap:
        return tri, index

    # Index the true boundary edges before adding the cap. Two sheets can
    # have identical projected labels on different lifted edges.
    incident = defaultdict(list)
    cone_faces = []
    for sheet in range(2):
        for face, t, f in boundary:
            base = index[sheet][t]
            positions = [cells[t].index(v) for v in face]
            cone_id = len(cone_faces)
            cone_faces.append((base, f, positions))
            for i, j in combinations(range(3), 2):
                edge = base.edge(positions[i], positions[j]).index()
                incident[edge].append((cone_id, 3-i-j, face))
    cones = [tri.newTetrahedron() for _ in cone_faces]
    for cone, (base, f, positions) in zip(cones, cone_faces):
        cone.join(3, base, regina.Perm4(*positions, f))
    for occ in incident.values():
        (t, f, source), (u, g, target) = occ
        mapping = [g if i == f else target.index(source[i]) for i in range(3)]
        cones[t].join(f, cones[u], regina.Perm4(*mapping, 3))
    return tri, index


def verify(k, choices):
    p = len(choices) + 1
    if p < 3 or k < 9 or any(j < 1 or j > k for j in choices):
        raise ValueError("use at least two chosen blocks, k >= 9, and 1 <= choice <= k")
    cells, slit = build_input(k, choices)
    ball, index = assemble(cells, slit, cap=False)
    assert ball.size() == (6*k + 26)*p - 16 and ball.isBall()
    assert ball.countBoundaryTriangles() == 4*p*(k + 1)

    # A rooted boundary chart names its sites. The decoder is given only
    # the boundary names and the unmarked ball, not the names of its centres.
    boundary_name = {}
    for tet, cell in zip(index[0] + index[1], cells + cells):
        for i, name in enumerate(cell):
            v = tet.vertex(i)
            if v.isBoundary():
                assert boundary_name.setdefault(v.index(), name) == name
    decoded = {}
    for v in ball.vertices():
        if v.isBoundary() or v.buildLink().countVertices() != 8:
            continue
        adjacent = set()
        for emb in v.embeddings():
            t = emb.simplex()
            adjacent.update(boundary_name[u.index()] for u in (t.vertex(i) for i in range(4))
                            if u.isBoundary())
        slots = sorted(tuple(map(int, z[1:].split("_"))) for z in adjacent
                       if z.startswith("u"))
        block = slots[0][0]
        assert all(i == block for i, _ in slots)
        positions = {j for _, j in slots}
        if "north" in adjacent:
            positions.add(0)
        if "south" in adjacent:
            positions.add(k + 1)
        start = min(positions)
        assert positions == {start, start + 1, start + 2} and block not in decoded
        decoded[block] = start + 1
    assert [decoded[i] for i in range(p - 1)] == choices and len(decoded) == p - 1
    sphere, _ = assemble(cells, slit, cap=True)
    assert sphere.size() == (10*k + 30)*p - 16 and sphere.isSphere()
    return ball.size(), sphere.size()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("alphabet", type=int)
    parser.add_argument("choices", type=int, nargs="+")
    args = parser.parse_args()
    b, n = verify(args.alphabet, args.choices)
    print(f"Recovered every station. Regina recognized the {b}-tetrahedron ball "
          f"and the {n}-tetrahedron sphere.")
