"""Regular shift theorem. Cyclic words have (signed letter, following exponent)."""

from collections import Counter
from itertools import permutations, product
from math import comb

from verify_complete_fold_lifts import complete, lift2
from verify_factor_assignment_block import network, order
from verify_pinned_cycle_products import letters
from verify_transport_folds import inverse as inv
from verify_transport_folds import multiply as mul
from verify_transport_folds import (
    permutation,
    plane,
    rows,
)


def power(n, t):
    return tuple((i + t) % n for i in range(n))


def reduce_word(word, n):
    word = list(word)
    while word:
        for i, (x, c) in enumerate(word):
            if not c and word[(i + 1) % len(word)][0] == -x:
                v = word[i:] + word[:i]
                if len(v) == 2:
                    return []
                word = v[2:]
                word[-1] = (word[-1][0], (word[-1][1] + v[1][1]) % n)
                break
        else:
            return word
    return []


def initial(s, t, n, b):
    z = letters(t)
    return [[(z[i], b.get(t[i], 0) % n) for i in row] for row in rows(mul(s, t))]


def directions(words, n, k):
    graph = {(a, x): [] for a in range(n) for x in range(-k, k + 1) if x}
    for word in words:
        for i, (y, _) in enumerate(word):
            x, r = word[i - 1]
            for a in range(n):
                u, v = (a, -x), ((a + r) % n, y)
                assert u != v
                graph[u].append(v)
                graph[v].append(u)
    return graph


def components(graph, omit=None):
    left = set(graph) - {omit}
    while left:
        queue = [min(left)]
        left.remove(queue[0])
        for v in queue:
            for u in graph[v]:
                if u in left:
                    left.remove(u)
                    queue.append(u)
        yield set(queue)


def descent(words, n, k, stats):
    assert len(words) == k + 1
    while True:
        words = [reduce_word(w, n) for w in words]
        if not all(words):
            return False
        g = directions(words, n, k)
        if len(list(components(g))) != 1:
            return False
        parts = {p: list(components(g, p)) for p in g}
        cuts = {p for p, cs in parts.items() if len(cs) > 1}
        if not cuts:
            if any(len(nb) != 2 for nb in g.values()):
                return False
            break
        p, leaf = next(
            (p, c) for p in sorted(cuts) for c in parts[p] if c.isdisjoint(cuts)
        )
        x = p[1]
        inside = any(y == -x for _, y in leaf)
        stats[inside] += 1
        chosen = leaf if inside else leaf | {p}
        a = -x if inside else x
        offset = {y: -r for r, y in chosen}
        assert a in offset and -a not in offset and len(offset) == len(chosen)
        cut = sum(v not in chosen for u in chosen for v in g[u])
        assert cut < len(g[p])
        new = []
        for w in words:
            out = []
            for i, (y, r) in enumerate(w):
                z = w[(i + 1) % len(w)][0]
                r = (r - offset.get(-y, 0) + offset.get(z, 0)) % n
                if y in offset:
                    out.append((a, 0))
                if abs(y) != abs(a):
                    out.append((y, 0))
                if -y in offset:
                    out.append((-a, 0))
                out[-1] = (out[-1][0], r)
            new.append(reduce_word(out, n))
        assert sum(map(len, new)) <= sum(map(len, words)) - len(g[p]) + cut
        words = new
    # The incidence graph is a tree. Check the leaf substitution.
    assert Counter(x for w in words for x, r in w) == Counter(
        x for x in range(-k, k + 1) if x
    )
    while len(words) > 1:
        i = next(i for i, w in enumerate(words) if len(w) == 1)
        ((x, r),) = words.pop(i)
        j, l = next(
            (j, l) for j, w in enumerate(words) for l, (y, _) in enumerate(w) if y == -x
        )
        w = words[j]
        if len(w) == 1:
            assert len(words) == 1
            return len(rows(power(n, r + w[0][1]))) == 1
        v = w[l + 1 :] + w[:l]
        v[-1] = (v[-1][0], (v[-1][1] + w[l][1] + r) % n)
        words[j] = v
    raise AssertionError("missing final leaf")


def check(s, t, n, b, stats, expected):
    assert complete(s, t)
    k = len(rows(t))
    beta = {i: power(n, r) for i, r in b.items()}
    one = power(n, 0)
    sh, th = lift2(s, t, (one,) * k, beta)
    assert plane(sh, mul(th, th))
    possible = descent(initial(s, t, n, b), n, k, stats)
    predict = possible and complete(sh, th)
    words = initial(s, t, n, b)
    count = 0
    for ps in product(permutations(range(n)), repeat=k):
        pp = [None, *ps, *map(inv, ps[::-1])]
        cost = 0
        for word in words:
            q = one
            for x, r in word:
                q = mul(pp[x], q)
                if r:
                    q = mul(power(n, r), q)
            cost += n - len(rows(q))
            if cost > n - 1:
                break
        if cost == n - 1 or n**k < 500:
            a, d = lift2(s, t, ps, beta)
            full = complete(a, d)
            assert not predict or full
            assert (cost == n - 1) == (len(rows(mul(a, d))) == n * k + 1)
            count += int(full and cost == n - 1)
    assert count == expected == (comb((k + 1) * n, n) // (k * n + 1) if predict else 0)
    print(k, n, len(b), count)


def main():
    stats = Counter()
    check(*network(4, order(4)), 3, {4: 1, 14: -1, 2: 1, 15: -1, 25: 1}, stats, 70)
    check(
        *network(6, order(6)),
        2,
        {8: 1, 7: -1, 4: 1, 25: -1, 2: 1, 21: -1, 36: 1},
        stats,
        9,
    )
    t = permutation((0, 1, 2, 3), (4, 5, 6, 7))
    s = permutation((0, 7, 4, 3), (1, 6, 2), (5,))
    check(s, t, 4, {1: 1}, stats, 55)
    check(s, t, 3, {5: 1, 0: -1, 3: 1}, stats, 0)
    check(
        permutation((0,), (1,), (2, 3)),
        permutation((0, 1, 2, 3)),
        3,
        {0: 1, 1: -1},
        stats,
        0,
    )
    # An independent cyclic list with a leaf containing the inverse type.
    example = [
        [(1, 0)],
        [(-3, 0)],
        [(2, 0), (3, 0)],
        [(1, 0), (2, 0), (3, 0), (-2, 0), (-1, 0), (-1, 1), (-3, 0), (-2, 0)],
    ]
    assert descent(example, 3, 3, stats)
    assert stats[True] and stats[False]
    print("Shortening steps by inverse membership", dict(stats))


if __name__ == "__main__":
    main()
