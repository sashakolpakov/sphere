"""Recover the actual signed words of a four-involution table using two matchings."""

from collections import Counter, deque
from itertools import combinations
from random import Random

from verify_neutral_letter_orders import build

COLOURS = range(4)
ORDERS = [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)]


def canonical(word):
    assert word
    both = word, [-v for v in word[::-1]]
    return min(tuple(w[h:] + w[:h]) for w in both for h in range(len(w)))


def shifts(first, second, side, desired):
    stack = deque([(first, second, [])])
    while stack:
        a, b, moves = stack.popleft()
        if (a, b)[side] == desired and not (a, b)[1 - side]:
            return moves
        if len(moves) == 3:
            continue
        for i, L in enumerate([a, b]):
            if not L:
                continue
            for start in [0, -1]:
                u = [list(a), list(b)]
                y = u[i].pop(start)
                u[1 - i].insert(0 if start == 0 else len(u[1 - i]), y)
                stack.append((*u, moves + [(i, start)]))
    raise AssertionError("three moves insufficient")


def named_tree(moves):
    v = len(moves[0])
    root = 0
    queue = [root]
    seen = {root}
    tree = {}
    cycle = [(root, i) for i in COLOURS]
    marks = {x: int(x[1] % 2 == 0) for x in cycle}
    sides = {root: 0}
    for a in queue:
        for e, g in enumerate(moves):
            b = g[a]
            if b in seen:
                continue
            seen.add(b)
            queue.append(b)
            sides[b] = 1 - sides[a]
            tree[a, e] = b
            tree[b, e] = a
            k = cycle.index((a, e))
            side = marks.pop((a, e))
            L = list(ORDERS[e][:: 1 if sides[a] == side else -1])

            # First entry is the predecessor port in the current full cycle.
            def trace(c, a=a, e=e):
                v = a
                while (v, c) in tree:
                    v = tree[v, c]
                    c, e = e, c
                return v, c

            while trace(L[0]) != cycle[k - 1]:
                L = L[1:] + L[:1]
            assert trace(L[2]) == cycle[(k + 1) % len(cycle)]
            cycle[k : k + 1] = [(b, h) for h in L]
            for j, h in enumerate(L):
                marks[b, h] = side if j == 1 else 1 - side
    assert len(queue) == v and len(cycle) == 2 * (v + 1)
    return tree, sides, cycle, marks


def partner(tree, u, e, h):
    while (u, h) in tree:
        u = tree[u, h]
        h, e = e, h
    return u, h, e


def noncrossing(order, match):
    todo = []
    for x in order:
        if todo and todo[-1] == x:
            todo.pop()
        else:
            todo.append(match[x])
    assert not todo


def expanded(moves):
    tree, sides, cycle, marks = named_tree(moves)
    M = len(cycle)
    before = [[] for _ in cycle]
    after = [[] for _ in cycle]
    lists = []
    mate = {}
    for k, (u, e) in enumerate(cycle):
        L = list(ORDERS[e][:: 1 if sides[u] == marks[u, e] else -1])

        def ext(h, u=u, e=e):
            return partner(tree, u, e, h)

        for _ in range(3):
            if ext(L[0])[:2] == cycle[k - 1]:
                break
            L = L[1:] + L[:1]
        assert ext(L[0])[:2] == cycle[k - 1]
        assert ext(L[2])[:2] == cycle[(k + 1) % M]
        for h in L:
            mate[u, e, h] = ext(h)
        w = [(u, e, h) for h in L]
        lists.append([w, []] if marks[u, e] == 0 else [[w[0], w[2]], [w[1]]])
    for h in range(2):
        noncrossing([z for pair in lists for z in pair[h]], mate)
    shore = {}
    angles = {}
    for k, (u, e) in enumerate(cycle):
        v = moves[e][u]
        if (marks[u, e], u) > (marks[v, e], v):
            continue
        shore[u, e] = 0
        shore[v, e] = 1
        a, b = lists[k]
        angles[u, e] = angles[v, e] = [slot[2] for slot in b + a]
    for k, (u, e) in enumerate(cycle):
        desired = [(u, e, h) for h in angles[u, e]]
        for t, (i, start) in enumerate(shifts(*lists[k], shore[u, e], desired)):
            old = lists[k][i].pop(start)
            far = mate[old]
            here = ("r", k, t, i)
            there = ("r", k, t, 1 - i)
            mate[here] = far
            mate[far] = here
            mate[there] = old
            mate[old] = there
            other = lists[k][1 - i]
            neutral = ("r", k, t)
            if start == 0:
                before[k].append(neutral)
                other.insert(0, old)
            else:
                after[k].insert(0, neutral)
                other.append(old)
        assert lists[k][shore[u, e]] == desired
    gaps = [after[k - 1] + before[k] for k in range(M)]
    assert max(map(len, gaps)) <= 6 and sum(map(len, gaps)) <= 3 * (M // 2)
    return tree, shore, cycle, lists, gaps, mate


def check(moves):
    tree, sides, cycle, lists, gaps, mate = expanded(moves)
    M = len(cycle)
    n = M // 2
    first = [p for p in cycle if sides[p] == 0]
    second = [p for p in cycle if sides[p] == 1]
    assert len(first) == len(second) == n
    perm = [second.index((moves[e][u], e)) for u, e in first]
    assert sorted(perm) == list(range(n))
    reconstructed = dict(tree)
    for i, (u, e) in enumerate(first):
        v, f = second[perm[i]]
        assert e == f
        reconstructed[u, e] = v
        reconstructed[v, e] = u
    assert all(
        reconstructed[v, e] == w for e, g in enumerate(moves) for v, w in enumerate(g)
    )
    # Slot numbering at the two copies, after applying the one permutation.
    num = {}
    labels = []
    for g in gaps:
        for y in g:
            for i in range(2):
                num[(*y, i)] = len(labels)
            labels.append(0)
    for i, x in enumerate(first):
        y = second[perm[i]]
        for p, q in zip(
            lists[cycle.index(x)][0], lists[cycle.index(y)][1], strict=True
        ):
            assert p[2] == q[2]
            num[p] = num[q] = len(labels)
            labels.append(i + 1)
    match = []
    pairs = []
    for h in range(2):
        order = []
        for k, g in enumerate(gaps):
            order.extend([(*y, h) for y in g] + lists[k][h])
        noncrossing(order, mate)
        assert sorted(num[y] for y in order) == list(range(len(labels)))
        m = {num[y]: num[mate[y]] for y in order}
        assert all(x != m[x] and m[m[x]] == x for x in m)
        match.append(m)
        pairs.append([(x, y) for x, y in m.items() if x < y])
    p, q = match
    left = set(p)
    got = []
    while left:
        x = next(iter(left))
        word = []
        while x in left:
            left.remove(x)
            if labels[x]:
                word.append(labels[x])
            x = q[x]
            left.remove(x)
            if labels[x]:
                word.append(-labels[x])
            x = p[x]
        if word:
            got.append(canonical(word))
    expect = []
    for e, f in combinations(COLOURS, 2):
        left = set(range(len(moves[0])))
        while left:
            u = next(iter(left))
            word = []
            while u in left:
                for h in [e, f]:
                    left.remove(u)
                    if (u, h) not in tree:
                        w = moves[h][u] if sides[u, h] else u
                        word.append((1 - 2 * sides[u, h]) * (first.index((w, h)) + 1))
                    u = moves[h][u]
            expect.append(canonical(word))
    assert Counter(got) == Counter(expect)
    assert sum(map(len, got)) == 3 * n
    A = [[] if sides[u, e] else [M + first.index((u, e))] for u, e in cycle]
    B = [
        [] if not sides[u, e] else [M + perm.index(second.index((u, e)))]
        for u, e in cycle
    ]
    output = build(A, B, [len(g) for g in gaps] + [3] * n, *pairs)
    assert len(output[0]) <= 16 * n


def main():
    rng = Random(316)
    for m in [1, 2, 4, 7, 11, 29, 101]:
        for _ in range(4):
            a = list(range(m))
            rng.shuffle(a)
            b = [a[x - 1] for x in range(m)]
            moves = []
            for g in [a, b, rng.sample(range(m), m), rng.sample(range(m), m)]:
                moves.append([m + y for y in g] + [g.index(x) for x in range(m)])
            check(moves)
    print(
        "All paired triples, noncrossing orders, signed returns and recoveries verified."
    )


if __name__ == "__main__":
    main()
