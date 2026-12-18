"""Independent checks of the two spanning trees on the quartet rails."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial
from random import Random

from verify_relative_matching_cuts import perfect, rank
from verify_schreier_fibre_forests import orbits


def inv(w):
    return tuple(-j for j in reversed(w))


def matching(pairs, n):
    d = list(range(n + 1))
    for i, j in pairs:
        d[i], d[j] = j, i
    return d


def pairs(d):
    return [(i, j) for i, j in enumerate(d) if i < j]


def data(d):
    m = len(d)

    def shift(i):
        return (i + 1) % m

    e = [shift(d[i - 1]) for i in range(m)]
    components = list(orbits(d, e))
    owner = {i: min(c) for c in components for i in c}
    return e, components, owner


def inventory(g):
    n = 2 * g
    types = Counter()
    for pair_list in perfect(list(range(n))):
        d = matching(pair_list, n)
        e, components, owner = data(d)
        assert owner[0] == owner[n] and e[0] == 0
        shape = tuple(sorted(len(c) // 2 for c in components if len(c) % 2 == 0))
        types[shape] += 1
    hist = Counter()
    for shape, count in types.items():
        h = 1
        for j, a in Counter(shape).items():
            h *= (2 * j) ** a * factorial(a)
        assert count * h == 2 ** (g - 1) * factorial(g - 1)
        hist[len(shape)] += count
    poly = [1]
    for j in range(1, g):
        poly = [2 * j * a + b for a, b in zip(poly + [0], [0] + poly)]
    assert poly == [hist[i] for i in range(g)]
    return sum(poly)


def rooted(arcs, root):
    order = [root]
    parent = {root: None}
    adj = defaultdict(list)
    for t, (i, j) in enumerate(arcs):
        adj[i].append((j, t))
        adj[j].append((i, t))
    for i in order:
        for j, t in adj[i]:
            if j not in parent:
                order.append(j)
                parent[j] = t
    return order, parent


def cycle_parities(arcs, order, parent):
    # Each edge in a row is initially its own variable if off the tree.
    expressions = [1 << i if i not in parent.values() else 0 for i in range(len(arcs))]
    for v in reversed(order[1:]):
        mask = 0
        for i, (a, b) in enumerate(arcs):
            if (a == v) != (b == v):
                mask ^= expressions[i]
        expressions[parent[v]] = mask
    return expressions


def expand(w, z):
    return tuple(t for j in w for t in (z[j] if j > 0 else inv(z[-j])))


def reduce_test(d, pi):
    n = len(d) - 1
    m = n + 1
    e, components, owner = data(d)
    edges = pairs(d)
    h = [(owner[i], owner[i + 1]) for i, j in edges]
    k = [(owner[i], owner[j]) for i, j in pairs(pi)]
    ho, hp = rooted(h, owner[n])
    ko, kp = rooted(k, owner[n])
    assert len(ho) == len(components)
    xd = {n: ()}
    for t, (i, j) in enumerate(pairs(pi), 1):
        xd[i], xd[j] = (t,), (-t,)
    native = [xd[j] + inv(xd[i]) + xd[i + 1] + inv(xd[j + 1]) for i, j in edges]
    g = n // 2
    if len(ko) != len(ho):
        assert rank(native) < g
        return None
    # Pick a tree path from the smallest site of each circuit, and from n
    # for the distinguished path. Record the left products symbolically.
    labels = {}
    for t, (i, j) in enumerate(edges, 1):
        for b in (0, 1):
            labels[i + b, b] = t
            labels[j + b, b] = -t
    prefix, circuit = {}, {}
    for v in ho:
        start = n if v == owner[n] else v
        i = start
        total = ()
        bank = 1 if start == n else 0
        while True:
            prefix[i] = total
            j = (d, e)[bank][i]
            if j == i:
                assert start == n
                break
            total = (labels[i, bank],) + total
            i, bank = j, 1 - bank
            if i == start:
                circuit[v] = total
                break
    assert len(prefix) == m and len(circuit) == len(ho) - 1
    unspent = [i for i in range(g) if i not in hp.values()]
    z = {i + 1: (t,) for t, i in enumerate(unspent, 1)}
    for v in reversed(ho[1:]):
        w = circuit[v]
        t = hp[v] + 1
        (pos,) = [j for j, a in enumerate(w) if abs(a) == t]
        rest = expand(w[pos + 1 :] + w[:pos], z)
        z[t] = inv(rest) if w[pos] > 0 else rest
    lhs = {i: expand(w, z) for i, w in prefix.items()}
    start_values = {owner[n]: ()}
    for v in ko[1:]:
        i, j = pairs(pi)[kp[v]]
        if owner[i] == v:
            i, j = j, i
        start_values[v] = inv(lhs[j]) + inv(lhs[i] + start_values[owner[i]])
    x = {i: lhs[i] + start_values[owner[i]] for i in range(m)}
    tests = [x[j] + x[i] for t, (i, j) in enumerate(pairs(pi)) if t not in kp.values()]
    r = g - len(ho) + 1
    assert len(tests) == len(unspent) == r
    u = cycle_parities(h, ho, hp)
    v = cycle_parities(k, ko, kp)
    matrix = defaultdict(int)
    for mask, (i, j) in zip(v, pairs(pi)):
        w = 0
        for t in prefix[i] + prefix[j]:
            w ^= u[abs(t) - 1]
        for bit in range(g):
            if mask & 1 << bit:
                matrix[bit] ^= w
    rows = [tuple(i + 1 for i in range(g) if mask & 1 << i) for mask in matrix.values()]
    assert g - rank(native) == r - rank(tests) == r - rank(rows)
    return native, tests, x, xd, r


S3 = list(permutations(range(3)))


def solution_set(words, num, values):
    solutions = set()
    for perm in product(S3, repeat=num):
        table = {t: j for t, j in enumerate(perm, 1)}
        table.update(
            {-i: tuple(p.index(j) for j in range(3)) for i, p in list(table.items())}
        )

        def evaluate(word, table=table):
            a = (0, 1, 2)
            for j in word:
                a = tuple(table[j][i] for i in a)
            return a

        if all(evaluate(w) == (0, 1, 2) for w in words):
            solutions.add(tuple(evaluate(values[i]) for i in range(len(values))))
    return solutions


if __name__ == "__main__":
    print(
        sum(inventory(g) for g in range(1, 7)),
        "matchings checked by full cycle profile",
    )
    rng = Random(83671)
    count, small = 0, 0
    for g in range(1, 21):
        for _ in range(50):

            def new(g=g):
                a = rng.sample(range(2 * g), 2 * g)
                return matching(zip(a[::2], a[1::2]), 2 * g)

            output = reduce_test(new(), new())
            if output is None:
                continue
            count += 1
            if g <= 3:
                native, tests, x, xd, r = output
                assert solution_set(native, g, xd) == solution_set(tests, r, x)
                small += 1
    print(
        count, "connected reductions, including", small, "full S3 solution comparisons"
    )
