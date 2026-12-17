"""Build the bounded-degree polygon join and check its return-word obstruction."""

from collections import Counter, defaultdict
from itertools import combinations
from math import ceil
from regina import engine as regina


def polygon(n):
    """Triangulate by alternating the two end ears."""
    first, last = 0, n - 1
    triangles = []
    while last - first > 2:
        if len(triangles) % 2:
            triangles.append((first, last - 1, last))
            last -= 1
        else:
            triangles.append((first, first + 1, last))
            first += 1
    triangles.append((first, first + 1, last))
    sides = defaultdict(list)
    for index, triangle in enumerate(triangles):
        for side in combinations(triangle, 2):
            sides[side].append(index)
    assert max(Counter(i for side, owners in sides.items() if len(owners) == 2
                       for i in side).values(), default=0) <= 2
    return sides


def recoded_join(p, q):
    sizes = p, q
    polygons = polygon(p), polygon(q)
    tri = regina.Triangulation3()
    pending = {}

    def add(vertices, face_keys):
        tet = tri.newTetrahedron()
        for opposite, key in enumerate(face_keys):
            if key not in pending:
                pending[key] = tet, opposite, vertices
                continue
            other, other_opposite, other_vertices = pending.pop(key)
            gluing = [other_opposite if i == opposite else other_vertices.index(v)
                      for i, v in enumerate(vertices)]
            tet.join(opposite, other, regina.Perm4(*gluing))

    def vertices(bank, i, j, k):
        return ((bank, i), (bank, (i+1) % sizes[bank]), (1-bank, j), (1-bank, k))

    for i in range(p):
        for j in range(q):
            ii, jj = (i+1) % p, (j+1) % q
            bank_a, = polygons[0][tuple(sorted((i, ii)))]
            bank_b, = polygons[1][tuple(sorted((j, jj)))]
            keys = [('link', 1, j, bank_a, w) for w in (ii, i)]
            keys += [('link', 0, i, bank_b, w) for w in (jj, j)]
            add(vertices(0, i, j, jj), keys)
    for bank, size in enumerate(sizes):
        for i in range(size):
            for (j, k), regions in polygons[1-bank].items():
                if len(regions) == 1:
                    continue
                for region in regions:
                    keys = [('pillow', bank, i, j, k, side) for side in (0, 1)]
                    keys += [('link', bank, i, region, w) for w in (k, j)]
                    add(vertices(bank, i, j, k), keys)
    assert not pending
    return tri


if __name__ == '__main__':
    for p, q in [(4, 4), (5, 8), (32, 32)]:
        tri = recoded_join(p, q)
        n = tri.size()
        assert n == 5*p*q - 6*(p+q)
        assert tri.isValid() and tri.isClosed() and tri.isOrientable()
        assert tri.countVertices() == p + q
        max_degree = max(e.degree() for e in tri.edges())
        assert max_degree <= 20
        assert all(len({f.edge(i).index() for i in range(3)}) == 3 for f in tri.triangles())
        if p == q == 4:
            assert tri.isSphere()
        deficit = max(0, ceil((n+1)/max_degree) - tri.countVertices() + 1)
        print(f'{p} by {q}: {n} tetrahedra, {p+q} vertices, maximum degree {max_degree}, '
              f'certified rank deficit at least {deficit}')
