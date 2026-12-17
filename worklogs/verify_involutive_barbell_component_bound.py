"""Test the reflected component pins against the exact Schreier graph cohomology."""

from collections import Counter

from verify_four_comparisons_for_paired_doublets import components, compose, cycles, inverse
from verify_order_three_planar_barbell_fibres import binary_rank


def cycle_types(total, minimum=1):
    if total == 0:
        yield ()
    for length in range(minimum, total + 1):
        for tail in cycle_types(total - length, length):
            yield (length,) + tail


def clock_of_type(lengths):
    clock = []
    for length in lengths:
        first = len(clock)
        clock.extend(range(first + 1, first + length))
        clock.append(first)
    return clock


def involutions(points, reading):
    if not points:
        yield reading.copy()
        return
    i, *rest = points
    yield from involutions(rest, reading)
    for j in rest:
        reading[i], reading[j] = j, i
        yield from involutions([k for k in rest if k != j], reading)
        reading[i], reading[j] = i, j


def schreier_betti(x, y, z):
    # In the target graph, pull back each source x- or z-edge to a binary chain.
    # Fundamental cycles on EACH source component give every normal-closure row.
    d = len(x)
    xi, yi = inverse(x), inverse(y)
    edges = []
    for i in range(d):
        edges.append((i, x[i], 1 << i))
        j = i
        chain = 0
        for letter in (2, -1, 2, 1, -2):
            if letter < 0:
                j = (xi if letter == -1 else yi)[j]
            chain ^= 1 << (j + (d if abs(letter) == 2 else 0))
            if letter > 0:
                j = (x if letter == 1 else y)[j]
        assert j == z[i]
        edges.append((i, j, chain))
    adj = [[] for _ in range(d)]
    for i, j, chain in edges:
        adj[i].append((j, chain))
        adj[j].append((i, chain))
    paths = [None] * d
    for root in range(d):
        if paths[root] is not None:
            continue
        paths[root] = 0
        todo = [root]
        while todo:
            i = todo.pop()
            for j, chain in adj[i]:
                if paths[j] is None:
                    paths[j] = paths[i] ^ chain
                    todo.append(j)
    return d + 1 - binary_rank(paths[i] ^ chain ^ paths[j] for i, j, chain in edges)


def check(x, y, coverage):
    if len(set(components(x, y))) != 1:
        return
    d = len(x)
    t = compose(inverse(x), y)
    z = compose(inverse(t), compose(y, t))
    a, b = compose(y, z), compose(x, z)
    c = compose(z, compose(inverse(b), z))
    p = compose(a, compose(b, inverse(a)))
    cube = compose(a, compose(a, a))
    assert compose(p, c) == cube and compose(y, compose(c, y)) == inverse(p)
    page_count = len(set(components(x, z)))
    clock_cycles = len(cycles(x))
    page_defect = 2 * page_count + d - clock_cycles - len(cycles(z)) - len(cycles(b))
    assert page_defect >= 0 and page_defect % 2 == 0
    if page_defect:
        return
    node = components(c, y)
    single_map = components(p, c)
    assembly = components(a, y)
    face = components(cube)
    port = components(cube, y)
    reflected_maps = {u for i, u in enumerate(single_map) if single_map[y[i]] == u}
    reflected_nodes = {node[u] for u in reflected_maps}
    reflected_faces = {u for i, u in enumerate(face) if face[y[i]] == u}
    reflected = 0
    pin_rows = []
    for orbit in cycles(a):
        i = orbit[0]
        row = (1 << node[i]) ^ (1 << node[a[i]]) ^ (1 << node[a[a[i]]])
        for j in orbit + [y[j] for j in orbit]:
            assert row == (1 << node[j]) ^ (1 << node[a[j]]) ^ (1 << node[a[a[j]]])
        if y[i] in orbit:
            reflected += 1
            fixed_faces = {face[j] for j in orbit} & reflected_faces
            assert len(fixed_faces) == 1
            representative = fixed_faces.pop()
            assert node[representative] in reflected_nodes and row == 1 << node[representative]
            pin_rows.append(row)
            if len(orbit) % 3 == 0:
                coverage['split reflected cycle'] += 1
    fixed_sheets = sum(i == j for i, j in enumerate(y))
    assert reflected == len(reflected_faces) == fixed_sheets
    assert binary_rank(pin_rows) <= len(reflected_maps)
    k, v, e, o = (len(set(index)) for index in (node, assembly, port, single_map))
    r = len(reflected_maps)
    assert 2 * k == o + r and 2 * e == len(set(face)) + fixed_sheets
    twice_genus = 2 * o + d - len(cycles(p)) - len(cycles(c)) - len(set(face))
    assert twice_genus >= 0 and twice_genus % 2 == 0
    graph_rank = e - k - v + 1
    assert graph_rank >= 0
    beta = schreier_betti(x, y, z)
    assert graph_rank + twice_genus // 2 <= beta + clock_cycles - page_count
    if clock_cycles == 1:
        direct = d - binary_rank((1 << i) ^ (1 << t[i]) ^ (1 << z[i]) for i in range(d))
        assert beta == direct
    coverage['full' if clock_cycles == 1 else 'nonfull'] += 1
    coverage['disconnected page'] += page_count > 1
    coverage['positive component genus'] += twice_genus > 0
    coverage['positive graph rank'] += graph_rank > 0


if __name__ == '__main__':
    counts = Counter()
    for degree in range(1, 9):
        for lengths in cycle_types(degree):
            x = clock_of_type(lengths)
            for y in involutions(list(range(degree)), list(range(degree))):
                check(x, y, counts)
    assert all(counts[field] > 0 for field in (
        'full', 'nonfull', 'disconnected page', 'split reflected cycle',
        'positive component genus', 'positive graph rank',
    ))
    for label, count in counts.items():
        print(f'{label}: {count:,}')
