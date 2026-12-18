"""Build the fixed-degree recoding as lists of simplices and count every edge."""

from collections import Counter, deque
from itertools import combinations

from regina import engine as regina


def zigzag(vertices):
    ends = deque(vertices)
    left = True
    while len(ends) > 3:
        if left:
            yield ends[-1], ends[0], ends[1]
            ends.popleft()
        else:
            yield ends[-2], ends[-1], ends[0]
            ends.pop()
        left = not left
    yield tuple(ends)


def verify(tri):
    n, v = tri.size(), tri.countVertices()
    p = regina.Triangulation3(tri)
    p.subdivide()
    p.subdivide()
    m, e = p.size(), p.countEdges()
    assert m == 576*n and e == 680*n+4*v
    sizes = Counter({4: 432*n, 6: 192*n, 8: 36*n, 12: 16*n})
    for edge in tri.edges():
        sizes[4*edge.degree()] += 4
    assert Counter(edge.degree() for edge in p.edges()) == sizes
    for k in sizes:
        rotations = {frozenset(tuple(sorted((a+t) % k for a in triangle))
                               for triangle in zigzag(range(k))) for t in range(k)}
        assert len(rotations) >= k//2
    next_inner = m+p.countVertices()
    tet_vertices = [{t.vertex(i).index() for i in range(4)} for t in p.tetrahedra()]
    edges, faces, tetrahedra = Counter(), Counter(), set()
    for edge in p.edges():
        outer = [emb.simplex().index() for emb in edge.embeddings()]
        k = len(outer)
        assert len(set(outer)) == k and k >= 4 and k % 2 == 0
        assert all(len(tet_vertices[t] & tet_vertices[outer[i-1]]) == 3 for i,t in enumerate(outer))
        inner = list(range(next_inner, next_inner+k))
        next_inner += k
        triangles = list(zigzag(inner))
        for i in range(k):
            triangles.append((outer[i], outer[(i+1) % k], inner[i]))
            triangles.append((outer[i], inner[i], inner[i-1]))
        for j in range(2):
            cone = m+edge.vertex(j).index()
            for triangle in triangles:
                simplex = tuple(sorted((*triangle, cone)))
                assert simplex not in tetrahedra
                tetrahedra.add(simplex)
                edges.update(combinations(simplex, 2))
                faces.update(combinations(simplex, 3))
    assert set(faces.values()) == {2}
    profile = Counter(edges.values())
    assert profile == {4: 14504*n+4*v, 5: 2720*n+16*v, 6: 2624*n-32*v, 9: 2304*n}
    assert len(tetrahedra) == 18016*n-16*v and sum(j*t for j,t in profile.items()) == 6*len(tetrahedra)
    incidence = {}
    for (a, b), degree in edges.items():
        if degree == 9:
            incidence.setdefault(a, set()).add(b)
            incidence.setdefault(b, set()).add(a)
    low = {x for x, neighbours in incidence.items() if len(neighbours) == 4}
    high = incidence.keys()-low
    assert low == set(range(m)) and all(len(incidence[x]) >= 8 for x in high)
    assert high == set(range(m, m+p.countVertices()))
    recovered = {frozenset(x-m for x in incidence[t]) for t in low}
    assert recovered == set(map(frozenset, tet_vertices))
    print(f'{n} input tetrahedra, {v} vertices, {len(tetrahedra)} output tetrahedra:', sorted(profile.items()))


if __name__ == '__main__':
    verify(regina.Example3.threeSphere())
    verify(regina.Example3.simplicialSphere())
