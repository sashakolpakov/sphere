"""Verify the odd-window inverse from two known permutations and local indices."""

from collections import Counter, defaultdict
from itertools import permutations
from random import Random

from verify_odd_window_path_decoder import integral, read
from verify_odd_window_singletons import make_j
from verify_three_letter_square_root import inv, mul, orbits, rank2


def components(vertices, edges):
    sets = [{v} for v in vertices]
    for edge in edges:
        meet = [s for s in sets if s & edge]
        sets = [s for s in sets if not s & edge] + [set().union(*meet)]
    return sets


def disclosure(edges):
    selected = set()
    for c in components(set().union(*edges), edges):
        part = [s for s in edges if c & s]
        first = min(c)
        selected.add(first)
        known = {first}
        while True:
            for s in part:
                if len(s - known) == 1:
                    known |= s
                    break
            else:
                fresh = set().union(*(s for s in part if not s & known))
                if not fresh:
                    break
                frontier = set().union(*(s for s in part if s & known))
                x = min(fresh & frontier)
                selected.add(x)
                known.add(x)
        assert 2 * len(c & selected) <= len(c)
    assert len(selected) <= len(edges)
    return selected


def decode(r, m, idle, odd, seeds, walks, phases):
    h = mul(m, r)
    l = inv(r)
    halves = {i: tuple(s) for s in orbits(h) for i in s}
    _, d = read(r, m, idle)
    for i in odd:
        s = halves[i]
        for k, x in enumerate(s):
            d[x] = s[(k + (len(s) + 1) // 2) % len(s)]

    def install(i, j):
        a, b = halves[i], halves[j]
        assert a != b and len(a) == len(b)
        i = a[0]
        j = b[phases[i]]
        while i not in d:
            d[i] = j
            d[j] = h[i]
            i, j = h[i], h[j]
        assert d[i] == j

    for i, j in seeds:
        install(i, j)
    for start, indices in sorted(walks):
        path = [start]
        for k in indices:
            path.append(halves[l[path[-1]]][k])
        assert path.pop() == start
        if len(path) == 6:
            for i, k in zip(path, path[3:]):
                install(i, k)
        else:
            assert len(path) == 4
            install(start, path[2])
    while len(d) < len(r):
        arrows = {r[i]: k for i, k in d.items()}
        for i, k in arrows.items():
            if k in arrows and arrows[k] not in arrows:
                a = l[arrows[k]]
                assert a not in d
                u, v = a, i
                while u not in d:
                    d[u] = v
                    d[v] = h[u]
                    u, v = h[u], h[v]
                assert d[u] == v
                break
        else:
            raise AssertionError("forced closure stalled")
    return tuple(d[i] for i in range(len(r)))


def rotations(t):
    for i in range(3):
        yield t[i:] + t[:i]


def check(d, j, stats):
    r, m = mul(inv(j), d), mul(d, j)
    l, h = inv(r), mul(m, r)
    idle = {i for i in range(len(d)) if j[i] == i}
    halves = {i: tuple(s) for s in orbits(h) for i in s}
    sign = [0] * len(d)
    odd = set()
    names = set()
    for s in orbits(d):
        if idle.intersection(s):
            continue
        if len(s) % 2:
            odd.add(s[0])
            continue
        a = min(s) + 1
        names.add(a)
        for k, i in enumerate(s):
            sign[i] = (-1) ** k * a

    def group(i):
        return abs(sign[i])

    def labels(s):
        return tuple(sign[i] for i in s)

    triples = [tuple(t) for t in orbits(j) if len(t) == 3]
    assert rank2(len(d), list(map(labels, triples))) == len(d) - len(names)
    bank = defaultdict(list)
    for t in triples:
        val = tuple(sum((v == x) - (v == -x) for v in labels(t)) for x in sorted(names))
        if any(val):
            bank[val].append(t)
    opposite = []
    parallel = []
    cancel = []
    for v, ts in bank.items():
        w = tuple(-x for x in v)
        if w > v:
            continue
        assert len(ts) == len(bank[w])
        for t, u in zip(ts, bank[w]):
            if sum(map(abs, v)) == 3:
                matches = [
                    s for s in rotations(u) if labels(t) == tuple(-x for x in labels(s))
                ]
                if matches:
                    a = matches[0]
                    parallel.append((t[0], a[1], t[2], a[0], t[1], a[2]))
                else:
                    support = set(map(group, t))
                    assert len(support) == 3
                    opposite.append(support)
            else:

                def rotate(q):
                    return next(a for a in rotations(q) if sign[a[1]] == -sign[a[2]])

                x, y = rotate(t), rotate(u)
                assert sign[x[0]] == -sign[y[0]]
                cancel.append((x, y))
    seeds = disclosure(opposite)
    stats["disclosed"] += len(seeds)
    known = seeds | {0}

    def close():
        while True:
            for t in triples:
                rest = [group(i) for i in t if group(i) not in known]
                if len(rest) == 1:
                    known.add(rest[0])
                    stats["forced"] += 1
                    break
            else:
                return

    walks = []
    charged = set()

    def walk(path):
        touched = set(map(group, path))
        assert not charged & touched
        charged.update(touched)
        code = [halves[l[i]].index(k) for i, k in zip(path, path[1:] + path[:1])]
        walks.append((path[0], code))
        stats["walk " + str(len(path))] += 1

    close()
    for path in parallel:
        if not known.intersection(map(group, path)):
            walk(path)
            known.update(map(group, path))
            close()
    edges = []
    for t in triples:
        rest = [group(i) for i in t if group(i) not in known]
        if len(rest) == 2:
            edges.append(set(rest))
        assert len(rest) != 1
    parts = components(names - known, edges)
    part = {x: k for k, s in enumerate(parts) for x in s}
    links = {}
    paths = {}
    for x, y in cancel:
        a = group(x[0])
        if a not in known:
            v = part[a]
            links[v] = {part[group(x[1])], part[group(y[1])]}
            paths[v] = (x[0], x[2], y[0], y[2])
    assert len(links) == len(parts)
    reach = {v: {v} | links[v] for v in links}
    for u in links:
        for v in links:
            if u in reach[v]:
                reach[v] |= reach[u]
    sinks = {frozenset(s) for s in reach.values() if all(reach[v] == s for v in s)}
    for s in sinks:
        path = paths[min(s)]
        walk(path)
        known.add(group(path[0]))
    close()
    assert known == names | {0}
    disclosed = [(x - 1, d[x - 1]) for x in seeds]
    active = [i for i, _ in disclosed]
    for start, indices in walks:
        active.append(start)
        if len(indices) == 6:
            for k in indices[:2]:
                active.append(halves[l[active[-1]]][k])
    phases = {halves[t][0]: halves[d[t]].index(d[halves[t][0]]) for t in active}
    got = decode(r, m, idle, odd, disclosed, walks, phases)
    assert got == d and mul(got, l) == j
    stats["instances"] += 1


def signed_examples(n, rng):
    # Paired cyclic words with full column rank, independent of the Euler test.
    # A cycle of cancellations tests the sink rule with unequal half lengths.
    rows = []
    names = list(range(1, n + 1))
    for x in names:
        y = 1 + x % n
        rows.append((x, y, -y))
    if rng.randrange(2):
        for _ in range(n):
            rows.append(tuple(rng.sample(names, 3)))
    words = []
    for a, b, c in rows:
        words.extend([(a, b, c), (-a, -b, -c) if rng.randrange(2) else (-a, -c, -b)])
    j = make_j([3] * len(words))
    d = list(j)
    occ = defaultdict(list)
    for i, x in enumerate(x for t in words for x in t):
        occ[x].append(i)
    for x in names:
        rng.shuffle(occ[x])
        rng.shuffle(occ[-x])
        s = [i for pair in zip(occ[x], occ[-x]) for i in pair]
        for i, k in zip(s, s[1:] + s[:1]):
            d[i] = k
    return tuple(d), j


def main():
    stats = Counter()
    for sizes in [(3,), (3, 1), (3, 1, 1), (3, 3)]:
        j = make_j(sizes)
        for d in permutations(range(len(j))):
            if integral(d, j):
                check(d, j, stats)
    print("Integral test", dict(stats))
    stats = Counter()
    rng = Random(478)
    for n in range(3, 17):
        for _ in range(8):
            check(*signed_examples(n, rng), stats)
    print("Signed inputs", dict(stats))
    assert all(stats[x] for x in ("walk 4", "walk 6", "disclosed", "forced"))


if __name__ == "__main__":
    main()
