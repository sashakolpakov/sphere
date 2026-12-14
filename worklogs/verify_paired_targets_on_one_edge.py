"""Read pairs of target positions from true vertices on one oriented edge."""

from collections import Counter, defaultdict
from itertools import permutations

from verify_independent_book_page_cuts import rim_edges
from verify_local_meridian_fan_edits import R, join


def make_table(cells):
    tri = R.Triangulation3()
    facets = defaultdict(list)
    for cell in cells:
        tetra = tri.newTetrahedron()
        for side in range(4):
            key = frozenset(cell[:side] + cell[side + 1 :])
            facets[key].append((tetra, cell, side))
    boundary = {}
    for key, pair in facets.items():
        if len(pair) == 1:
            boundary[key] = pair[0]
        else:
            left, right = pair
            join(left, right)
    return tri, boundary


def cut_pocket(cells, tip, poles, guard, next_id):
    current = next(row for row in cells if set(row) == {tip, *poles, guard})
    private = []
    for old in (guard, *poles):
        new = next_id + len(private)
        private.append(new)
        cells.remove(current)
        replacements = [
            tuple(new if corner == victim else corner for corner in current)
            for victim in current
        ]
        cells.extend(replacements)
        current = replacements[current.index(old)]
    cells.remove(current)
    return [tip, *private]


def host(targets):
    pairs = len(targets) // 2
    assert pairs > 0 and sorted(targets) == list(range(2 * pairs))
    rim = list(range(10, 10 + 9 * pairs))
    cells = [
        (*poles, *edge)
        for poles in rim_edges((0, 1, 2, 3))
        for edge in rim_edges(rim)
    ]
    next_id = rim[-1] + 1
    pockets = []
    for index in range(0, len(rim), 3):
        tip = rim[index]
        poles = [next_id, next_id + 1]
        next_id += 2
        for old, fresh in zip((2, 3), poles, strict=True):
            for row in [row for row in cells if tip in row and old in row]:
                cells.remove(row)
                for victim in (old, tip):
                    cells.append(tuple(fresh if x == victim else x for x in row))
        guards = [rim[index + 1]]
        if index >= 6 * pairs:
            guards.append(rim[index - 1])
        for guard in guards:
            pockets.append(cut_pocket(cells, tip, poles, guard, next_id))
            next_id += 3

    tri, boundary = make_table(cells)
    seams = []
    for source_id, target_id in enumerate(targets):
        source = pockets[2 * pairs + source_id]
        target = pockets[target_id].copy()
        if source_id % 2 == 0:
            target[1], target[2] = target[2], target[1]
        vertex_map = dict(zip(source, target, strict=True))
        faces = []
        for omit in source:
            key = frozenset(source) - {omit}
            left, row, missing = boundary[key]
            right, other, gap = boundary[frozenset(vertex_map[v] for v in key)]
            gluing = [
                gap if j == missing else other.index(vertex_map[v])
                for j, v in enumerate(row)
            ]
            left.join(missing, right, R.Perm4(*gluing))
            faces.append((left.index(), missing))
        seams.append(faces)
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    assert tri.size() == 92 * pairs and tri.homology().isFree(2 * pairs)
    seam_vertices = []
    for faces in seams:
        triangles = [tri.tetrahedron(i).triangle(j) for i, j in faces]
        assert len({f.index() for f in triangles}) == 4
        assert len({f.edge(k).index() for f in triangles for k in range(3)}) == 6
        verts = {f.vertex(k).index() for f in triangles for k in range(3)}
        assert len(verts) == 4
        for i, prior in enumerate(seam_vertices):
            assert len(prior & verts) == int(i // 2 == len(seam_vertices) // 2)
        seam_vertices.append(verts)
    return tri, (cells.index((0, 1, rim[0], rim[1])), (0, 1, 2, 3))


def read(tri, flag):
    index, (p, q, a, b) = flag
    tetra = tri.tetrahedron(index)
    rim = []
    for _ in range(tetra.edge(p, q).degree()):
        rim.append(tetra.vertex(a).index())
        gluing = tetra.adjacentGluing(a)
        tetra = tetra.adjacentTetrahedron(a)
        p, q, a, b = [gluing[i] for i in (p, q, b, a)]
    assert (tetra.index(), (p, q, a, b)) == flag
    groups = len(rim) // 9
    sites = rim[::3]
    assert len(rim) == 9 * groups and len(set(rim[1::3] + rim[2::3])) == 6 * groups
    sources = sites[2 * groups :]
    rank = {vertex: i for i, vertex in enumerate(sources)}
    assert len(rank) == groups
    return tuple(rank[v] for v in sites[: 2 * groups])


def check(targets):
    tri, (tetra, corners) = host(targets)
    signature, iso = tri.isoSigDetail()
    rebuilt = R.Triangulation3.fromIsoSig(signature)
    flag = iso.simpImage(tetra), tuple(iso.facetPerm(tetra)[v] for v in corners)
    recovered = read(rebuilt, flag)
    assert all(recovered[pos] == i // 2 for i, pos in enumerate(targets))
    return recovered


if __name__ == "__main__":
    cases = Counter(check(p) for p in permutations(range(4)))
    assert len(cases) == 6 and set(cases.values()) == {4}
    assert check((3, 0, 4, 1, 5, 2)) == (0, 1, 2, 0, 1, 2)
    print("All six named pair assignments recovered after relabelling.")
