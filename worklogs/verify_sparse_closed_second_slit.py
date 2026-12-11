"""Open the next height-two slit in a closed sphere with a registered exterior cone."""

from itertools import pairwise

from verify_active_released_loop_caps import attach_and_register
from verify_crossed_trunk_support_switch import sphere_component
from verify_detached_cuff_corridor import next_detached_lookup
from verify_local_meridian_fan_edits import R, join
from verify_sparse_rear_hub_reset import access_chart, detached_chart


def closed_sparse_slit(mesh, rows, private, green, terminal):
    """Insert the six cells and return one occurrence of their common new spoke."""
    walls = []
    axes = []
    for rank in (private, green):
        front = mesh.tetrahedron(rows[f"front {rank}"])
        outer = front.adjacentTetrahedron(1)
        gluing = front.adjacentGluing(1)
        x, f, z, u = (
            outer.vertex(gluing[1]).index(),
            front.vertex(0).index(),
            front.vertex(1).index(),
            front.vertex(2).index(),
        )
        assert len({x, f, z, u, terminal}) == 5
        axes.append((x, f, z))
        slot = front.edge(R.Edge3.edgeNumber[1][2])
        support = {}
        for occurrence in slot.embeddings():
            tet, p = occurrence.tetrahedron(), occurrence.vertices()
            for k in (2, 3):
                face = tet.triangle(p[k])
                if {face.vertex(j).index() for j in range(3)} == {z, terminal, u}:
                    support[face.index()] = face
        (distal,) = support.values()
        walls.append(
            (
                front,
                [
                    outer.triangle(gluing[3]),
                    front.triangle(3),
                    distal,
                ],
            )
        )
    assert axes[0] == axes[1]
    records = []
    for _, sheet in walls:
        for face in sheet:
            records.append(
                [(em.tetrahedron(), em.vertices()[3]) for em in face.embeddings()]
            )
    assert len({t.triangle(k).index() for (t, k), _ in records}) == 6
    for (tet, k), _ in records:
        tet.unjoin(k)
    boundary = {}
    for pair in records:
        for tet, k in pair:
            labels = [tet.vertex(j).index() if j != k else -1 for j in range(4)]
            key = frozenset(labels[:k] + labels[k + 1 :])
            assert key not in boundary
            boundary[key] = (tet, labels, k)
    a, b = [t.vertex(2).index() for t, _ in walls]
    cycle = [tuple(sorted(face - {a})) for face in boundary if a in face]
    assert len(cycle) == 6 and all(len(edge) == 2 for edge in cycle)
    size = mesh.size()
    for u, v in cycle:
        tet = mesh.newTetrahedron()
        labels = [a, b, u, v]
        for k in range(4):
            key = frozenset(labels[:k] + labels[k + 1 :])
            side = (tet, labels, k)
            if key in boundary:
                join(side, boundary.pop(key))
            else:
                boundary[key] = side
    assert not boundary and mesh.size() == size + 6
    assert (
        mesh.isValid()
        and mesh.isOrientable()
        and mesh.isConnected()
        and mesh.isSphere()
    )
    spoke = tet.edge(R.Edge3.edgeNumber[0][1])
    assert spoke.degree() == 6
    return tet, 0, 1


def check(n, green):
    initial = access_chart(
        n, green, finish=lambda tri, p: attach_and_register(tri, p, exterior_cone=True)
    )
    mesh, rows, marks, dormant = detached_chart(n, green, initial_parts=initial)
    sphere, table = sphere_component(mesh, rows["front 8"].index())
    axes = set()
    for i in dormant:
        front = rows[f"front {i}"]
        outer = front.adjacentTetrahedron(1)
        glue = front.adjacentGluing(1)
        axes.add(outer.edge(R.Edge3.edgeNumber[glue[0]][glue[1]]).index())
    assert len(axes) == 1
    occurrences = []
    for edge in marks:
        emb = edge.embedding(0)
        occurrences.append(
            (
                sphere.tetrahedron(table[emb.tetrahedron().index()]),
                emb.vertices()[0],
                emb.vertices()[1],
            )
        )
    mapped = {name: table[t.index()] for name, t in rows.items()}
    t, start, g = next_detached_lookup(sphere, n, green, mapped)
    closed_sparse_slit(sphere, mapped, start + 4, g, t)
    path = [cell.edge(R.Edge3.edgeNumber[a][b]) for cell, a, b in occurrences]
    assert len(path) == 46 and len({e.index() for e in path}) == 46
    nodes = [{edge.vertex(k).index() for k in (0, 1)} for edge in path]
    assert all(len(u & v) == 1 for u, v in pairwise(nodes))
    assert len(set.union(*nodes)) == 47
    return sphere.size()


if __name__ == "__main__":
    for n, g in ((24, 12), (40, 27), (64, 32), (128, 64)):
        print(n, g, check(n, g), flush=True)
