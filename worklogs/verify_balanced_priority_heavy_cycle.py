"""Check a heavy owner cycle with genuinely balanced Cartesian gap priorities.

The active word is a value-band projection of the height-H construction: later ancestors
of its rightmost height-j node insert only lower ranks. This is a structural
certificate, not a growth census.
"""
from collections import Counter
from verify_upper_run_cards import donor_stages, population_labels


def priority_block(H, j, kind):
    children = {}

    def tree(lo, hi):
        if lo == hi:
            return None
        mid = lo + (hi - lo - 1) // 2
        children[mid] = (tree(lo, mid), tree(mid + 1, hi))
        return mid

    root = tree(0, H)
    left, right = children[root]
    right_left, right_right = children[right]
    order = [root]

    def preorder(v):
        if v is None:
            return []
        a, b = children[v]
        return [v, *preorder(a), *preorder(b)]

    if kind == 'left_cycle':
        order += [right, *preorder(right_right)[:j - 3], right_left, left]
        assert len(order) == j + 1
    else:
        s = kind
        order += preorder(right)[:s - 2] + [left]
        assert len(order) == s
    order += [v for v in preorder(root) if v not in order]
    assert len(set(order)) == H
    labels = [None] * H
    for level, position in enumerate(order, 1):
        labels[position] = level
    assert all(labels[v] < labels[c] for v, cs in children.items()
               for c in cs if c is not None)
    assert labels[root] == 1
    if kind == 'left_cycle':
        assert labels[right] == 2 and labels[right_left] == j
        assert labels[left] == j + 1
    else:
        assert labels[left] == kind
    return labels


def build_active(active, H, labels, node_observer):
    def build(lo, level):
        if level == 0:
            data = [('D', lo, chunk, tip) for chunk in range(H + 1) for tip in range(2)]
            return data, data[:]
        half = 1 << (level - 1)
        left, right = build(lo, level - 1), build(lo + half, level - 1)

        def packets(piece):
            ranks, word = piece
            rank = {x: i for i, x in enumerate(ranks)}
            result, start = [], 0
            for i, x in enumerate(word[:-1]):
                cut = (x[0] == 'D' and x[3] == 1 and x[2] < H
                       and labels[x[1]][x[2]] == level)
                if cut:
                    assert word[i + 1] == ('D', x[1], x[2] + 1, 0)
                if cut or rank[x] > rank[word[i + 1]]:
                    result.append(word[start:i + 1])
                    start = i + 1
            result.append(word[start:])
            assert len(result) == 1 << level
            return result

        lp, rp = packets(left), packets(right)
        node_observer(lo, level, lp, rp)
        caps = [('C', lo, level, i) for i in range(1 << level)]
        word = [x for a, c, b in zip(lp, caps, rp) for x in (*a, c, *b)]
        return [*left[0], *caps, *right[0]], word

    ranks, tokens = build(0, active)
    rank = {x: i for i, x in enumerate(ranks)}
    return [rank[x] for x in tokens], rank


def check(j=5, replay=False):
    assert j >= 4
    H, active = 4 * j + 3, j + 2
    leaves = 1 << active
    m = 1 << (j - 1)
    start, middle = leaves - 2 * m, leaves - m
    labels = [priority_block(H, j, j + 1) for _ in range(leaves)]
    for leaf in range(start, middle):
        labels[leaf] = priority_block(H, j, 'left_cycle')
    labels[middle + m // 2] = priority_block(H, j, j)
    selected = {}

    def observe(lo, level, lp, rp):
        if (lo, level) == (start, j):
            selected.update(left=lp, right=rp)

    word, rank = build_active(active, H, labels, observe)
    lp = selected['left']
    p2 = rank[lp[1][-1]]
    c2, c3 = (rank[('C', start, j, i)] for i in (1, 2))
    route = [p2, *(rank[x] for x in lp[2]), c3]
    assert len(set(route)) == len(route) and c2 not in route
    edges = [*zip(route, route[1:]), (p2, c2), (c2, c3)]
    times = {q: t for t, q in enumerate(word)}
    table = {}
    for q in {v for _, v in edges}:
        t = times[q]
        history = word[:t]
        occupied = {label for _, label in population_labels(history, q, word[t + 1:])}
        donors = donor_stages(history, q)
        counts = Counter(history[donors[label]] for label in occupied
                         if donors[label] is not None)
        table.update({(u, q): weight for u, weight in counts.items()})
    minimum = min(table.get(e, 0) for e in edges)
    assert minimum >= m // 8, (j, minimum, [(e, table.get(e, 0)) for e in edges])
    if replay:
        from single_ancestral_cut_family import owner_audit
        actual = owner_audit(word, include_edges=True)
        weights = {(word[s], word[t]): w for w, s, t in actual['edges']}
        assert all(weights[e] == table[e] for e in edges)
        assert actual['max_visibility_indegree'] <= 2
    return dict(j=j, full_height=H, active_height=active, n=len(word),
                cycle_edges=len(edges), minimum_cycle_weight=minimum,
                guaranteed=m // 8, tree_replay=replay)


if __name__ == '__main__':
    print(check(replay=True))
