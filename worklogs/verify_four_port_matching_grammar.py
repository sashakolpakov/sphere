"""Bound the cost of contexts and compare formal group words after tree contraction."""

from collections import Counter

from verify_matching_free_product import labels
from verify_open_alternating_face_forests import involutions
from verify_positive_tree_branch_extension import (
    cycles,
    cyclic_word,
    invert_word,
)
from verify_seven_block_lifts import compose, inv, labelled, mul

# The first four outward slots A,D,B,C are in clockwise order.
# Extra slots denote internal terminals, four per active site.
STRAIGHT = (1, 0, 3, 2)
SINGLE = (-1, 3, -1, 1)
HOLE = (4, 5, 6, 7, 0, 1, 2, 3)


def renumber(x, order):
    pos = {v: i for i, v in enumerate(order)}
    return tuple(pos.get(x[v], -1) for v in order)


def rotate(x):
    return renumber(x, [1, 2, 3, 0, *range(4, len(x))])


def union(x, y):
    return x + tuple(i + len(x) if i >= 0 else -1 for i in y)


def glue(x, pairs, order):
    link = {}
    for a, b in pairs:
        link[a], link[b] = b, a
    pos = {v: i for i, v in enumerate(order)}
    out = []
    for i in order:
        j = x[i]
        while j in link:
            j = x[link[j]]
        out.append(pos.get(j, -1))
    return tuple(out)


def join(x, y):
    k = len(x)
    return glue(
        union(x, y),
        [(1, k), (2, k + 3)],
        [0, k + 1, k + 2, 3, *range(4, k), *range(k + 4, k + len(y))],
    )


def close(x):
    return glue(x, [(1, 0), (2, 3)], range(4, len(x)))


def closure(seed, contexts=None):
    costs = seed.copy()

    def add(x, c):
        if c < costs.get(x, 10**9):
            costs[x] = c

    while True:
        old = costs.copy()
        for x, a in old.items():
            add(rotate(x), a + 2)
            for y, b in (contexts or old).items():
                add(join(x, y), a + b)
                add(join(y, x), a + b)
        if costs == old:
            return costs


def bound():
    ground = closure({STRAIGHT: 0, SINGLE: 1})
    context = closure({HOLE: 0}, ground)
    print("ground", Counter(ground.values()), "context", Counter(context.values()))
    return max(context.values())


def interval(tree, active, a, b):
    if a == b:
        return STRAIGHT
    mate = tree[a]
    if mate != a:
        assert a < mate < b
        front = rotate(interval(tree, active, a + 1, mate))
        return join(front, interval(tree, active, mate + 1, b))
    return join(HOLE if a in active else SINGLE, interval(tree, active, a + 1, b))


def normalized(word):
    return min(cyclic_word(word), cyclic_word(invert_word(word)))


def port_words(wire, f):
    _, (_, letter) = labels(f, [0] * len(f))
    mate = [4 * h + k for h in f for k in [0, 3, 2, 1]]
    out = Counter()
    for c in cycles(tuple(wire[i] if wire[i] >= 0 else i for i in mate)):
        row = []
        for i in c:
            row.extend(letter[i // 4])
        word = normalized(row)
        if word:
            out[word] += 1
    return out


def compare(tree, active, f):
    n = len(tree)
    e = tuple(range(1, n)) + (0,)
    u = mul(e, tree)
    full_f = list(range(n))
    for i, site in enumerate(active):
        full_f[site] = active[f[i]]
    j = mul(tree, tuple(full_f))
    idx = {site: i for i, site in enumerate(active)}
    _, (_, letter) = labels(f, [0] * len(f))
    jt = (j, [letter[idx[i]] if i in idx else () for i in range(n)])
    a = labelled(u)
    b = compose(jt, a, jt)
    q, words = compose(b, a, inv(b), inv(a))
    out = Counter()
    for c in cycles(q):
        word = normalized([g for i in c for g in words[i]])
        if word:
            out[word] += 1
    wire = close(interval(tree, active, 0, n))
    assert out == port_words(wire, f), (tree, active, f, wire, out, port_words(wire, f))


def main():
    assert bound() == 13
    checked = 0
    for n in range(2, 9):
        clock = tuple(range(1, n)) + (0,)
        for m in involutions(n):
            j = tuple(m)
            data = [(i, k) for i, k in enumerate(j) if i < k]
            for mask in range(1, 1 << len(data)):
                tree = list(j)
                for bit, (i, k) in enumerate(data):
                    if mask >> bit & 1:
                        tree[i], tree[k] = i, k
                if len(cycles(mul(clock, tree))) != 1 + len(data) - mask.bit_count():
                    continue
                active = [i for i in range(n) if j[i] != tree[i]]
                f = [active.index(j[i]) for i in active]
                compare(tuple(tree), active, f)
                checked += 1
    print("Compared formal returns for", checked, "marked matchings.")


if __name__ == "__main__":
    main()
