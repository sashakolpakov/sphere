"""Check the free coordinates of the signed order presentation."""

from itertools import chain, product
from random import Random

from verify_alternating_paired_products import back, read, table
from verify_neutral_letter_orders import build, matching
from verify_two_block_free_identity import inserted, inverse
from verify_two_block_orders import connect, reduce


def comparison(pi, labels, rng):
    m = len(pi)
    # Negative indices represent the neutral B symbols, zero is Z.
    orders = [
        list(range(0, -m - 1, -1)) + list(pi),
        [0] + [k for i in range(1, m + 1) for k in (i, -i)],
    ]
    corners = {(k, j) for k in orders[0] for j in range(len(labels[k]) + 1)}
    rep = {c: c for c in corners}

    def root(a):
        while rep[a] != a:
            rep[a] = rep[rep[a]]
            a = rep[a]
        return a

    def join(a, b):
        rep[root(a)] = root(b)

    def after(a):
        return a[0], a[1] + 1

    def pair(order):
        for i, k in enumerate(order):
            join((k, len(labels[k])), (order[(i + 1) % len(order)], 0))
        row = [(k, j) for k in order for j in range(len(labels[k]))]
        t = {}
        if any(None in w for w in labels.values()):
            pairs = matching(row, rng)
        else:
            stack = []
            pairs = []
            for c in row:
                k, j = c
                if stack and stack[-1][0] == -labels[k][j]:
                    pairs.append((stack.pop()[1], c))
                else:
                    stack.append((labels[k][j], c))
            assert not stack
        for a, b in pairs:
            connect(t, a, b)
            join(a, after(b))
            join(after(a), b)
        return t

    p, q = map(pair, orders)
    v = len({root(c) for c in corners})
    base = root((0, 0))
    assert all(root((k, 0)) == base == root((k, len(w))) for k, w in labels.items())

    # Read each alternating circuit once. Delete a tree in L.
    color = {}
    rows = []
    rank = 0
    for a in p:
        if a in color:
            continue
        if root(a) != root(after(a)):
            join(a, after(a))
            letter = 0
        else:
            rank += 1
            letter = rank
        row = []
        t = a
        while t not in color:
            if t[0] > 0:
                row.append(t[0])
            color[t] = letter
            t = q[t]
            if t[0] > 0:
                row.append(-t[0])
            color[t] = -letter
            t = p[t]
        assert t == a
        rows.append(row)
    assert len(rows) - v + 1 == rank <= m
    if rank < m:
        return set()
    words = {
        k: [color[k, j] for j in range(len(w)) if color[k, j]]
        for k, w in labels.items()
    }
    for order in orders:
        assert not reduce(chain.from_iterable(words[k] for k in order))
    # Build an actual mother action for these two orders.
    name = {k: i for i, k in enumerate(orders[0])}
    extra = [len(labels[k]) for k in orders[0]]
    slot = {
        c: i
        for i, c in enumerate((k, j) for k in orders[0] for j in range(len(labels[k])))
    }

    def pairs(t):
        return [(slot[a], slot[b]) for a, b in t.items() if a < b]

    a = [[] for _ in range(m)] + [list(range(m + 1, 2 * m + 1))]
    b = [[name[i]] for i in range(1, m + 1)] + [[]]
    t, *_ = build(a, b, extra, pairs(p), pairs(q))
    assert len(t) == 8 * m + 2 + sum(extra)
    if m > 4:
        return {"large"}

    # Every assignment in S_3 must transfer and be recovered exactly.
    def evaluate(word, x):
        return read(x[i - 1] if i > 0 else back[x[-i - 1]] for i in word)

    direct = set()
    recovered = []
    for x in product(range(6), repeat=m):
        if all(evaluate(r, x) == 0 for r in rows):
            direct.add(x)
        if all(evaluate(words[i], x) == 0 for i in pi):
            recovered.append(
                tuple(
                    evaluate(chain.from_iterable(words[-j] for j in range(i, m + 1)), x)
                    for i in range(1, m + 1)
                )
            )
    assert set(recovered) == direct and len(recovered) == len(direct)
    facts = {"split" if v > 1 else "connected"}
    if any(any(table[i][j] != table[j][i] for i in x for j in x) for x in direct):
        facts.add("nonabelian")
    return facts


def main():
    rng = Random(55501)
    facts = comparison([1, 2], {0: [1], -1: [-1, 2], -2: [-2], 1: [], 2: []}, rng)
    for m in (1, 2, 3, 4, 6):
        for trial in range(38):
            pi = rng.sample(range(1, m + 1), m)
            words = inserted(pi, rng.choices([-1, 1], k=m))
            for i in pi:
                words[-i] = [-i, i + 1] if i < m else [-i]
            words[0] = inverse(
                reduce([-1] + list(chain.from_iterable(words[i] for i in pi)))
            )
            assert comparison(pi, words, rng)
            rand = {i: [None] * rng.randrange(5) for i in range(-m, m + 1)}
            if sum(map(len, rand.values())) % 2:
                rand[0].append(None)
            facts.update(comparison(pi, rand, rng))
    assert {"split", "connected", "nonabelian"} <= facts
    print("Both orders, subgroup ranks and nonabelian solution bijections verified.")


if __name__ == "__main__":
    main()
