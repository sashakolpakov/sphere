"""Check colour separation against dual regions and the returned cap rotations."""

from collections import defaultdict
from math import atan2

from register_cut_order import _connected_parts, _orbits, crossing_order


def planar_map(points, edges):
    heads = defaultdict(list)
    for u, v in edges:
        heads[u].append(v)
        heads[v].append(u)
    across, rotate, pole = {}, {}, {}
    for u, ns in heads.items():
        x, y = points[u]
        ns.sort(key=lambda v: atan2(points[v][1] - y, points[v][0] - x))
        for i, v in enumerate(ns):
            d = u, v
            across[d] = v, u
            rotate[d] = u, ns[(i + 1) % len(ns)]
            pole[d] = u
    return across, rotate, pole


def in_one_region(across, rotate, pole, colour):
    faces = list(_orbits({d: rotate[across[d]] for d in across}))
    face_of = {d: i for i, cycle in enumerate(faces) for d in cycle}
    adjacent = [set() for _ in faces]
    touched = set()
    for d in across:
        if pole[d] in colour:
            a, b = face_of[d], face_of[across[d]]
            adjacent[a].add(b)
            adjacent[b].add(a)
            touched.add(a)
    if not touched:
        return True
    seen = set()
    stack = [next(iter(touched))]
    while stack:
        f = stack.pop()
        if f not in seen:
            seen.add(f)
            stack.extend(adjacent[f] - seen)
    return touched <= seen


def check_cap(across, rotate, pole, order):
    adj, rot, at = across.copy(), rotate.copy(), pole.copy()
    for i, a in enumerate(order):
        b = across[a]
        u, v = ('cap0', i), ('cap1', i)
        adj[a], adj[u], adj[b], adj[v] = u, a, v, b
        at[u], at[v] = 'cap0', 'cap1'
        rot[u] = 'cap0', (i - 1) % len(order)
        rot[v] = 'cap1', (i + 1) % len(order)
    faces = sum(1 for _ in _orbits({d: rot[adj[d]] for d in adj}))
    components = sum(1 for _ in _connected_parts(adj, rot))
    assert len(set(at.values())) - len(adj) // 2 + faces == 2 * components


def check(points, edges):
    across, rotate, pole = planar_map(points, edges)
    counts = [0, 0]
    for mask in range(1, 2**len(points) - 1):
        one = {i for i in range(len(points)) if mask >> i & 1}
        zero = set(points) - one
        admissible = True
        for part in _connected_parts(across, rotate):
            adj = {d: across[d] for d in part}
            rot = {d: rotate[d] for d in part}
            admissible &= in_one_region(adj, rot, pole, zero)
            admissible &= in_one_region(adj, rot, pole, one)
        ends = {d for d in across if pole[d] in zero and pole[across[d]] in one}
        order = crossing_order(across, rotate, pole, one, ends)
        assert (order is not None) == admissible
        if admissible:
            assert set(order) == ends and len(order) == len(ends)
            check_cap(across, rotate, pole, order)
        counts[int(admissible)] += 1
    return counts


if __name__ == '__main__':
    # A rim separates its centre from the pendant vertex outside.
    wheel = {0: (0, 0), 1: (1, 0), 2: (0, 1), 3: (-1, 0), 4: (0, -1), 5: (2, 0)}
    rim = [(1, 2), (2, 3), (3, 4), (4, 1)]
    wheel_edges = rim + [(0, i) for i in range(1, 5)] + [(1, 5)]
    grid = {3*y+x: (x, y) for y in range(3) for x in range(3)}
    grid_edges = [(i, j) for i in grid for j in grid if i < j
                  and sum(abs(a-b) for a, b in zip(grid[i], grid[j])) == 1]
    separate = {**wheel, 6: (4, 0), 7: (5, 0), 8: (4, 1)}
    triangle = [(6, 7), (7, 8), (8, 6)]
    for points, edges in ((wheel, wheel_edges), (grid, grid_edges),
                          (separate, wheel_edges + triangle)):
        rejected, accepted = check(points, edges)
        print(f'{len(points)} poles, {accepted} admissible, {rejected} separated by a colour cycle')
