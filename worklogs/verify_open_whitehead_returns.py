"""Decode the mother action using the ends and internal adjacencies of words."""

from collections import defaultdict
from itertools import product
from random import Random

from verify_common_flag_forest import path
from verify_flag_origami_realization import decode_triangulation
from verify_short_square_recovery import choose
from verify_universal_order_three_pin import (
    components,
    flag_matchings,
    iv,
    mul,
    regina,
)


def write_words(a, b, c, rng):
    pins = choose(a, b, c)
    named = components(a)
    t = {}
    sign = list(range(1, len(a) // 6 + 1))
    rng.shuffle(sign)
    for i, j in enumerate(c):
        if named[i] not in t:
            x = rng.choice((1, -1)) * sign.pop()
            t[named[i]] = x
            t[named[j]] = -x
    remaining = set(pins)
    result = []
    sites = []
    while remaining:
        i = rng.choice(sorted(remaining))
        remaining.remove(i)
        word = []
        while True:
            word.append(t[named[i]])
            sites.extend((i, c[i]))
            if c[i] in pins:
                remaining.remove(c[i])
                break
            i = b[c[i]]
        result.append(word)
    assert sorted(sites) == list(range(len(a)))
    return result, tuple(sites)


def ends(words):
    val = []
    b = {}
    terminal = []
    for word in words:
        start = len(val)
        for t in word:
            if len(val) > start:
                i = len(val)
                b[i - 1], b[i] = i, i - 1
            val.extend([t, -t])
        terminal.append((start, len(val) - 1))
    top = defaultdict(list)
    for i, t in enumerate(val):
        top[t].append(i)
    assert all(len(v) == 3 for v in top.values())
    cyclic = [None] * len(val)
    for v in top.values():
        for i, j in zip(v, v[1:] + v[:1]):
            cyclic[i] = j
    part = components(cyclic, [b.get(i, i) for i in range(len(val))])
    assert len(set(part)) * 12 == len(val)

    visited = set()
    cycles_seen = 0
    for e, (first, last) in enumerate(terminal):
        if e in visited:
            continue
        adj = defaultdict(list)
        for k, (i, j) in enumerate(terminal):
            if k != e:
                adj[part[i]].append((part[j], k))
                adj[part[j]].append((part[i], k))
        circuit = path(adj, part[last], part[first])
        assert circuit is not None
        assert not visited.intersection(circuit)
        visited.update([e, *circuit])
        cycles_seen += 1
        current = last
        for k in circuit:
            i, j = terminal[k]
            if part[i] != part[current]:
                i, j = j, i
            assert part[i] == part[current]
            b[current], b[i] = i, current
            current = j
        b[current], b[first] = first, current
    assert cycles_seen == len(set(part)) + 1
    for letter, v in top.items():
        assert len({val[b[i]] for i in v} | {letter}) == 4
    return tuple(b[i] for i in range(len(val))), top, part


def read(words):
    b, top, part = ends(words)
    c = tuple(i ^ 1 for i in range(len(b)))
    charts = {}
    for k in set(part):
        rows = [v for v in top.values() if part[v[0]] == k]
        assert len(rows) == 4
        options = []
        for signs in product((-1, 1), repeat=4):
            a = {}
            for v, s in zip(rows, signs):
                for j, i in enumerate(v):
                    a[i] = v[(j + s) % 3]
            w = {y: x for x, y in a.items()}
            d = {i: w[b[i]] for i in a}
            if all(d[d[d[i]]] == i for i in a):
                options.append(a)
        assert len(options) == 2
        charts[k] = options

    queue = [part[0]]
    chosen = {queue[0]: charts[queue[0]][0]}
    for k in queue:
        for i, j in chosen[k].items():
            z = part[c[i]]
            (order,) = [q for q in charts[z] if q[c[j]] == c[i]]
            if z not in chosen:
                chosen[z] = order
                queue.append(z)
            assert order == chosen[z]
    a = tuple(chosen[k][i] for i, k in enumerate(part))
    assert mul(c, mul(a, c)) == iv(a)
    assert len(set(components(b, c))) == len(charts) + 1
    return a, b, c


def test(tri, rng):
    a, b, c = flag_matchings(tri)
    for _ in range(4):
        words, sites = write_words(a, b, c, rng)
        p, q, r = read(words)
        assert mul(sites, q) == mul(b, sites)
        assert mul(sites, r) == mul(c, sites)
        if mul(sites, p) != mul(a, sites):
            p = iv(p)
        assert mul(sites, p) == mul(a, sites)
        assert decode_triangulation([p, q, r]).isoSig() == tri.isoSig()
    print("Recovered", tri.size(), "regular orbits from", len(words), "linear words.")


if __name__ == "__main__":
    rng = Random(317)
    ex = regina.Example3
    for tri in [ex.threeSphere(), ex.lens(5, 2), ex.lens(7, 2), ex.poincare()]:
        test(tri, rng)
