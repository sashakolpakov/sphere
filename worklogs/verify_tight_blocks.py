"""Check the layered code for jumps of arbitrary tight-prefix length."""

from collections import Counter, defaultdict
from itertools import chain, combinations
from math import log2
from random import Random

from verify_all_parallel_classes import generated
from verify_residue_complements import cycles, from_cycles, inv
from verify_simultaneous_forest import comp, orbits
from verify_tight_chains import path, swap


def join(ids, i, j):
    x, y = ids[i], ids[j]
    if x == y:
        return False
    ids[:] = [x if v == y else v for v in ids]
    return True


def ranks(blocks, edges):
    x, y = map(list, blocks)
    return sum(join(ids, i, j) for i, j in edges for ids in (x, y))


def make_layers(a, b, c, rng):
    # Pull a smallest tight subword to the front at each step.
    forest = [[], []]
    ids = [orbits(a), orbits(b)]
    coarse = [t[:] for t in ids]
    last = Counter()
    layers = defaultdict(list)
    d = inv(c)
    while len(cycles(d)) < len(d):
        w = []
        g = d
        while len(cycles(g)) < len(g):
            s = rng.choice([z for z in cycles(g) if len(z) > 1])
            e = tuple(rng.sample(s, 2))
            w.append(e)
            g = inv(swap(inv(g), e))
        for m in range(1, len(w) + 1):
            jump = next((z for z in combinations(w, m) if ranks(coarse, z) == m), None)
            if jump is not None:
                break
        assert jump
        h = max(last[i] for i in chain.from_iterable(jump))
        additions = []
        for e in jump:
            d = inv(swap(inv(d), e))
            for t in range(2):
                i, j = (ids[t][k] for k in e)
                p = path(forest[t], i, j)
                if p is None:
                    assert join(coarse[t], *e)
                    forest[t].append((i, j, 0))
                    additions.append((t, len(forest[t]) - 1))
                else:
                    h = max([h] + p)
        for t, k in additions:
            i, j, _ = forest[t][k]
            forest[t][k] = (i, j, h + 1)
        for i in chain.from_iterable(jump):
            last[i] = h + 1
        layers[h + 1].append(jump)
    return [layers[j + 1] for j in range(len(layers))]


def graph_blocks(edges):
    forest = []
    idx = list(range(len(edges)))
    for k, (i, j) in enumerate(edges):
        p = path(forest, i, j)
        if p is None:
            forest.append((i, j, k))
        else:
            for u in p:
                join(idx, u, k)
    return idx, len(forest)


def packet_groups(darts, stars, faces, lengths, stats):
    # Star nodes 2i, region nodes 2i+1.
    adj = defaultdict(set)
    weight = Counter()
    for t in darts:
        i, j = 2 * stars[t], 2 * faces[t] + 1
        assert j not in adj[i]
        adj[i].add(j)
        adj[j].add(i)
        weight[j] += lengths[t]
    assert len(adj) == len(darts) + 1
    root = max(weight, key=weight.get)
    sub = {}
    heavy = {}

    def visit(i, parent):
        kids = [j for j in adj[i] if j != parent]
        sub[i] = 1 + weight[i] + sum(visit(j, i) for j in kids)
        if kids:
            heavy[i] = max(kids, key=sub.get)
        return sub[i]

    assert visit(root, -1) == len(adj) + sum(weight.values())
    total = 0
    for i in set(adj) - set(heavy.values()):
        group = set()
        while True:
            if i % 2 == 0:
                group.add(i // 2)
            if i not in heavy:
                break
            i = heavy[i]
        if not group:
            continue
        stats["multistar packets"] += len(group) > 1
        z = [t for t in darts if stars[t] in group]
        yield z
        gaps = gap_lengths(darts, lengths, z)
        total += sum(log2(1 + x) for x in gaps) - log2(1 + max(gaps))
    mass = sum(weight.values())
    bound = len(darts) + sum(log2(1 + x) for x in weight.values()) - log2(mass)
    assert total <= 8 * bound + 1e-9


def gap_lengths(darts, lengths, z):
    gaps = []
    k = darts.index(z[0])
    for t in darts[k:] + darts[:k]:
        if t in z:
            gaps.append(0)
        gaps[-1] += lengths[t]
    return gaps


def projected(p, word, stats):
    sites = list(chain.from_iterable(word))
    vert = orbits(p)
    blocks, r = graph_blocks([(vert[i], vert[j]) for i, j in word])
    stars = [(vert[s], blocks[k // 2]) for k, s in enumerate(sites)]
    stars = [stars.index(v) for v in stars]
    assert graph_blocks(list(zip(stars[::2], stars[1::2], strict=True)))[1] == r
    next_dart = [None] * len(sites)
    lengths = [0] * len(sites)
    active = []
    for v in cycles(p):
        darts = sorted(
            (j for j, s in enumerate(sites) if s in v),
            key=lambda j: (v.index(sites[j]), -j),
        )
        if not darts:
            continue
        for k, i in enumerate(darts):
            j = darts[(k + 1) % len(darts)]
            next_dart[i] = j
            lengths[i] = (
                v.index(sites[j]) - v.index(sites[i]) + len(v) * (k + 1 == len(darts))
            )
        active.append((v, darts))
    q = p
    for e in word:
        q = swap(q, e)
    walk = [i ^ 1 for i in next_dart]
    faces = orbits(walk)
    assert sorted(sum(lengths[i] for i in z) for z in cycles(walk)) == sorted(
        len(z) for z in cycles(q) if set(z).intersection(sites)
    )
    assert len(set(faces)) == len(active) + len(word) - 2 * r
    packets = []
    for v, darts in active:
        for group in packet_groups(darts, stars, faces, lengths, stats):
            gaps = gap_lengths(darts, lengths, group)
            assert sum(gaps) == len(v)
            packets.append((group, v, gaps))
    return stars, packets, q


def check(a, b, c, stats, rng):
    layers = make_layers(a, b, c, rng)
    marks = set(range(len(a)))
    u, v = a, b
    for layer in layers:
        stats["layers"] += 1
        word = list(chain.from_iterable(layer))
        sites = list(chain.from_iterable(word))
        groups = [set(chain.from_iterable(t)) for t in layer]
        assert sum(map(len, groups)) == len(set(sites))
        x, px, u = projected(u, word, stats)
        y, py, v = projected(v, word, stats)
        # The two split star lists are all that J uses.
        ids = list(range(len(sites)))
        for k in range(len(sites)):
            join(ids, k, x[k])
            join(ids, k, y[k])
        pos = 0
        assert len(set(ids)) == len(layer)
        for t in layer:
            stats["max jump"] = max(stats["max jump"], len(t))
            stats["nonunit jumps"] += len(t) > 1
            assert len(set(ids[pos : pos + 2 * len(t)])) == 1
            pos += 2 * len(t)

        # Supply one seed per component, followed by the site queue.
        todo = set(range(len(px + py)))
        ready = set()
        seeds = set()
        for k, (packet, z, gaps) in enumerate(px + py):
            i = gaps.index(max(gaps))
            for h, dart in enumerate(packet):
                start = z.index(sites[dart])
                for t in range((gaps[h] if h != i else 0) + 1):
                    if z[(start + t) % len(z)] in marks:
                        seeds.update(ids[d] for d in packet)
                        ready.add(sites[dart])
        assert seeds == set(ids)
        while todo:
            k = next(k for k in todo if any(sites[t] in ready for t in (px + py)[k][0]))
            todo.remove(k)
            packet, z, gaps = (px + py)[k]
            h = next(h for h, t in enumerate(packet) if sites[t] in ready)
            i = gaps.index(max(gaps))
            rec = gaps[:]
            rec[i] = 0
            rec[i] = len(z) - sum(rec)
            p = z.index(sites[packet[h]])
            for j in range(len(packet)):
                k = (h + j) % len(packet)
                assert sites[packet[k]] == z[p]
                ready.add(z[p])
                p = (p + rec[k]) % len(z)
        assert ready == set(sites)
        marks = set(sites)
    assert u == comp(a, inv(c)) and v == comp(b, inv(c))


def ring(m):
    return (
        from_cycles([tuple(range(0, 2 * m, 2)), tuple(reversed(range(1, 2 * m, 2)))]),
        from_cycles([(2 * i, 2 * i + 1) for i in range(m)]),
        from_cycles([(2 * i, (2 * i + 3) % (2 * m)) for i in range(m)]),
    )


def join_tables(table, gadget, i):
    n = len(table[0])
    m = len(gadget[0])
    names = (i,) + tuple(range(n, n + m - 1))
    result = []
    for p, q in zip(table, gadget, strict=True):
        t = list(range(n + m - 1))
        for j in range(m):
            t[names[j]] = names[q[j]]
        result.append(comp(p + names[1:], t))
    return tuple(result)


if __name__ == "__main__":
    rng = Random(20371)
    stats = Counter()
    for n in range(2, 18):
        for _ in range(80):
            check(*generated(n, rng), stats, rng)
    # A two-chord irreducible example of determinant two.
    check((1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0), stats, rng)
    print(dict(stats))

    extra = Counter()
    for m in range(2, 10):
        check(*ring(m), extra, rng)
    for _ in range(100):
        table = ring(2)
        for m in [2, 2, 3, 3]:
            gadget = rng.sample(ring(m), 3)
            table = join_tables(table, gadget, rng.randrange(len(table[0])))
        check(*table, extra, rng)
    print(dict(extra))
