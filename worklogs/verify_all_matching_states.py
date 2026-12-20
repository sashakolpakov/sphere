"""Check mixed choices on arbitrary matchings, including dependent gauges."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_neutral_letter_orders import build
from verify_one_walk_free_group import inverse, mul


def check(gaps, selected, force):
    m = len(gaps)
    circle = []
    for i, g in enumerate(gaps, 1):
        circle.insert(g, i)
        circle.append(-i)
    pos = {a: i for i, a in enumerate(circle)}
    H = [[]] + [[i] for i in range(1, m + 1)]
    x = [[] for _ in H]
    q = [[]]
    b = [[]]
    d = [[]]
    n = m + len(selected)
    last = m
    if force:
        assert n == 2 * m
        for i in range(1, m + 1):
            j = sum(pos[-t] < pos[i] for t in range(1, i))
            p = mul(*(H[t] for t in range(1, i) if pos[t] < pos[i] < pos[-t]))
            if j < i - 1:
                x[i - 1] = mul(inverse(p), x[j])
    for i in range(1, m + 1):
        j = sum(pos[-t] < pos[i] for t in range(1, i))
        p = mul(*(H[t] for t in range(1, i) if pos[t] < pos[i] < pos[-t]))
        if i in selected:
            last += 1
            x[i] = mul(x[i], [last])
        else:
            x[i] = inverse(mul(inverse(x[j]), p, H[i]))
        d.append(mul(inverse(x[i - 1]), x[i]))
        b.append(mul(inverse(x[i - 1]), H[i], x[i]))
        q.append(mul(inverse(x[j]), p, x[i - 1]))
        assert q[i] == mul(
            *(
                b[t] if pos[t] < pos[i] else d[t]
                for t in range(1, i)
                if pos[-t] > pos[i]
            )
        )
        if force:
            assert len(q[i]) <= 2 and all(abs(t) > m for t in q[i])
        if i not in selected:
            assert b[i] == inverse(q[i])

    left = [inverse(mul(*d))]
    right = [0]
    neutral = [left[0]]
    active = []
    tags = {}
    for i in range(1, m + 1):
        active.append(mul(q[i], d[i], inverse(b[i]), inverse(q[i])))
        neutral.append(inverse(q[i]))
        tags[i] = [n + len(active)]
        tags[-i] = [len(active)]
        left.extend([neutral[-1], active[-1]])
        if i in selected:
            active.append(mul(q[i], b[i]))
            neutral.append([])
            tags[-i].extend([n + len(active), len(active)])
            left.extend([neutral[-1], active[-1]])
    for t in circle:
        right.extend(tags[t])
    labels = neutral + active
    assert not mul(*left)
    assert not mul(*(labels[t] for t in right))
    assert len(right) == 2 * n + 1
    budget = sum(map(len, d)) + 2 * sum(map(len, b)) + 4 * sum(map(len, q))
    assert sum(map(len, labels)) <= 2 * budget
    first = [[]] + [[n + j] for j in range(1, n + 1)]
    second = []
    for t in right:
        if t <= n:
            assert t == len(second)
            second.append([])
        else:
            assert t - n >= len(second)
            second[-1].append(t)
    recovered = [t for c, group in enumerate(second) for t in [c] + group]
    decode = {v[0]: t for t, v in tags.items()}
    assert [decode[t] for t in recovered if t in decode] == circle
    slots = []
    values = []
    for a in labels:
        slots.append(list(range(len(values), len(values) + len(a))))
        values.extend(a)

    def match(groups):
        stack = []
        pairs = []
        for i, children in enumerate(groups):
            for u in [i] + children:
                for v in slots[u]:
                    if stack and values[stack[-1]] == -values[v]:
                        pairs.append((stack.pop(), v))
                    else:
                        stack.append(v)
        assert not stack
        return pairs

    t, p, z, _, _, blocks = build(
        first, second, list(map(len, labels)), match(first), match(second)
    )
    assert len(t) == 8 * n + 2 + len(values)
    unvisited = {x for block in blocks for x in block}
    slot = {v: i - n for i, block in enumerate(blocks) if i > n for v in block}
    rows = []
    while unvisited:
        u = next(iter(unvisited))
        row = []
        while u in unvisited:
            unvisited.remove(u)
            if u in slot:
                row.append(slot[u])
            u = z[u]
            unvisited.remove(u)
            if u in slot:
                row.append(-slot[u])
            u = p[u]
        rows.append(row)
    assert invariants(n, rows) == (0, [])


def rewrite(b, d):
    """Fold two parallel paths per index and read from the right vertices."""
    m = len(b)
    arcs = []
    rep = list(range(m + 1))

    def root(i):
        while rep[i] != i:
            i = rep[i]
        return i

    def join(i, j):
        if root(i) == root(j):
            return False
        rep[root(i)] = root(j)
        return True

    for t, (u, v) in enumerate(zip(b, d)):
        for w in (u, v):
            x = t
            for a in w:
                y = len(rep)
                rep.append(y)
                arcs.extend([(x, a, y), (y, -a, x)])
                x = y
            join(x, t + 1)
    while True:
        adj = {}
        for i, a, j in arcs:
            k = (root(i), a)
            if k in adj and join(adj[k], j):
                break
            adj[k] = root(j)
        else:
            break
    seen = {root(0)}
    val = {}
    rank = 0
    queue = [root(0)]
    for x in queue:
        for (i, a), j in adj.items():
            if i != x or (i, a) in val:
                continue
            if j in seen:
                rank += 1
                label = rank
            else:
                label = 0
                seen.add(j)
                queue.append(j)
            val[i, a] = label
            val[j, -a] = -label
    assert rank == m

    def read(i, j, w):
        x = root(i)
        out = []
        for a in w:
            if val[x, a]:
                out.append(val[x, a])
            x = adj[x, a]
        assert x == root(j)
        return mul(out)

    def row(words):
        return [read(i, i + 1, w) for i, w in enumerate(words)]

    return read, row(b), row(d)


def proper_subgroup():
    # K is generated by cubes. The z_i outside K move the base coset.
    m = 7
    z = [[]] + [[m + i] for i in range(1, m + 1)]
    b = [mul(inverse(z[i]), [i + 1] * 3, z[i + 1]) for i in range(m)]
    d = [mul(inverse(z[i]), z[i + 1]) for i in range(m)]
    read, s, t = rewrite(b, d)
    assert all(len(w) == 1 for w in s) and all(not w for w in t)
    for i in range(m):
        for j in range(i + 1, m + 1):
            for mask in range(1 << (j - i)):

                def query(a, c, mask=mask, i=i, j=j):
                    return mul(
                        *((a if mask >> (k - i) & 1 else c)[k] for k in range(i, j))
                    )

                raw = query(b, d)
                assert len(query(s, t)) <= len(raw)
                assert read(i, j, raw) == query(s, t)


def main():
    proper_subgroup()
    rng = Random(7551034)
    for m in (1, 2, 4, 8, 13):
        all_sites = set(range(1, m + 1))
        for _ in range(5):
            gaps = [rng.randrange(2 * i - 1) for i in range(1, m + 1)]
            for s in (set(), all_sites, set(rng.sample(sorted(all_sites), m // 2))):
                check(gaps, s, False)
            check(gaps, all_sites, True)
    print(
        "Verified arbitrary child order, both states, gauge reset and signed actions."
    )


if __name__ == "__main__":
    main()
