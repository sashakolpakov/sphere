"""Trace the modular wheel from chord order to its original square group."""

from verify_rectangle_return_group import square_group
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def permutation(n, cycles_to_install):
    p = list(range(n))
    for part in cycles_to_install:
        for i, j in zip(part, part[1:] + part[:1]):
            p[i] = j
    return tuple(p)


def modular_order(order):
    g = len(order)
    arms = 4 * g + 1
    n = 12 * g - 2
    a = list(range(n))
    for j, index in enumerate(order):
        for u, v in ((3 * j, 3 * j + 2), (3 * index + 1, 3 * g + j)):
            a[u], a[v] = v, u
    vertex = [0, 1]
    triples = []
    for i in range(arms - 3):
        left = arms + 2 * i
        vertex.append(left)
        triples.append(vertex)
        a[left], a[left + 1] = left + 1, left
        vertex = [left + 1, i + 2]
    triples.append(vertex + [arms - 1])
    root = n - 1
    a[arms - 1], a[root] = root, arms - 1
    b = permutation(n, triples)
    assert sum(len(c) == 1 for c in cycles(b)) == 1
    t = compose(a, inverse(b))
    assert len(cycles(t)) == 1
    names = {}
    dart = root
    for j in range(n):
        names[dart] = -j % n
        dart = t[dart]
    p = compose(b, inverse(t))
    return tuple(names[p[i]] for i in sorted(names, key=names.get))


def check(order):
    g = len(order)
    p = modular_order(order)
    k = len(p)
    t = tuple((i - 1) % k for i in range(k))
    assert p[k - 1] == 0 and len(cycles(p)) == 1
    assert compose(p, compose(t, p)) == compose(t, compose(p, t))
    sigma = [0]
    for _ in range(1, k):
        sigma.append(p[sigma[-1]])
    h = 1 + 2 * k
    n = 2 * h
    anchor = [i + 1 for i in range(k)]
    leaf = [i + k + 1 for i in range(k)]
    x = tuple((i + h) % n for i in range(n))
    u = permutation(n, [[h] + [h + a for a in anchor] + [0]] + [
        [h + leaf[(i + 1) % k], anchor[i], leaf[i]] for i in range(k)
    ])
    r = compose(u, x)
    theta = permutation(h, [[i, j] for i, j in zip(anchor, leaf)])
    pi = permutation(h, [[0] + [anchor[i] for i in sigma] + [leaf[i] for i in reversed(sigma)]])
    s = list(u)
    for j in range(h):
        s[j] = u[theta[pi[j]]]
    y = compose(x, compose(inverse(s), r))
    assert len(cycles(s)) == 1
    for a, b in ((x, r), (y, s)):
        assert sum(len(cycles(w)) for w in (a, b, compose(a, b))) == n + 2
    group = square_group(x, r, y, s)
    assert group.abelianisation().rank() >= 2 * g - 1


if __name__ == "__main__":
    for choice in ([0], [1, 0], [1, 2, 0]):
        check(choice)
    print("Verified tree expansion, braid and cut, both plane charts, and native Betti obstruction.")
