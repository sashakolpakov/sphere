"""Build and decode mixed edge-star words and transverse grids of flagged spheres."""

from collections import defaultdict
from itertools import combinations, pairwise, product

from verify_negative_cost_simplicial_joins import native


def cell(*vertices):
    return tuple(sorted(vertices))


def cycle_edges(cycle):
    return list(pairwise(cycle + cycle[:1]))


def seed(d, split):
    body = {
        cell(a, b, x, y)
        for a, b in cycle_edges(list(range(4)))
        for x, y in cycle_edges(list(range(4, 4 + d)))
    }
    if split is not None:
        edge = (2, split)
        new = 4 + d
        for tet in list(body):
            if set(edge) <= set(tet):
                body.remove(tet)
                for end in edge:
                    body.add(cell(*(set(tet) - {end}), new))
    return body, (0, 1, 4, 5)


def oriented_rim(body, flag):
    a, b, x, y = flag
    around = defaultdict(set)
    for tet in body:
        if a in tet and b in tet:
            v, w = set(tet) - {a, b}
            around[v].add(w)
            around[w].add(v)
    order = [x, y]
    while True:
        (v,) = around[order[-1]] - {order[-2]}
        if v == x:
            break
        order.append(v)
    assert len(order) == len(around) and all(len(a) == 2 for a in around.values())
    return order


def stack(letters, offsets):
    d = len(oriented_rim(*letters[0]))
    fresh = iter(range(d + len(letters) + 1, 10**9))
    rim = list(range(d))
    result = set()
    expected = []
    for i, ((body, flag), shift) in enumerate(zip(letters, offsets, strict=True)):
        a, b = flag[:2]
        order = oriented_rim(body, flag)
        assert len(order) == d
        renaming = {a: d + i, b: d + i + 1}
        renaming.update({v: rim[(k + shift) % d] for k, v in enumerate(order)})
        for v in sorted(set().union(*body) - renaming.keys()):
            renaming[v] = next(fresh)
        original = {cell(*(renaming[v] for v in tet)) for tet in body}
        portals = (d + i, d + i + 1)
        result.update(t for t in original if not set(portals) <= set(t))
        expected.append(original)
    axis = (d, d + len(letters))
    result.update(cell(*axis, x, y) for x, y in cycle_edges(rim))
    return (result, (*axis, 0, 1)), expected


def read(output, size_lo, expected):
    body, flag = output
    a, b = flag[:2]
    rim = oriented_rim(body, flag)
    d = len(rim)
    stack_body = {tet for tet in body if not {a, b} <= set(tet)}
    faces = defaultdict(list)
    for tet in stack_body:
        for tri in combinations(tet, 3):
            faces[tri].append(tet)
    cones = {}
    for x in set().union(*stack_body) - set(rim):
        disk = {cell(x, y, z) for y, z in cycle_edges(rim)}
        if disk <= faces.keys():
            cones[x] = disk
    assert all(len(faces[t]) == 1 for t in cones[a] | cones[b])
    (first,) = faces[next(iter(cones[a]))]
    shores = [(0, a, set()), (len(stack_body), b, stack_body)]
    for x, disk in cones.items():
        if x in (a, b):
            continue
        visited = {first}
        todo = [first]
        while todo:
            tet = todo.pop()
            for tri in combinations(tet, 3):
                if tri not in disk:
                    for neighbour in faces[tri]:
                        if neighbour not in visited:
                            visited.add(neighbour)
                            todo.append(neighbour)
        shores.append((len(visited), x, visited))
    shores.sort()
    assert all(v - u >= d for (u, _, _), (v, _, _) in pairwise(shores))
    decoded = []
    cur, tip, old = shores[0]
    while cur < len(stack_body):
        (nxt, other, later), = [
            item for item in shores if size_lo - d <= item[0] - cur < size_lo
        ]
        assert old < later
        cap = {cell(tip, other, y, z) for y, z in cycle_edges(rim)}
        decoded.append((later - old) | cap)
        cur, tip, old = nxt, other, later
    assert decoded == expected


def main():
    d = 7
    letters = [seed(d, s) for s in [None, 6, None, 7, 8]]
    word, parts = stack(letters, [0, 1, 5, 3, 6])
    read(word, 4 * d, parts)
    assert native(word[0]).size() == len(word[0])

    for k, l in product((2, 3), repeat=2):
        rows = []
        for j in range(l):
            donors = [seed(d, 6 + ((i + j) % 3)) for i in range(k)]
            row, parts = stack(donors, [0] * k)
            read(row, 4 * d + 4, parts)
            body, (a, b, x, y) = row
            rows.append((body, (x, y, a, b)))
        grid, parts = stack(rows, [0] * l)
        read(grid, len(rows[0][0]), parts)
        n, h = 4 * d + 4, 4
        N = k * l * (n - d - h + 1) + l * (d - 1) + k * (h - 1) + 1
        tri = native(grid[0])
        assert tri.size() == N
        print(f"{k} by {l}: decoded {k*l} input letters, sphere on {N} tetrahedra")


if __name__ == "__main__":
    main()
