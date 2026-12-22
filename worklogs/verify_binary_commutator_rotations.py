"""Check the binary commutator transfer, including erasures and reverse decoding."""

from collections import Counter
from itertools import product

from verify_half_turn_group import actual
from verify_uniform_eight_cycle import eliminate, perm


def equations(m):
    # At a vertex use ends 0,1 (out) and 2,3 (in), in pair order.
    for j, turns in enumerate(m):
        a = Counter(turns)
        if len(a) == 3:
            for i in (1, 2, 3):
                yield 4 * j, 4 * j + i, 0
        else:
            twin = max(a, key=a.get)
            for i in range(4):
                yield 4 * j + i, 4 * j + (i ^ twin), 1


def colours(m, edge, walks):
    g = [[] for _ in edge]
    for x, y, t in equations(m):
        g[x].append((y, t))
        g[y].append((x, t))
    for i, n in Counter(s for _, row in walks for s in row).items():
        if n == 3:
            g[i].append((edge[i], 1))
    h = {}
    for i in range(len(g)):
        if i in h:
            continue
        h[i] = 0
        queue = [i]
        for x in queue:
            for y, t in g[x]:
                if y not in h:
                    h[y] = h[x] ^ t
                    queue.append(y)
                elif h[y] != h[x] ^ t:
                    return None
    return h


def rotations(m, edge, walks, h, missing, augment):
    # Slots are pairs (end, family). Return turns, not graph edges,
    # are the involution for the local rotation test.
    mate = {}
    orders = {i: [] for i in edge if i not in missing}
    for a, row in walks:
        for i in row:
            mate[i, a] = (i ^ m[i // 4][a], a)
            orders[i].append(a)
    for i, u in orders.items():
        u.sort(reverse=bool(h[i]))

    for i, u in orders.items():
        if edge[i] is not None and len(u) == 2 and i < edge[i]:
            orders[edge[i]] = u[::-1]

    def components(j):
        active = {i for i in range(4 * j, 4 * j + 4) if i in orders}
        parts = []
        while active:
            ends = [active.pop()]
            for i in ends:
                for a in orders[i]:
                    w, _ = mate[i, a]
                    if w in active:
                        active.remove(w)
                        ends.append(w)
            parts.append(ends)
        return parts

    if augment:
        for j in range(len(m)):
            ends = [min(p) for p in components(j)]
            for i, x in zip(ends, ends[1:] + ends[:1]):
                a = 3 + 2 * i
                y = edge[i]
                orders[i].extend((a, a + 1))
                orders[y][:0] = [a + 1, a]
                mate[y, a] = y, a + 1
                mate[y, a + 1] = y, a
                mate[i, a + 1] = x, 3 + 2 * x
                mate[x, 3 + 2 * x] = i, a + 1

    rot = {}
    for i, u in orders.items():
        if edge[i] is not None:
            w = orders[edge[i]][::-1]
            assert len(u) == len(w)
            assert not u or any(u == w[j:] + w[:j] for j in range(len(w)))
        for x, y in zip(u, u[1:] + u[:1]):
            rot[i, x] = i, y
    assert len(rot) <= 28 * len(m)
    for j in range(len(m)):
        parts = components(j)
        if augment:
            assert len(parts) == 1
        for part in parts:
            todo = {(i, a) for i in part for a in orders[i]}
            if not todo:
                assert not augment
                continue
            size, count = len(todo), 0
            while todo:
                count += 1
                x = next(iter(todo))
                while x in todo:
                    assert mate[mate[x]] == x
                    todo.remove(x)
                    x = rot[mate[x]]
            assert count + len(part) == 2 + size // 2


def decode(m, known, missing):
    while missing:
        for i, a in missing.items():
            x = i ^ m[i // 4][a]
            while x in known:
                y = known[x]
                x = y ^ m[y // 4][a]
            if missing[x] == a:
                assert x != i
                known[i], known[x] = x, i
                del missing[i]
                del missing[x]
                break
        else:
            raise AssertionError("No forced edge")
    return known


def prune(walks, m, edge):
    missing = {}
    while True:
        counts = Counter(s for _, row in walks for s in row)
        i = next((i for i in counts if counts[i] == 1), None)
        if i is None:
            break
        a, row = next(w for w in walks if i in w[1])
        walks.remove((a, row))
        missing[i] = missing[edge[i]] = a
    known = {i: x for i, x in edge.items() if i not in missing}
    assert decode(m, known, missing.copy()) == edge
    return missing


def circuits(m, edge, family, ends):
    ends = set(ends)
    while ends:
        x = min(ends)
        row = set()
        while x in ends:
            y = edge[x]
            row.update((x, y))
            ends.difference_update((x, y))
            x = y ^ m[y // 4][family]
        yield family, row


def example(v, cuts, initial):
    q = len(v) // 2
    b = tuple((i + q) % (2 * q) for i in range(2 * q))
    original = actual(v, b, 0)
    assert len(original) == 2 * q
    eliminate(original, 2 * q)
    edge = {}
    for x, y in enumerate(v):
        s, t = 4 * (x % q) + x // q, 4 * (y % q) + 2 + y // q
        edge[s], edge[t] = t, s
    m = [[2, 3, 1] for _ in range(q)]
    walks = [
        (a, row)
        for a in range(3)
        for _, row in circuits(m, edge, a, edge)
        if a == 0 or 0 not in row
    ]
    assert len(walks) == q + 1
    assert (colours(m, edge, walks) is not None) == initial
    if cuts:
        temp = walks.copy()
        prune(temp, m, edge)
        assert colours(m, edge, temp) is None
    for j, a in cuts:
        old = next(row for f, row in walks if f == a and 4 * j in row)
        assert set(range(4 * j, 4 * j + 4)) <= old
        for r in (1, 2, 3):
            if r != m[j][a]:
                m[j][a] = r
                new = list(circuits(m, edge, a, old))
                if len(new) == 2:
                    walks.remove((a, old))
                    walks.extend(new)
                    break
        else:
            raise AssertionError("No split")
    missing = prune(walks, m, edge)
    h = colours(m, edge, walks)
    assert h is not None
    rotations(m, edge, walks, h, missing, True)


def main():
    valid = 0
    for turns in product((1, 2, 3), repeat=3):
        m = [turns]
        for bits in product((0, 1), repeat=4):
            if all(bits[i] ^ bits[j] == t for i, j, t in equations(m)):
                rotations(
                    m,
                    dict.fromkeys(range(4)),
                    [(a, set(range(4))) for a in range(3)],
                    bits,
                    {},
                    False,
                )
                valid += 1
    print("Local matching and order checks", valid)
    example(perm(10, (0, 6, 7, 8, 5, 1, 2), (3, 4, 9)), [], False)
    example(
        perm(14, (0, 8, 10, 13), (1, 11, 12, 2, 3, 4, 7), (5, 6)),
        [(2, 1), (2, 2), (4, 0)],
        False,
    )
    print("Normal generation, decoding and augmented rotations verified.")


if __name__ == "__main__":
    main()
