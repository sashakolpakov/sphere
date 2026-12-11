"""Measure the angular positions of two end-at-M half pillows on a native rear turn."""

from collections import deque

from verify_local_meridian_fan_edits import R
from verify_sparse_rear_hub_reset import detached_chart, mark_vertices, path_pillow


def reroute(mesh, w, path, faces):
    assert len(path) == 5 and len(faces) == 4
    carriers = []
    for face in faces:
        emb = face.embedding(0)
        carriers.append((emb.tetrahedron(), emb.vertices()[3]))

    def cut(i):
        return path_pillow(
            mesh, w, path[i:i + 3], [tet.triangle(k) for tet, k in carriers[i:i + 2]]
        )

    first = cut(0)
    first_carriers = [
        (edge.embedding(0).tetrahedron(), edge.embedding(0).vertices())
        for edge in first
    ]
    second = cut(2)
    return [
        *(tet.edge(R.Edge3.edgeNumber[p[0]][p[1]]) for tet, p in first_carriers),
        *second,
    ]


def native(n, green):
    mesh, rows, marks, dormant = detached_chart(n, green, detach=reroute)
    trail = mark_vertices(marks)
    row = rows[f'mount {green + 1}']
    mount, rear = row.vertex(0), row.vertex(1)
    dirs = {
        t.edge(R.Edge3.edgeNumber[0][1]).index()
        for name, t in rows.items() if name.startswith('mount ')
    }
    assert len(dirs) == 1 and trail.count(mount.index()) == 1 and rear.index() not in trail
    axis = mesh.edge(next(iter(dirs)))
    assert {axis.vertex(i).index() for i in range(2)} == {rear.index(), mount.index()}
    at = trail.index(mount.index())
    tips = {trail[at - 1], trail[at + 1]}
    assert len(tips) == 2
    around = []
    for emb in axis.embeddings():
        p = emb.vertices()
        around.append(emb.tetrahedron().vertex(p[2]).index())
    assert all(around.count(v) == 1 for v in tips)
    i, j = [around.index(v) for v in tips]
    separation = min(abs(i-j), len(around)-abs(i-j))

    def cuff_stars(side):
        return {
            em.tetrahedron().index()
            for i in range(2,6)
            for em in rows[f'{side} {i}'].edge(5).embeddings()
        }

    front = rows['front 8']
    front_poles = {front.vertex(i).index() for i in (0, 1)}
    banned = {
        t.index()
        for t in mesh.tetrahedra()
        if {t.vertex(i).index() for i in range(4)} & front_poles
    }
    starts = cuff_stars('front') - banned
    goals = cuff_stars('rear') - banned
    distance = dict.fromkeys(starts, 1)
    queue = deque(starts)
    while queue:
        i = queue.popleft()
        if i in goals:
            break
        t = mesh.tetrahedron(i)
        for k in range(4):
            j = t.adjacentTetrahedron(k).index()
            if j not in banned and j not in distance:
                distance[j] = 1 + distance[i]
                queue.append(j)
    else:
        raise ValueError("No front-pole-free face path")
    assert mesh.isValid() and all(t.isSphere() for t in mesh.triangulateComponents())
    assert len(dormant) == n - 8
    return len(marks), axis.degree(), separation, distance[i]


if __name__ == '__main__':
    fixtures = (
        (24, 12, 10, 14), (36, 17, 15, 19), (40, 27, 19, 23),
        (64, 32, 30, 34), (128, 64, 62, 67), (256, 128, 126, 130),
    )
    for n, green, gap, chambers in fixtures:
        result = native(n, green)
        assert result == (48, n + 4, gap, chambers), result
        print(n, green, result, flush=True)
