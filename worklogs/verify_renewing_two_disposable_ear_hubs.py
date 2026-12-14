"""Restore a hub material for each numerical interval after eight successive ear joins."""

from collections import Counter, defaultdict
from functools import partial
from itertools import permutations, product

import networkx as nx
from verify_crossed_ear_portal import (
    cap_word,
    check_numerical_rail,
    incident_faces,
    prepare_ear,
    residual_disks,
    sphere_chart,
    switch_ears,
)
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_private_axis_radial_print import material
from verify_repeated_radial_splices import R, blowup, cycle, images, link_data


def four_intervals(roots, n):
    return [f"q{(z + 2) % n}" for z in roots]


def split_hub(tri, names, hub, inside, outside):
    link, inc, labels = link_data(tri, names[hub])

    def direction(guard):
        hits = {
            t.vertex(i).index()
            for t in link.triangles()
            for i in range(3)
            if labels[t.vertex(i).index()] == names["m"]
            and any(labels[t.vertex(j).index()] == names[guard] for j in range(3))
        }
        (point,) = hits
        return point

    first, second = ({direction(s) for s in group} for group in (inside, outside))
    assert first.isdisjoint(second)
    dual = nx.DiGraph()
    for e in link.edges():
        a, b = [em.simplex().index() for em in e.embeddings()]
        for x, y in ((a, b), (b, a)):
            weight = dual.get_edge_data(x, y, default={}).get("capacity", 0)
            dual.add_edge(x, y, capacity=weight + 1)
    for t in link.triangles():
        corners = {t.vertex(j).index() for j in range(3)}
        if corners & first:
            dual.add_edge("in", t.index(), capacity=link.countEdges() + 1)
        if corners & second:
            dual.add_edge(t.index(), "out", capacity=link.countEdges() + 1)
    size, (left, _) = nx.minimum_cut(dual, "in", "out")
    flags, degree = set(), Counter()
    for e in link.edges():
        if sum(em.simplex().index() in left for em in e.embeddings()) != 1:
            continue
        em = e.embedding(0)
        i = em.simplex().index()
        p = inc.facetPerm(i)
        flags.add((inc.simpImage(i), p[em.edge()], p[3]))
        degree.update(e.vertex(j).index() for j in range(2))
    assert len(flags) == size and set(degree.values()) == {2}
    changed = R.Triangulation3(tri)
    bridge = blowup(changed, names[hub], flags)
    table = images(tri, changed, {i: [(i, range(4))] for i in range(tri.size())})
    out = {k: next(iter(table[v])) for k, v in names.items() if len(table[v]) == 1}
    for name, guards in (("L", inside), ("R", outside)):
        candidates = []
        for i in (0, 1):
            material_id = changed.tetrahedron(bridge).vertex(i).index()
            out["candidate"] = material_id
            if all(incident_faces(changed, out, ("m", "candidate", g)) for g in guards):
                candidates.append(material_id)
        (out[hub + name],) = candidates
    del out["candidate"]
    return changed, out, size


def facets_at_pole(tri, names, hub):
    by_edge = defaultdict(list)
    for face in tri.triangles():
        corners = material(face)
        if len(set(corners)) == 3 and {names[hub], names["m"]} <= set(corners):
            j = corners.index(names[hub])
            by_edge[face.edge(j).index()].append((face.index(), j))
    return by_edge


def fuse(tri, names, a, b):
    left, right = (facets_at_pole(tri, names, h) for h in (a, b))
    for side in left.keys() & right.keys():
        for (i, u), (j, v) in product(left[side], right[side]):
            changed = R.Triangulation3(tri)
            if not changed.move02(changed.triangle(i), u, changed.triangle(j), v):
                continue
            table = images(
                tri, changed, {i: [(i, range(4))] for i in range(tri.size())}
            )
            state = {n: next(iter(table[z])) for n, z in names.items()}
            assert all(len(s) == 1 for s in table.values())
            bridge = changed.tetrahedron(changed.size() - 1)
            c, d = [
                next(k for k in range(4) if bridge.vertex(k).index() == z)
                for z in (state[a], state[b])
            ]
            edge = bridge.edge(c, d)
            assert edge.degree() == 2
            if not changed.hasCollapseEdge(edge):
                continue
            out = local_move(changed, state, partial(changed.collapseEdge, edge))
            assert out and out[a] == out[b] and changed.size() == tri.size()
            assert len(true_edges(changed, out["m"], out[a])) == 1
            return changed, out
    raise AssertionError(f"no collapsible bridge for {a},{b}")


def audit(tri, names, n, history, hubs=None):
    assert tri.isValid() and tri.isClosed()
    compact = R.Triangulation3(tri)
    compact.simplify()
    assert compact.isSphere()
    pairs = [(x + 1, y + 1) for x, y in history]
    check_numerical_rail(tri, names, n, pairs, pairs[-1])
    residual_disks(tri, names)
    if hubs is not None:
        a, b = sorted(history[-1])
        used = {v for pair in history for v in pair}
        wanted = [set(), set()]
        for r in range(0, n, 3):
            if r not in used:
                wanted[int(a < r < b)].update((f"q{r}", f"q{r + 2}"))
        assert names[hubs[0]] != names[hubs[1]]
        assert all(len(true_edges(tri, names["m"], names[h])) == 1 for h in hubs)
        assert any(
            all(
                all(incident_faces(tri, names, ("m", h, g)) for g in guards)
                for h, guards in zip(order, wanted)
            )
            for order in permutations(hubs)
        )


def cap_pair(tri, names, x, y, paths):
    for r in (x, y):
        names = prepare_ear(tri, names, (f"q{r}", f"q{r + 1}", f"q{r + 2}"))
    tri, names = switch_ears(tri, names, f"q{x + 1}", f"q{y + 1}")
    for path in paths:
        try:
            filled, labels = cap_word(tri, names, "m", ("middle", *path))
        except AssertionError:
            continue
        filled, labels = cap_word(filled, labels, "t", ("middle", f"q{x + 1}"))
        return filled, labels
    raise AssertionError("no compatible slope")


def verify():
    n = 48
    rim = [f"q{i}" for i in range(n)]
    open_rim = [v for i, v in enumerate(rim) if i % 3 != 1]
    triangles = [(rim[i], rim[i + 1], rim[i + 2]) for i in range(0, n, 3)]
    triangles.extend(("H", x, y) for x, y in cycle(open_rim))
    tri, names = sphere_chart(rim, triangles)
    history = []
    for x, y, path in [
        (0, 24, ("q0", "H", "q24")),
        (12, 36, ("q12", "H", "q24", "q1", "q0", "H", "q36")),
    ]:
        tri, names = cap_pair(tri, names, x, y, [path])
        history.append((x, y))
        audit(tri, names, n, history)
    guards = four_intervals([0, 12, 24, 36], n)
    tri, names, k0 = split_hub(tri, names, "H", guards[:2], guards[2:])
    tri, names, k1 = split_hub(tri, names, "HL", guards[:1], guards[1:2])
    tri, names, k2 = split_hub(tri, names, "HR", guards[2:3], guards[3:])
    hubs = ["HLR", "HRR"]
    tri, names = fuse(tri, names, "HLR", "HRL")
    tri, names = fuse(tri, names, "HRR", "HLL")
    audit(tri, names, n, history, hubs)
    print(f"two joins, split lengths {k0, k1, k2}, {tri.size()} tetrahedra")

    for x, y in ((6, 30), (18, 42), (3, 27), (9, 33), (15, 39), (21, 45)):
        a, b = history[-1]
        guards = (a, b, a + 2, b + 2)
        paths = (
            (f"q{x}", p, f"q{g}", f"q{a + 1}", f"q{j}", h, f"q{y}")
            for p, h in permutations(hubs)
            for g, j in permutations(guards, 2)
        )
        tri, names = cap_pair(tri, names, x, y, paths)
        intervals = sorted((a, b, x, y))
        guards = four_intervals(intervals, n)
        groups = {h: [] for h in hubs}
        for r, g in zip(intervals, guards):
            (owner,) = [h for h in hubs if incident_faces(tri, names, ("m", h, g))]
            groups[owner].append((r, g))
        lengths = []
        children = {}
        for h in hubs:
            (s, g), (t, j) = groups[h]
            tri, names, size = split_hub(tri, names, h, [g], [j])
            lengths.append(size)
            children[s], children[t] = h + "L", h + "R"
        new = []
        for old in (a, b):
            h = children[old]
            j = children[intervals[intervals.index(old) - 1]]
            tri, names = fuse(tri, names, h, j)
            new.append(h)
        hubs = new
        history.append((x, y))
        audit(tri, names, n, history, hubs)
        print(f"{len(history)} joins, split lengths {lengths}, {tri.size()} tetrahedra")


if __name__ == "__main__":
    verify()
