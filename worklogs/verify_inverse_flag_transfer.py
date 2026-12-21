"""Compare the four colour returns and two short cycle systems."""

from collections import defaultdict
from itertools import combinations
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group
from verify_one_conjugator_words import count, positive
from verify_residue_complements import cycles, from_cycles, inv, length, mul
from verify_simultaneous_forest import orbits


def choose_tree(edges):
    parent = {}

    def root(i):
        while i in parent:
            i = parent[i]
        return i

    chosen = set()
    for e, (x, y) in edges.items():
        a, b = root(x), root(y)
        if a != b:
            parent[b] = a
            chosen.add(e)
    return chosen


def delete_walks(table, rng):
    # A vertex of the component graph is a missing colour and an orbit.
    idx = []
    for omit in range(4):
        f, g, h = [p for i, p in enumerate(table) if i != omit]
        idx.append(orbits(mul(inv(f), g), mul(inv(f), h)))
    words, ends = {}, {}
    for i, j in combinations(range(4), 2):
        rows = cycles(mul(inv(table[j]), table[i]))
        for row in rows:
            tag = (i, j, row[0])
            ends[tag] = tuple((k, idx[k][row[0]]) for k in range(4) if k not in (i, j))
            words[tag] = [
                (i, x, 0) if t == 0 else (j, y, 1)
                for x, y in zip(row, row[1:] + row[:1], strict=True)
                for t in (0, 1)
            ]
    order = list(ends)
    rng.shuffle(order)
    deleted = choose_tree({i: ends[i] for i in order})
    kept = {tag: word for tag, word in words.items() if tag not in deleted}
    assert len(kept) == 2 * len(table[0]) + 1
    return kept


def check_words(arrows, words):
    tree = choose_tree(arrows)
    gens = {e: i for i, e in enumerate((e for e in arrows if e not in tree), 1)}
    relations = [[gens[i] for i in w if i in gens] for w in words]
    assert len(gens) == len(relations)
    assert not reduced_group(len(gens), relations)[0]


def arrows_and_orders(table, kept):
    n = len(table[0])
    edges = {}
    words = []
    turns = defaultdict(list)
    for (i, j, _), word in kept.items():
        u = len(words)
        for e in word:
            turns[e].append((i + j - e[0], u))
        words.append(word)
    orders = {}
    for i, perm in enumerate(table):
        for x, y in enumerate(perm):
            keys = [(i, x, t) for t in (0, 1) if (i, x, t) in turns]
            assert keys
            for e in keys:
                edges[e] = (x, n + y) if e[2] == 0 else (n + y, x)
                orders[e] = [u for _, u in sorted(turns[e], reverse=bool(i % 2))]
            if len(keys) > 1:
                for e in keys:
                    orders[e].append(len(words))
                words.append(keys)
    return edges, orders, words


def cut_walks(edges, orders, words):
    for i, w in enumerate(words):
        if len(w) <= 4:
            continue
        v, w = w[:3], w[3:]
        x, y = edges[v[0]][0], edges[w[0]][0]
        assert x != y
        f, g = (4, i, 0), (4, i, 1)
        edges[f], edges[g] = (y, x), (x, y)
        j = len(words)
        for e in w:
            orders[e][orders[e].index(i)] = j
        words[i] = v + [f]
        words.extend([w + [g], [f, g]])
        orders[f], orders[g] = [i, j + 1], [j, j + 1]


def action(n, edges, orders, words):
    idx = {}
    occ = []
    rows = []
    for j, w in enumerate(words):
        assert len(w) in (2, 4)
        rows.append([])
        for e, e2 in zip(w, w[1:] + w[:1], strict=True):
            assert edges[e][1] == edges[e2][0]
            rows[-1].append(len(occ))
            idx[e, j] = len(occ)
            occ.append(e)
    s = from_cycles(rows)
    big = from_cycles([[idx[e, j] for j in order] for e, order in orders.items()])
    r = mul(s, big, inv(s))
    assert count(r, big, s) == 1
    assert count(r, big) == 2 * n
    assert 2 * len(cycles(big)) + len(cycles(mul(big, r))) == len(s) + 4 * n
    assert len(cycles(s)) == len(cycles(big)) - 2 * n + 1
    assert all(1 <= len(row) <= 3 for row in cycles(r))
    assert len(s) <= 32 * n
    return r, s, occ


def invert(n, table, r, s, occ, edges):
    # Only colour, cut status and shore are used by the decoder.
    big = mul(inv(s), r, s)
    vertex = orbits(r, big)
    mark = {vertex[i]: edges[e][0] < n for i, e in enumerate(occ)}
    pairs = [{} for _ in table]
    for row in cycles(big):
        i = row[0]
        colour = occ[i][0]
        if colour == 4:
            continue
        x, y = vertex[i], vertex[s[i]]
        if not mark[x]:
            x, y = y, x
        assert mark[x] and not mark[y]
        assert pairs[colour].setdefault(x, y) == y
    # Compare in the original names.
    names = {vertex[i]: edges[e][0] for i, e in enumerate(occ)}
    assert len(set(names.values())) == 2 * n
    for p, q in zip(table, pairs, strict=True):
        assert {names[i]: names[j] - n for i, j in q.items()} == dict(enumerate(p))


def check(table, rng, seen):
    n = len(table[0])
    kept = delete_walks(table, rng)
    edges, orders, words = arrows_and_orders(table, kept)
    check_words(edges, words)
    if len(edges) > 4 * n:
        seen.add("split")
    cut_walks(edges, orders, words)
    if any(i[0] == 4 for i in edges):
        seen.add("cut")
    check_words(edges, words)
    r, s, occ = action(n, edges, orders, words)
    invert(n, table, r, s, occ, edges)
    plus = [i for i, e in enumerate(occ) if edges[e][0] < n]
    minus = list(map(s.__getitem__, plus))
    a = tuple(plus.index(r[i]) for i in plus)
    b = inv(tuple(minus.index(r[i]) for i in minus))
    h = tuple(plus.index(s[i]) for i in minus)
    assert all(h[h[i]] == i for i in range(len(h)))
    p = mul(inv(a), h, a)
    k = mul(inv(b), a)
    ell = mul(p, h, k)
    assert count(h, p, k) == 1
    assert sum(map(length, [p, h, k, ell])) == 2 * len(h) - 2
    size, rows = positive(a, b, h)
    assert not reduced_group(size, rows)[0]
    seen.update(map(len, rows))


def main():
    rng = Random(414)
    seen = set()
    for seed in ([(0,)] * 4, [tuple(i ^ j for i in range(8)) for j in (0, 1, 2, 4)]):
        table = seed
        for _ in range(8):
            check(table, rng, seen)
            n = len(table[0])
            table = [list(p) + [n] for p in table]
            p = rng.choice(table)
            j = rng.randrange(n)
            p[j], p[-1] = p[-1], p[j]
    assert seen == {1, 2, 3, "split", "cut"}, seen
    print("Verified inverse, cycle equalities and nonabelian eliminations.")


if __name__ == "__main__":
    main()
