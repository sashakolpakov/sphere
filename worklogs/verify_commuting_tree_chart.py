"""Check both orders, forced bits and return words on commuting tree matchings."""

from random import Random

from verify_nine_k33_returns import cyclic_word, first_words
from verify_tree_chord_mother import alternating, colours, crossed


def plane_tree(r, rng):
    tree = {0: [1], 1: []}
    bits = {0: 0, 1: rng.randrange(2)}
    leaves = [1]
    for _ in range(r - 1):
        i = leaves.pop(rng.randrange(len(leaves)))
        j = len(tree)
        for son in range(j, j + 3):
            tree[i].append(son)
            tree[son] = []
            bits[son] = 1 - bits[i]
            leaves.append(son)
    if (
        int(not bits[1])
        + sum(int(not bits[i]) for i in tree for j in tree[i] if j in leaves)
        > r
    ):
        for i in bits:
            if i:
                bits[i] ^= 1
    for i in leaves:
        bits[i] = 0

    def order(i, invert):
        children = tree[i][::-1] if invert and bits[i] else tree[i]
        if not children:
            return [i]
        return [x for j in children for x in order(j, invert)]

    D = [0] + order(1, False)
    E = [0] + order(1, True)
    for i, sons in list(tree.items()):
        for j, child in enumerate(sons):
            if bits[child] == bits[i]:
                tree[i][j] = len(tree)
                tree[len(tree)] = [child]
    assert len(tree) <= 4 * r - 1 and len(tree) % 2
    return tree, D, E


def tour(order):
    return {x: y for x, y in zip(order, order[1:] + order[:1])}


def test(r, rng):
    tree, D, E = plane_tree(r, rng)
    m = len(tree)
    A = [1, 0] + [None] * (2 * m - 2)
    B = A.copy()
    C = [j ^ 1 for j in range(2 * m)]

    def grow(i):
        p = 2 * i + 1
        for child in tree[i][::-1]:
            f = 2 * child
            for matching, k in ((A, f), (B, f + 1)):
                old = matching[p]
                matching[p] = k
                matching[k] = p
                matching[k ^ 1] = old
                matching[old] = k ^ 1
        for child in tree[i]:
            grow(child)

    grow(0)
    circle = [0]
    while True:
        x = (A if len(circle) % 2 else B)[circle[-1]]
        if x == 0:
            break
        circle.append(x)
    assert len(circle) == 2 * m
    back = {a: i for i, a in enumerate(circle)}
    assert crossed([back[C[i]] for i in circle])
    edges = {tuple(sorted((i, j))) for i in tree for j in tree[i]}

    def cross(i, j):
        a, b = sorted((back[2 * i], back[2 * i + 1]))
        return (a < back[2 * j] < b) != (a < back[2 * j + 1] < b)

    assert edges == {(i, j) for i in tree for j in tree if i < j and cross(i, j)}
    for T, expected in ((A, D), (B, E)):
        sequence = []
        i = 0
        for _ in range(m):
            if i // 2 in D:
                assert i % 2 == 0
                sequence.append(i // 2)
            i = T[C[i]]
        assert i == 0 and sequence == expected

    M = C[:]
    h = {}
    letters = {}
    labels = [0] * (2 * m)
    for j, (a, b) in enumerate(zip(D[::2], rng.sample(D[1::2], r)), 1):
        h[a] = b
        h[b] = a
        letters[a] = j
        letters[b] = -j
        for x, y in ((a, b), (b, a)):
            M[2 * x] = 2 * y + 1
            M[2 * y + 1] = 2 * x
            labels[2 * x] = letters[x]
            labels[2 * y + 1] = -letters[x]
    assert all(M[C[i]] == C[M[i]] for i in C)
    for bit in (colours(A, B), colours(A, C), colours(B, C)):
        assert all(bit[i] != bit[M[i]] for i in C)
    third = list(alternating(M, C, labels))
    assert len(third) == m - r
    assert all(cyclic_word(w) == () for w in third)
    for T, sequence in ((A, D), (B, E)):
        succ = tour(sequence)
        words = first_words(D, lambda i, succ=succ: (succ[h[i]], [letters[i]]))
        actual = [cyclic_word(row) for row in alternating(M, T, labels)]
        assert sorted(words) == sorted(actual)


if __name__ == "__main__":
    rng = Random(183)
    n = 0
    for r in range(2, 28):
        for _ in range(10):
            test(r, rng)
            n += 1
    print("Checked rooted charts and matching words:", n)
