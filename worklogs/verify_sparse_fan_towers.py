"""Build sparse path-over-rim balls, split their actual links, and fold seam ladders."""

from collections import defaultdict
from itertools import combinations, pairwise
from random import Random

from verify_backed_meridian_fan_splits import cycle_edges, solid
from verify_distinct_pole_seam import ball, endpoints


def ladder(left, right, tip):
    faces = []
    for (a, b), (c, d) in pairwise(list(zip(left, right, strict=True))):
        faces.extend(((a, b, c), (b, d, c)))
    faces.append((left[-1], right[-1], tip))
    return faces


def sparse_tower(heights, pole):
    rim = list(range(len(heights)))
    old = rim
    cells = []
    for j, (u, v) in enumerate(pairwise(pole), 1):
        kept = [x for x in old if heights[x] >= j]
        assert len(kept) >= 3
        cells.extend([u, v, a, b] for a, b in cycle_edges(kept))
        pos = {x: i for i, x in enumerate(old)}
        for a, b in cycle_edges(kept):
            stop = pos[b] if pos[a] < pos[b] else len(old) + pos[b]
            skipped = [old[i % len(old)] for i in range(pos[a] + 1, stop + 1)]
            for x, y in pairwise(skipped):
                cells.extend(([u, a, x, y], [pole[-1], a, x, y]))
        old = kept
    assert len(cells) == sum(heights) + 2 * (len(rim) - len(old))
    return cells


def sector(cells, centre, wall, into, witness):
    by_edge = defaultdict(list)
    seed = None
    for t, labels in enumerate(cells):
        if centre not in labels:
            continue
        face = [v for v in labels if v != centre]
        if into in face and witness in face:
            seed = t
        for a, b in combinations(face, 2):
            by_edge[frozenset((a, b))].append(t)
    assert seed is not None
    assert all(len(by_edge[e]) == 2 for e in wall)
    adjacency = defaultdict(list)
    for e, mates in by_edge.items():
        if len(mates) == 2 and e not in wall:
            a, b = mates
            adjacency[a].append(b)
            adjacency[b].append(a)
    reached = set()
    queue = [seed]
    while queue:
        t = queue.pop()
        if t not in reached:
            reached.add(t)
            queue.extend(adjacency[t])
    return reached


def split(cells, pole, a, b, witness, label):
    new = [("private", label, j) for j in range(len(pole) - 1)]
    parts = []
    for j, p in enumerate(pole[:-1]):
        route = [a, pole[j + 1], b]
        if j:
            route.extend((pole[j - 1], a))
        walls = {frozenset(e) for e in pairwise(route)}
        parts.append(sector(cells, p, walls, pole[j + 1], witness))
    for j, triangles in enumerate(parts):
        for t in triangles:
            cells[t][cells[t].index(pole[j])] = new[j]
    for u, v in pairwise([*pole, *reversed(new)]):
        cells.append([a, b, u, v])
    return [*new, pole[-1]]


def check_splits(n, spacing, depth):
    slots = list(range(0, n, spacing))
    pole = [("initial", j) for j in range(depth + 1)]
    cells = sparse_tower([depth if x in slots else 0 for x in range(n)], pole)
    initial = len(cells)
    fine = list(range(n))
    rear = {frozenset((a, b, pole[-1])) for a, b in cycle_edges(fine)}
    active = [(fine, slots, pole)]
    edits = 0
    while any(len(s) >= 4 for _, s, _ in active):
        face = max(active, key=lambda rec: len(rec[1]))
        active.remove(face)
        fine, slots, pole = face
        j = len(slots) // 2
        a, b = slots[0], slots[j]
        new = split(cells, pole, a, b, slots[1], edits)
        pos = fine.index(b)
        active.extend(
            (
                (fine[: pos + 1], slots[: j + 1], new),
                ([*fine[pos:], a], [*slots[j:], a], pole),
            )
        )
        edits += 1
        assert len(cells) - initial == edits * 2 * depth
        boundary = set(rear)
        physical = {frozenset(f) for tetra in cells for f in combinations(tetra, 3)}
        for fine, slots, pole in active:
            boundary.update(frozenset((a, b, pole[0])) for a, b in cycle_edges(fine))
            for x in slots:
                assert all(frozenset((u, v, x)) in physical for u, v in pairwise(pole))
        assert solid(cells) == boundary
    return initial, edits


def check_profiles():
    n, depth = 53, 9
    pole = [("layer", j) for j in range(depth + 1)]
    rng = Random(20261211)
    boundary = {
        frozenset((u, a, b))
        for u in (pole[0], pole[-1])
        for a, b in cycle_edges(range(n))
    }
    for _ in range(12):
        heights = [depth, 0, depth, 1, depth, *rng.choices(range(depth + 1), k=n - 5)]
        cells = sparse_tower(heights, pole)
        assert solid(cells) == boundary
        triangles = {frozenset(f) for tet in cells for f in combinations(tet, 3)}
        for x, h in enumerate(heights):
            assert [frozenset((a, b, x)) in triangles for a, b in pairwise(pole)] == [
                j < h for j in range(depth)
            ]


def check_merger(depth, gap):
    left = [("left", j) for j in range(depth)]
    right = [("right", j) for j in range(depth)]
    middle = list(range(gap))
    path = [*left, *middle, *reversed(right)]
    outside = [(c, a, b, "outside") for c in ("c", "d") for a, b in pairwise(path)]
    old = [("c", "d", a, b) for a, b in pairwise(path)]
    original, _ = ball([*old, *outside])
    ball([*old, ("c", "d", left[0], right[0]), *outside])
    faces = ladder(left, right, middle[0])
    faces.extend((middle[0], a, b) for a, b in pairwise([*middle[1:], right[-1]]))
    tri, _ = ball([*((c, *f) for c in ("c", "d") for f in faces), *outside])
    witnesses = {v: cell for cell in outside for v in cell if v in left or v in right}
    for j in reversed(range(depth)):
        labeled = {tet.description(): tet for tet in tri.tetrahedra()}
        vertices = []
        for v in (left[j], right[j]):
            cell = witnesses[v]
            vertices.append(labeled[str(cell)].vertex(cell.index(v)).index())
        (rung,) = (e for e in tri.edges() if endpoints(e) == set(vertices))
        assert rung.degree() == (4 if j else 2)
        assert tri.collapseEdge(rung) and tri.isBall()
    labeled = {tet.description(): tet for tet in tri.tetrahedra()}
    for j in range(depth - 1):
        edges = []
        for a, b in ((left[j], left[j + 1]), (right[j + 1], right[j])):
            cell = ("c", a, b, "outside")
            edges.append(labeled[str(cell)].edge(3).index())  # local edge 1--2
        assert edges[0] == edges[1]
    assert tri.size() - original.size() == gap - 2 * depth - 1


if __name__ == "__main__":
    check_profiles()
    print("12 nonuniform support profiles have the same prescribed front and rear fans")
    for n, s, h in ((32, 2, 1), (64, 4, 3), (120, 6, 7)):
        size, changes = check_splits(n, s, h)
        print(
            f"{n} rim slots, {n // s} active, depth {h}: {size} initial tetrahedra, {changes} backed splits"
        )
    for h in (1, 2, 4, 8, 16):
        for gap in (1, 4):
            check_merger(h, gap)
    print("10 seam ladders folded, with all surviving physical chain edges verified")
