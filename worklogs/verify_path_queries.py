"""Recover matching pairs from labels on partial tree paths alone."""

from collections import Counter
from itertools import combinations, pairwise
from random import Random

from verify_residue_complements import cycles, from_cycles


def path(tree, x, y):
    pred = {x: None}
    todo = [x]
    for v in todo:
        if v == y:
            out = []
            while v is not None:
                out.append(v)
                v = pred[v]
            return out[::-1]
        for u in tree[v]:
            if u is not None and u not in pred:
                pred[u] = v
                todo.append(u)
    return []


def build(rotation, own, pairs):
    tree = {}
    n = len(rotation)
    for row in cycles(rotation):
        lft, r = n + row[0], 2 * n + row[0]
        tree[lft], tree[r] = [row[0]], [row[-1]]
        seq = (lft, *row, r)
        for a, v, b in zip(seq, seq[1:], seq[2:]):
            if v not in own:
                tree[~v] = [v]
            tree[v] = [a, pairs.get(v) if v in own else ~v, b]
    return tree


def cap(t, r):
    return 16 * max((1 + t) ** 2, 4**r)


def encode(tree, matching, extra=None, full=False):
    extra = extra or {}
    n = Counter()
    for i, j in matching:
        route = path(tree, ~i, ~j)
        assert route
        for a, v, b in zip(route, route[1:], route[2:]):
            n[v, tree[v].index(a)] += 1
            n[v, tree[v].index(b)] += 1
    out = {}

    def root(v, parent):
        if len(tree[v]) == 1:
            return 1
        child = sorted((root(w, v), j) for j, w in enumerate(tree[v]) if w != parent)
        (s, light), (h, _) = child
        out[v] = light
        return s + h

    start = next(v for v in tree if len(tree[v]) == 1)
    root(tree[start][0], start)
    marks = {}

    def visit(v, parent, j):
        if v not in out:
            return
        light = out[v]
        big = [i for i in range(3) if i != light]
        t = n[v, light]
        x = (sum(n[v, i] for i in big) - t) // 2
        p = tuple(n[v, i] - x for i in big)
        assert min(x, *p) >= 0 and sum(p) == t
        r = (j & -j).bit_length() - 1
        marks[v] = (
            light,
            p,
            r,
            x if full or x <= cap(t + extra.get(v, 0), r) else None,
        )
        for i, w in enumerate(tree[v]):
            if w != parent:
                visit(w, v, 1 if i == light else j + 1)

    visit(tree[start][0], start, 1)
    assert sum(m[2] for m in marks.values()) <= len(marks)
    return marks


def local_query(data, counts, terminals=None, bonus=None):
    bonus = bonus or {}
    first, final = terminals or ((0, False), (0, False))
    # Only port numbers and labels along the path.
    light, p, x, threshold = {}, {}, {}, {}
    enter, leave = {}, {}
    m = len(data)
    for v, (a, b, (slot, small, r, h)) in enumerate(data):
        enter[v], leave[v] = a, b
        light[v] = slot
        p[v] = dict(zip([i for i in range(3) if i != slot], small))
        p[v][slot] = sum(small)
        x[v], threshold[v] = h, cap(sum(small) + bonus.get(v, 0), r)
    starts = (
        [0]
        + [
            i
            for i in range(1, m)
            if leave[i - 1] == light[i - 1] or enter[i] == light[i]
        ]
        + [m]
    )
    for start, end in pairwise(starts):
        diff = {start: 0}
        for i in range(start + 1, end):
            diff[i] = diff[i - 1] + p[i - 1][leave[i - 1]] - p[i][enter[i]]
        anchors = {x[i] - diff[i] for i in diff if x[i] is not None}
        last = end - 1
        if enter[start] != light[start] and (start or not terminals):
            total = 1 if start == 0 else p[start - 1][light[start - 1]]
            anchors.add(total - p[start][enter[start]])
        if leave[last] != light[last] and (end < m or not terminals):
            total = 1 if end == m else p[end][light[end]]
            anchors.add(total - p[last][leave[last]] - diff[last])
        assert len(anchors) <= 1
        if anchors:
            val = anchors.pop()
        else:
            counts["overflow"] += 1
            W = sum(1 + p[i][light[i]] + bonus.get(i, 0) for i in diff)
            assert max(threshold[i] for i in diff) >= 8 * W
            val = 6 * W - min(diff.values())
        for i, value in diff.items():
            x[i] = val + value
    rank = first[0]
    for i in range(m):
        a, b, slot = enter[i], leave[i], light[i]
        ha = p[i][a] + (a != slot) * x[i]
        hb = p[i][b] + (b != slot) * x[i]
        if not i and first[1]:
            rank = ha - 1 - rank
        assert 0 <= rank < ha
        turn = x[i] if slot not in (a, b) else p[i][b if a == slot else a]
        if (a + 1) % 3 == b:
            if rank < ha - turn:
                return False
            arrival = ha - 1 - rank
        else:
            if rank >= turn:
                return False
            arrival = hb - 1 - rank
        rank = hb - 1 - arrival
    return arrival == (hb - 1 - final[0] if final[1] else final[0])


def query(tree, marks, i, j, counts):
    seq = path(tree, ~i, ~j)
    assert seq
    counts["queries"] += 1
    return local_query(
        [
            (tree[v].index(a), tree[v].index(b), marks[v])
            for a, v, b in zip(seq, seq[1:], seq[2:])
        ],
        counts,
    )


def test(a, b, match, red, deleted, counts):
    marks = []
    red = set(red)
    blue = set(range(len(a))) - red
    for rot, own, other in [(a, red, blue), (b, blue, red)]:
        m = encode(
            build(rot, own, dict(enumerate(match))),
            [(i, match[i]) for i in other if i < match[i]],
        )
        marks.append(m)
    pairs = {i: match[i] for i in deleted}
    while True:
        old = len(pairs)
        for k, (rot, own, other) in enumerate([(a, red, blue), (b, blue, red)]):
            tree = build(rot, own, pairs)
            for i, j in combinations(sorted(other), 2):
                if path(tree, ~i, ~j):
                    ok = query(tree, marks[k], i, j, counts)
                    assert ok == (match[i] == j)
                    if ok:
                        pairs[i], pairs[j] = j, i
        if len(pairs) == old:
            break
    assert tuple(pairs[i] for i in range(len(a))) == match
    counts["decoded"] += 1


def main():
    counts = Counter()
    rng = Random(216)
    for k in range(1, 24):
        for _ in range(3):
            chord = []
            for i in range(k):
                j = rng.randrange(2 * i + 1)
                chord = [tuple(x + 2 * (x >= j) for x in row) for row in chord] + [
                    (j, j + 1)
                ]
            red = set()
            leaves = [set(), set()]
            for row in chord:
                side = rng.randrange(2)
                leaves[side].add(rng.choice(row))
                if side == 0:
                    red.update(row)

            def rot(s, k=k):
                return from_cycles(
                    [tuple(i for i in range(2 * k) if i not in s)] + [(i,) for i in s]
                )

            test(*map(rot, leaves), from_cycles(chord), red, [], counts)
    # No initial equality. Send one full colour and recover the other.
    a = from_cycles([(0, 1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11)])
    b = from_cycles([(0, 6), (1, 7, 11, 5), (2, 9), (3, 4, 10, 8)])
    c = from_cycles([(0, 4), (1, 9), (2, 10), (3, 11), (5, 8), (6, 7)])
    for idx in combinations([i for i, j in enumerate(c) if i < j], 3):
        red = {j for i in idx for j in (i, c[i])}
        blue = set(range(12)) - red
        if all(
            len(path(build(rot, side, dict(enumerate(c))), 0, j))
            for rot, side in [(a, red), (b, blue)]
            for j in range(12)
        ):
            test(a, b, c, red, red, counts)
    # Long chain. Test both actual pairings and false queries.
    n = 420
    a = tuple((i + 1) % n for i in range(n))
    tree = build(a, set(), {})
    m = encode(tree, [(i, n - 1 - i) for i in range(n // 2)])
    for j in range(n // 2):
        for h in (n - 1 - j, j + 1):
            assert query(tree, m, j, h, counts) == (h == n - 1 - j)
    assert counts["overflow"] and counts["decoded"] > 69
    print(dict(counts))


if __name__ == "__main__":
    main()
