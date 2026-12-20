"""Test sparse comparison contraction and the dual transposition criterion."""

from collections import defaultdict

from verify_primitive_dihedral_walk import cyclic_order


def rank(words):
    pivots = {}
    for word in words:
        row = 0
        for x in word:
            row ^= 1 << abs(x)
        while row:
            j = row.bit_length()
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return len(pivots)


def components(vertices, edges):
    seen = set(vertices)
    adjacent = defaultdict(set)
    for a, b in edges:
        adjacent[a].add(b)
        adjacent[b].add(a)
    while seen:
        todo = [min(seen)]
        part = set()
        while todo:
            v = todo.pop()
            if v not in seen:
                continue
            seen.remove(v)
            part.add(v)
            todo.extend(adjacent[v])
        yield part


def swap(p, a, b):
    return tuple(b if x == a else a if x == b else x for x in p)


def chart(rotations, internal):
    # Contract at the least available edge, dropping loops.
    order = list(map(list, rotations))
    for e in sorted(internal):
        i, j = [
            next(i for i, r in enumerate(order) if a in r) for a in (2 * e, 2 * e + 1)
        ]
        if i == j:
            order[i].remove(2 * e)
            order[i].remove(2 * e + 1)
        else:

            def rest(index, dart):
                u = order[index]
                k = u.index(dart)
                return u[k + 1 :] + u[:k]

            order[i] = rest(i, 2 * e) + rest(j, 2 * e + 1)
            order[j] = []
    successor = {}
    degree = 0
    for cycle in order:
        if cycle:
            degree += 1
            successor.update(zip(cycle, cycle[1:] + cycle[:1], strict=True))
    assert successor
    assert (
        len(
            list(
                components(
                    successor, [(u, u ^ 1) for u in successor] + list(successor.items())
                )
            )
        )
        == 1
    )
    faces = list(components(successor, [(u, successor[u ^ 1]) for u in successor]))
    assert degree - len(successor) // 2 + len(faces) == 2
    return successor


def check(n, stars, edges, expected, defect=0):
    darts = range(2 * len(edges))
    rotation = {}
    excess = 0
    for star in stars:
        rotation.update(zip(star, star[1:] + star[:1], strict=True))
        p = tuple(range(n))
        for i in star:
            p = swap(p, *edges[i // 2])
        assert p == tuple(range(n))
        active = [edges[d // 2] for d in star]
        excess += len(star) // 2 - n + len(list(components(range(n), active)))
    assert excess == defect
    assert set(rotation) == set(darts)
    dual = {i: rotation[i ^ 1] for i in darts}
    around = []
    name = {}
    for i in darts:
        if i in name:
            continue
        j = i
        order = []
        while j not in name:
            name[j] = len(around)
            order.append(j)
            j = dual[j]
        assert i == j
        around.append(order)
    assert len(around) - len(edges) + len(stars) == 2

    pairs = [(name[2 * i], name[2 * i + 1]) for i in range(len(edges))]
    assert all(a != b for a, b in pairs)
    assert len({tuple(sorted(pair)) for pair in pairs}) == len(pairs)
    match = {0: tuple(range(n))}
    for _ in around:
        for (u, v), edge in zip(pairs, edges, strict=True):
            if u in match:
                match[v] = swap(match[u], *edge)
            if v in match:
                match[u] = swap(match[v], *edge)
    assert len(match) == len(around)
    for (u, v), edge in zip(pairs, edges, strict=True):
        assert swap(match[u], *edge) == match[v]

    for x in range(n):
        left = chart(
            around, [i for i, (u, v) in enumerate(pairs) if match[u][x] == match[v][x]]
        )
        for dart in left:
            y = match[name[dart]][x]
            right = chart(around, [i for i, e in enumerate(edges) if y not in e])
            assert right[dart] == left[dart]

    generators = []
    ident = {}
    for x in range(n):
        for part in components(
            range(len(around)), [(u, v) for u, v in pairs if match[u][x] == match[v][x]]
        ):
            gen = len(generators) + 1
            generators.append((x, match[min(part)][x] + n))
            for v in part:
                ident[x, v] = gen
    words = []
    for u, v in pairs:
        a, b = [x for x in range(n) if match[u][x] != match[v][x]]
        words.append((ident[a, u], -ident[b, v], ident[b, u], -ident[a, v]))
    reached = {0}
    while len(reached) < 2 * n:
        j = next(
            i for i, (a, b) in enumerate(generators) if (a in reached) != (b in reached)
        )
        words.append((j + 1,))
        reached.update(generators[j])
    assert len(generators) - rank(words) == expected
    if expected == 0:
        assert cyclic_order(set(range(1, len(generators) + 1)), words) == 1


def doubled(order):
    m = len(order)
    edges = []
    middle = []
    for i in range(m):
        edges.extend([(i, i + 1)] * 2 + [(i, m + 1)] * 2)
        middle.append([8 * i + j for j in (3, 1, 7, 5)])
    first = [8 * i + j for i in order for j in (0, 2)]
    last = [8 * i + j for i in reversed(order) for j in (4, 6)]
    check(m + 2, [first, last, *middle], edges, m - 1)


if __name__ == "__main__":
    cycle = [[0, 2, 4, 6], [7, 5, 3, 1]]
    check(3, cycle, [(0, 1), (1, 2), (0, 1), (0, 2)], 0)
    check(2, cycle, [(0, 1)] * 4, 2, defect=2)
    doubled([0, 1, 2])
    doubled([3, 0, 2, 4, 1])
    print(
        "Verified synchronized contractions, both ranks and the passing square group."
    )
