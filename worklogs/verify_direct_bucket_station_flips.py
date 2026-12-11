"""Mark one current bucket edge and retire its spatial station with a zero-cost 4–4 flip."""

from itertools import pairwise
from random import Random

from verify_local_meridian_fan_edits import R, join
from verify_sparse_bucket_mount_split import split_bucket


def glue(mesh, tetrahedra, exterior):
    created, interior = [], {}
    for labels in tetrahedra:
        tet = mesh.newTetrahedron()
        created.append(tet)
        for k in range(4):
            key = frozenset(labels[:k] + labels[k + 1 :])
            slot = (tet, labels, k)
            if key in exterior:
                join(slot, exterior.pop(key))
            elif key in interior:
                join(slot, interior.pop(key))
            else:
                interior[key] = slot
    assert not exterior and not interior
    return created


def initial_join(n):
    mesh = R.Triangulation3()
    rows = [
        (p, q, i, (i + 1) % n)
        for i in range(n)
        for p, q in ((-2, -1), (-1, -3), (-3, -2))
    ]
    cells = glue(mesh, rows, {})
    top = {i: cells[3 * i] for i in range(n)}
    rail = [(cells[3 * i + 1].index(), 2, 3) for i in range(n)]
    assert mesh.isSphere() and mesh.size() == 3 * n
    return mesh, top, rail


def local_edge(tet, a, b):
    return tet.edge(R.Edge3.edgeNumber[a][b])


def vertex_ids(tet):
    return [tet.vertex(k).index() for k in range(4)]


def outside_occurrence(mesh, ref, removed):
    i, a, b = ref
    tet = mesh.tetrahedron(i)
    edge = local_edge(tet, a, b)
    source = tet.vertex(a)
    for emb in edge.embeddings():
        cell, perm = emb.tetrahedron(), emb.vertices()
        if cell.index() not in removed:
            u, v = perm[0], perm[1]
            if cell.vertex(u) != source:
                u, v = v, u
            return cell, u, v
    raise ValueError("The tracked edge has no carrier outside the flip.")


def retire(mesh, top, watch, g):
    stations = sorted(top)
    previous = stations[stations.index(g) - 1]
    left, right = top[previous], top[g]
    p, w, a, x = vertex_ids(left)
    p2, w2, x2, b = vertex_ids(right)
    assert (p2, w2, x2) == (p, w, x)
    down = right.adjacentGluing(1)
    lower = right.adjacentTetrahedron(1)
    d = lower.vertex(down[1]).index()
    assert len({p, w, d, a, x, b}) == 6
    pg = local_edge(right, 0, 2)
    star = {e.tetrahedron().index() for e in pg.embeddings()}
    assert pg.degree() == len(star) == 4
    tags = vertex_ids(lower)
    receipt = (lower.index(), tags.index(x), tags.index(d))
    kept = [outside_occurrence(mesh, ref, star) for ref in [*watch, receipt]]
    boundary = {}
    for i in star:
        tet = mesh.tetrahedron(i)
        for j in range(4):
            other, perm = tet.adjacentTetrahedron(j), tet.adjacentGluing(j)
            if other.index() not in star:
                labels = vertex_ids(other)
                k = perm[j]
                labels[k] = None
                key = frozenset(labels[:k] + labels[k + 1 :])
                assert key not in boundary
                boundary[key] = other, labels, k
    assert len(boundary) == 8
    for other, _, k in boundary.values():
        other.unjoin(k)
    for i in sorted(star, reverse=True):
        mesh.removeTetrahedronAt(i)
    del top[g]
    t, lower, _, _ = glue(
        mesh, [(p, w, a, b), (p, d, a, b), (x, w, a, b), (x, d, a, b)], boundary
    )
    top[previous] = t
    assert t.adjacentTetrahedron(1) == lower and mesh.isSphere()
    return [(cell.index(), u, v) for cell, u, v in kept], previous


def schedule(n, order, block_size):
    mesh, top, rail = initial_join(n)
    tracked, changes, outer = [], [], []
    for time, g in enumerate(order, 1):
        assert g in top and len(top) >= 4
        before = mesh.size()
        all_edges, previous = retire(mesh, top, [*rail, *tracked], g)
        rail, tracked = all_edges[:n], all_edges[n:]
        assert mesh.size() == before
        active = top[previous]
        lower = active.adjacentTetrahedron(1)
        perm = active.adjacentGluing(1)
        p, w = active.vertex(0).index(), active.vertex(1).index()
        d = lower.vertex(perm[1]).index()
        axis1 = active.edge(0)
        axis2 = local_edge(lower, perm[0], perm[1])
        assert axis1.degree() == axis2.degree() == len(top) == n - time
        eligible = {
            frozenset((t.vertex(2).index(), t.vertex(3).index())) for t in top.values()
        }
        closing = [
            edge
            for edge in mesh.edges()
            if {edge.vertex(j).index() for j in (0, 1)} == {w, d}
        ]
        present = {
            frozenset(
                emb.tetrahedron().vertex(emb.vertices()[i]).index() for i in (2, 3)
            )
            for edge in closing
            for emb in edge.embeddings()
        }
        outer.append((len(closing), len(eligible - present)))
        if time % block_size == 0 and time < len(order):
            rows = {str(i): t.index() for i, t in top.items()}
            mesh, rows, all_edges, stats = split_bucket(
                mesh, rows, [*rail, *tracked], p, d
            )
            rail, tracked = all_edges[:n], all_edges[n:]
            top = {int(i): mesh.tetrahedron(k) for i, k in rows.items()}
            changes.append(stats)
    # Recover the colour word in spatial order from the oriented rail, the set of
    # receipt edges, and the ordered list of at most ceil(len(order)/block_size) buckets.
    rr = [
        (mesh.tetrahedron(i).vertex(a).index(), mesh.tetrahedron(i).vertex(b).index())
        for i, a, b in rail
    ]
    assert (
        all(t == u for (_, t), (u, _) in pairwise([*rr, rr[0]]))
        and len({v for v, _ in rr}) == n
    )
    associations = {
        mesh.tetrahedron(i).vertex(a).index(): mesh.tetrahedron(i).vertex(b).index()
        for i, a, b in tracked
    }
    poles = [associations[rr[g][0]] for g in order[::block_size]]
    assert len(set(poles)) == len(poles) and len(associations) == len(order)
    word = [poles.index(associations[v]) for v, _ in rr if v in associations]
    assert (
        word == [order.index(g) // block_size for g in sorted(order)]
        and mesh.isSphere()
    )
    assert mesh.size() == 3 * n + sum(x["net"] for x in changes)
    return mesh, changes, outer, word


if __name__ == "__main__":
    order = list(range(2, 58, 3))
    Random(17).shuffle(order)
    for block in (len(order), 4):
        mesh, changes, outer, word = schedule(60, order, block)
        print(
            "batch",
            block,
            "tetrahedra",
            mesh.size(),
            "splits",
            changes,
            "outer (directions, missing rows)",
            outer,
            "spatial word",
            word,
            flush=True,
        )
    compact = list(range(37))
    Random(17).shuffle(compact)
    mesh, changes, outer, word = schedule(40, compact, 4)
    print("adjacent stations", mesh.size(), changes, outer[-1], word, flush=True)
