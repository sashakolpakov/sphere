"""Check the path-distance obstruction on one-vertex spheres from joins of cycles."""

from collections import defaultdict, deque
from itertools import combinations

from verify_vertex_merge import insert_arch


def join_triangulation(k):
    cycle = [(i, (i + 1) % k) for i in range(k)]
    triangle = list(combinations((k, k + 1, k + 2), 2))
    tets = sorted(tuple(sorted(a + b)) for a in cycle for b in triangle)
    sides = defaultdict(list)
    for t, vertices in enumerate(tets):
        for f in range(4):
            sides[vertices[:f] + vertices[f + 1:]].append((t, f))
    gluing = [None] * (4 * len(tets))
    for (t, f), (u, h) in sides.values():
        chart = tuple(h if i == f else tets[u].index(v) for i, v in enumerate(tets[t]))
        gluing[4*t + f] = u, chart
        gluing[4*u + h] = t, tuple(chart.index(i) for i in range(4))
    return tets, sides, gluing


def distance_from_stars(adjacent, sources, targets):
    distance = {u: 0 for u in sources}
    queue = deque(sources)
    while queue:
        u = queue.popleft()
        if u in targets:
            return distance[u]
        for v in adjacent[u]:
            if v not in distance:
                distance[v] = distance[u] + 1
                queue.append(v)
    raise ValueError("Disconnected vertex link")


def verify(k):
    tets, sides, gluing = join_triangulation(k)
    labels = [v for vertices in tets for v in vertices]
    supports = {(i, i + 1, k): i for i in range(k - 1)}
    supports[k - 1, k, k + 1] = k - 1
    supports[k - 2, k, k + 1] = k
    supports[k - 1, k + 1, k + 2] = k + 1
    modified = set()
    for face, i in supports.items():
        t, f = sides[face][0]
        x, y = tets[t].index(i), tets[t].index(i + 1)
        z = next(v for v in face if v not in (i, i + 1))
        gluing = insert_arch(gluing, t, f, x, y)
        _, back = gluing[-4]
        labels.extend((z, z, tets[t][back[2]], tets[t][back[3]]))
        modified.update(combinations(face, 2))
    assert len(gluing) == 4 * (4*k + 2)

    adjacent = []
    for t in range(len(gluing) // 4):
        for a in range(4):
            neighbors = []
            for f in range(4):
                if a != f:
                    u, chart = gluing[4*t + f]
                    neighbors.append(4*u + chart[a])
            adjacent.append(neighbors)
    assert all(abs(labels[u] - labels[v]) <= 1
               for u, neighbors in enumerate(adjacent) for v in neighbors)

    stars = defaultdict(set)
    for t, vertices in enumerate(tets):
        for a, b in combinations(range(4), 2):
            i, j = vertices[a], vertices[b]
            stars[i, j, 0].add(4*t + a)
            stars[i, j, 1].add(4*t + b)

    total = 0
    path_bound = 0
    for i in range(k - 2):
        for j in (k + 1, k + 2):
            assert (i, j) not in modified
            distance = distance_from_stars(adjacent, stars[i, j, 0], stars[i, j, 1])
            assert distance >= j - i
            total += distance
            path_bound += j - i
    assert path_bound == (k - 2) * (k + 6)
    return total


if __name__ == "__main__":
    for k, expected in [(4, 70), (6, 178), (8, 322), (16, 1258),
                        (32, 4858), (64, 18970)]:
        total = verify(k)
        assert total == expected
        print(f"k={k}, tetrahedra={4*k + 2}, protected endpoint distance={total}")
