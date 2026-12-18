"""Check the dart surgeries against the row ranks of the relative matchings."""

from math import comb
from random import Random

from verify_schreier_fibre_forests import bank, ct, model, orbits


def cyclic(lists):
    p = [-1] * sum(map(len, lists))
    for row in lists:
        for i, j in zip(row, row[1:] + row[:1]):
            p[i] = j
    assert sorted(p) == list(range(len(p)))
    return p


def stats(rotations, edges):
    p = cyclic(rotations)
    b = ct(p, edges)
    faces = ct(tuple(p[j] for j in edges))
    euler = len(rotations) - len(edges) // 2 + faces
    return b, faces, 2 * b - euler


def rank(rows):
    pivots = {}
    for word in rows:
        w = 0
        for e in word:
            w ^= 1 << (abs(e) - 1)
        while w and w.bit_length() in pivots:
            w ^= pivots[w.bit_length()]
        if w:
            pivots[w.bit_length()] = w
    return len(pivots)


def cut(a, b, x, y, shore):
    m = len(a)
    fixed = (b, a)[shore]
    moving = (x, y)[shore]
    rot = [[None] * 4 for _ in range(2 * m)]
    edges = []

    def join(u, uslot, v, vslot):
        d = len(edges)
        assert rot[u][uslot] is None and rot[v][vslot] is None
        rot[u][uslot], rot[v][vslot] = d, d + 1
        edges.extend([d + 1, d])

    order = [2 * ((-i) % m) + bank_id for i in range(m) for bank_id in range(2)]
    for u, v in zip(order, order[1:] + order[:1]):
        join(u, 2, v, 0)
    for role, matching in enumerate((x, y)):
        for i, j in enumerate(matching):
            if i < j:
                join(2 * i + role, 3, 2 * j + role, 3)
    for i, j in enumerate(fixed):
        if i < j:
            join(2 * i + shore, 1, 2 * j + shore, 1)

    rings = [[d for d in cell if d is not None] for cell in rot]
    b0, f0, before = stats(rings, edges)
    assert b0 == 1
    twins, split = {}, {}
    loops = 0
    for sites in orbits(fixed, moving):
        if len(sites) % 2:
            continue
        loops += 1
        i = min(sites)
        first = i
        outgoing = 1
        while True:
            u = 2 * i + shore
            d = rot[u][outgoing]
            old = rings[u]
            back = rot[u][4 - outgoing]
            h = old.index(back)
            seq = old[h:] + old[:h]
            j = seq.index(d)
            for t in (back, d):
                assert t not in twins
                twins[t] = len(edges) + len(twins)
            split[u] = [seq[: j + 1], [twins[d], *seq[j + 1 :], twins[back]]]
            i = (fixed if outgoing == 1 else moving)[i]
            outgoing = 4 - outgoing
            if i == first and outgoing == 1:
                break
    new_edges = edges + [twins[edges[d]] for d in sorted(twins, key=twins.get)]
    result = [cell for u, old in enumerate(rings) for cell in split.get(u, [old])]
    components, faces, after = stats(result, new_edges)
    assert faces == f0 + 2 * loops
    assert after == before - 2 * (loops - components + 1)
    return before, after


def check(a, b, x, y):
    r, all_rows = model(a, b, x, y)
    _, xs = bank(b, x, 0)
    _, ys = bank(a, y, len(a) // 2)
    rs = all_rows[len(xs) : len(all_rows) - len(ys)]
    assert rank(rs) == len(rs) - 1
    for shore, rows in enumerate((xs, ys)):
        before, after = cut(a, b, x, y, shore)
        assert before == len(a) - ct(r)
        assert before - after == 2 * (rank(rs + rows) - rank(rs))
        if rank(all_rows) == len(a) - 1:
            assert after == 0


def perfect(sites):
    if not sites:
        yield ()
        return
    first, *tail = sites
    for j in tail:
        for rest in perfect([i for i in tail if i != j]):
            yield ((first, j),) + rest


def extremal(m):
    a = tuple((-i) % m for i in range(m))
    b = tuple((1 - i) % m for i in range(m))
    count = 0
    for f in range(m):
        for pairs in perfect([i for i in range(m) if i != f]):
            y = list(range(m))
            for i, j in pairs:
                y[i], y[j] = j, i
            _, words = model(a, b, b, y)
            if rank(words) == m - 1:
                count += 1
    q = (m + 1) // 2
    assert count == comb(2 * q, q) // (q + 1)


def traces_after_forest():
    # The marked trace for the pivot tree of {2,3,4,5} starts on one
    # generator face and ends on a DIFFERENT generator face of its twin.
    unit = [[1], [2, 3], [3, 4], [3, 5], [6, 7]]
    long = [[2, 3, 4, -6, -1], [6, -7, 6, 1], [8, -2, 7, 1]]
    rows = unit + long
    roots = [1, 2, 6, 8]
    marked_faces = {2 * (i - 1) + side for i in roots for side in (0, 1)}
    use = [0] * 8
    arcs = {}
    binary_links = {}
    row_arcs = []
    for j, word in enumerate(rows):
        entries, exits = [], []
        for letter in word:
            h = abs(letter) - 1
            side = int(letter < 0)
            entries.append((2 * h + side, use[h]))
            exits.append((2 * h + (1 - side), use[h]))
            use[h] += 1
        steps = list(zip(exits, entries[1:] + entries[:1]))
        row_arcs.append(steps)
        arcs.update(steps)
        if 0 < j < len(unit):
            for start, end in steps:
                binary_links[start] = end
                binary_links[end] = start

    adj = [set() for _ in range(16)]
    for (a, _), (b, _) in binary_links.items():
        adj[a].add(b)
    root = {}
    for v in range(16):
        reached, stack = {v}, [v]
        while stack:
            fresh = adj[stack.pop()] - reached
            stack.extend(fresh)
            reached.update(fresh)
        rs = reached & marked_faces
        assert len(rs) == 1
        root[v] = rs.pop()

    known = {}

    def restore(a, b):
        stack = [(a, b)]
        while stack:
            i, j = stack.pop()
            if i in known:
                assert known[i] == j
                continue
            known[i], known[j] = j, i
            # The phase agrees, so an ordinal on i and j denotes the two
            # sides of a single Y traversal. The two arcs may be oriented
            # oppositely; binary_links contains both directions.
            for (face, ordinal), target in binary_links.items():
                if face == i:
                    stack.append((target[0], binary_links[j, ordinal][0]))

    g, h = row_arcs[0][0]
    restore(g[0], h[0])
    # In the three longer rows select a directed subarc to the next pivot
    # component traversal with equal direction. These are marks only.
    starts = [row_arcs[5][2][0], row_arcs[6][2][0], row_arcs[7][0][0]]
    ends = {row_arcs[5][-1][1], row_arcs[6][-1][1], row_arcs[7][-1][1]}
    pending = set(starts)
    while pending:
        before = len(pending)
        for start in list(pending):
            end = arcs[start]
            while end not in ends and end[0] in known:
                end = arcs[known[end[0]], end[1]]
            if end in ends:
                restore(root[start[0]], root[end[0]])
                pending.remove(start)
        assert len(pending) < before
    assert known == {i: i ^ 1 for i in range(16)}


def main():
    rng = Random(3479)
    for m in (3, 5, 7, 11, 17):
        a = tuple((-i) % m for i in range(m))
        b = tuple((1 - i) % m for i in range(m))
        for _ in range(30):
            ms = []
            for _bank in range(2):
                order = rng.sample(range(m), m)
                p = list(range(m))
                for i, j in zip(order[1::2], order[2::2]):
                    p[i], p[j] = j, i
                ms.append(p)
            check(a, b, *ms)
        check(a, b, b, a)
    for m in (3, 5, 7, 9):
        extremal(m)
    traces_after_forest()
    print("Verified cut permutations, ranks, Catalan inventories and cap-tree traces.")


if __name__ == "__main__":
    main()
