"""Test the excess, the prefix quotient and both directions of the substitutions."""

from itertools import pairwise, product
from random import Random

from verify_alternating_paired_products import back, literal, read
from verify_positive_three_letter_return import inv, mul, orbits, transitive
from verify_sheet_tree_splits import trace


def successor(rows):
    d = {a: b for row in rows for a, b in zip(row, row[1:] + row[:1], strict=True)}
    return tuple(d[i] for i in range(len(d)))


def rank(rows):
    pivots = {}
    for row in rows:
        z = 0
        for k in row:
            z ^= 1 << (abs(k) - 1)
        while z:
            bit = z.bit_length()
            if bit not in pivots:
                pivots[bit] = z
                break
            z ^= pivots[bit]
    return len(pivots)


def paths(n, pairs):
    # Orient a spanning forest. Keep the original edge index and direction.
    adjacency = [[] for _ in range(n)]
    for k, (a, b) in enumerate(pairs, 1):
        adjacency[a].append((b, k))
        adjacency[b].append((a, -k))
    forest = []
    root = {}
    for s in range(n):
        if s in root:
            continue
        root[s] = s
        queue = [s]
        for i in queue:
            for t, k in adjacency[i]:
                if t not in root:
                    forest.append((i, t, k))
                    queue.append(t)
                    root[t] = s
    return root, forest


def evaluate(y, z):
    return y[z - 1] if z > 0 else back[y[-z - 1]]


def prefix(cycles, label, y, q, start):
    vals = {}
    for row in cycles:
        a = start[row[0] % q]
        for k in row:
            vals[k] = a
            a = read([a, evaluate(y, label[k])])
    return vals


def check(words, alpha, changes, rng):
    q = len(alpha[0])
    _, old, label = trace(words, alpha, {})
    _, new, other = trace(words, alpha, changes)
    assert other == label
    sigma = successor(old)
    delta = mul(successor(new), inv(sigma))
    pairs = [(i, t) for h in alpha for i, t in enumerate(h)]
    root, forest = paths(q, pairs)
    c = len(set(root.values()))
    r, rd, u = len(old), len(new), len(list(orbits(sigma, delta)))
    b = r - c - u + 1
    turns = [(a, d) for row in orbits(delta) for a, d in pairwise(row)]
    j = len(turns) - q + 1
    two_g = 2 * u + len(turns) - r - rd
    assert b >= 0 and two_g >= 0 and two_g % 2 == 0
    before, after = ([[label[k] for k in row] for row in rows] for rows in (old, new))
    beta0 = len(pairs) - rank(before) - q + c
    beta1 = len(pairs) - rank(after)
    assert beta0 + b + two_g <= j + beta1
    split = rd == r + len(turns)
    assert split == (u == r and two_g == 0)

    sheets = [(a % q, d % q) for a, d in turns]
    _, tree = paths(q, sheets)
    assert len(tree) == q - 1
    _, spine = paths(q, [(root[a], root[d]) for a, d in sheets])
    assert len(spine) == c - 1
    pinned = {abs(k) - 1 for _, _, k in forest}
    free = len(pairs) - len(pinned)

    def arrow(k):
        a, d = turns[abs(k) - 1]
        return (a, d) if k > 0 else (d, a)

    def forward(y):
        p = prefix(old, label, y, q, [0] * q)
        h = {0: 0}
        for i, t, k in tree:
            a, d = arrow(k)
            h[t] = read([back[p[d]], p[a], h[i]])
        errors = [read([p[a], h[a % q], back[h[d % q]], back[p[d]]]) for a, d in turns]
        assert all(not errors[abs(k) - 1] for _, _, k in tree)
        if any(errors):
            return None
        x = tuple(
            read([back[h[i]], v, h[t]]) for (i, t), v in zip(pairs, y, strict=True)
        )
        assert literal(after, x)
        return x

    def recover(x):
        rel = {s: 0 for s in root.values()}
        for i, t, k in forest:
            rel[t] = read([rel[i], evaluate(x, k)])
        p = prefix(old, label, x, q, rel)
        if split:
            assert literal(before, x)
            assert all(p[a] == p[d] for a, d in turns)
        origins = {0: 0}
        for i, t, k in spine:
            a, d = arrow(k)
            origins[t] = read([origins[i], p[a], back[p[d]]])
        h = [read([origins[root[i]], rel[i]]) for i in range(q)]
        y = tuple(
            read([h[i], v, back[h[t]]]) for (i, t), v in zip(pairs, x, strict=True)
        )
        assert all(y[i] == 0 for i in pinned)
        return y

    if free <= 3:
        source = product(range(6), repeat=free)
    else:
        source = [[0] * free] + [rng.choices(range(6), k=free) for _ in range(20)]
    noncommuting = False
    fails = False
    for v in source:
        it = iter(v)
        y = tuple(0 if i in pinned else next(it) for i in range(len(pairs)))
        if literal(before, y):
            x = forward(y)
            if x is not None:
                assert recover(x) == y
                noncommuting |= any(read([a, d]) != read([d, a]) for a in x for d in x)
            else:
                fails = True
    if split and len(pairs) <= 4:
        for x in product(range(6), repeat=len(pairs)):
            if literal(after, x):
                y = recover(x)
                assert literal(before, y) and forward(y) == x
    return c, j, split, noncommuting, fails


def main():
    rng = Random(89021)
    results = []
    for words in (
        [[1], [2]],
        [[1, 2]],
        [[1], [1], [1], [1]],
        [[1], [1, -1]],
        [[1], [2], [1, 2, -1, -2]],
        [[1, -1, 2, -2]],
        [[1, 1, 2, 2]],
        [[1, 2], [1, -2]],
    ):
        s = max(abs(k) for w in words for k in w)
        for q in range(2, 6):

            def draw(q=q):
                return tuple(rng.sample(range(q), q))

            for _ in range(24):
                alpha = tuple(draw() for _ in range(s))
                changes = {i: draw() for i in range(sum(map(len, words)))}
                if transitive(*changes.values()):
                    results.append(check(words, alpha, changes, rng))
    assert any(c > 1 and n for c, j, s, n, f in results)
    assert any(j and s and f for c, j, s, n, f in results)
    assert any(j and s for c, j, s, n, f in results)
    print(
        "Verified excess rank, noncommuting gauges across orbits, and inverse substitutions for splits."
    )


if __name__ == "__main__":
    main()
