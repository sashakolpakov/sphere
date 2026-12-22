"""Check copied circuits with no basis information at the receiver.

Run with python3 -B worklogs/verify_copied_circuits.py.
"""

from collections import Counter, defaultdict
from random import Random


def inverse(rows):
    n = len(rows)
    a = [x | 1 << (n + i) for i, x in enumerate(rows)]
    for i in range(n):
        j = next((j for j in range(i, n) if a[j] >> i & 1), None)
        if j is None:
            return None
        a[i], a[j] = a[j], a[i]
        for j in range(n):
            if j != i and a[j] >> i & 1:
                a[j] ^= a[i]
    return [x >> n for x in a]


def multiply(A, B):
    def row(x):
        y = 0
        for i, z in enumerate(B):
            if x >> i & 1:
                y ^= z
        return y

    return [row(x) for x in A]


def join(d, u, v):
    assert u != v and u not in d and v not in d
    d[u], d[v] = v, u


def pair(d, ends):
    assert not len(ends) % 2
    for u, v in zip(ends[::2], ends[1::2], strict=True):
        join(d, u, v)


def input_graph(g, rng):
    # Three permutations, with possible repeated occurrences.
    while True:
        visits = list(zip(range(g), rng.sample(range(g), g), rng.sample(range(g), g)))
        M = [0] * g
        for i, c in enumerate(visits):
            for r in c:
                M[r] ^= 1 << i
        if inverse(M):
            break
    u = rng.sample(range(2 * g), 2 * g)
    by_row = list(zip(u[::2], u[1::2], strict=True))
    names = {x: rng.sample(range(3), 3) for x in u}
    mate, ports, circ, links = {}, {}, {}, {}
    for x, y in by_row:
        join(mate, x, y)
    for i, c in enumerate(visits):
        ends = []
        for r in c:
            x, y = by_row[r]
            p, q = (x, names[x].pop()), (y, names[y].pop())
            ports[p], ports[q] = q[1], p[1]
            circ[p] = circ[q] = i
            ends.extend([p, q] if rng.randrange(2) else [q, p])
        pair(links, ends[1:] + ends[:1])
    return M, by_row, mate, ports, circ, links


def plan(g, rng, extra=False):
    # Manufacture a prunable target B, keeping a certificate for the encoder.
    w = g + int(extra) * rng.randrange(2, g + 5)
    todo = [(j,) for j in rng.sample(range(w), w)]
    done, events = [], []
    B = [0] * g
    for r in rng.sample(range(g), g):
        kind = rng.choice(["merge"] * 4 + ["reverse", "forward", "seed"])
        if len(todo) == 1 and kind == "merge":
            kind = "reverse"
        if extra and len(todo) > g and rng.randrange(4) == 0:
            done.append(todo.pop())
        a, b = todo[0], ()
        if kind == "merge":
            b = todo[1]
            if len(a) > len(b):
                a, b = b, a
        events.append((r, kind, tuple(todo), a, b))
        for h in todo:
            x = 0
            for name in h:
                if rng.randrange(2):
                    x ^= 1 << name
            if kind == "forward" and h != a:
                pass
            elif (x.bit_count() % 2) != (h == a or h == b):
                x ^= 1 << h[0]
            B[r] |= x
        if kind == "merge":
            todo = [a + b] + todo[2:]
        else:
            done.append(todo.pop(0))
        rng.shuffle(todo)
    order = [j for h in done + todo for j in h]
    assert sorted(order) == list(range(w))
    return B, events, order


def read_words(links, words):
    local, designated, ranks, wired, ends = {}, {}, {}, {}, {}
    for v, word in words.items():
        rank, normal, bridge = Counter(), [], []
        for p, tag, mark in word:
            key = (v, p, rank[p])
            rank[p] += 1
            if tag == "normal":
                normal.append(key)
            elif tag == "bridge":
                bridge.append(key)
            else:
                assert tag == "block"
            if mark:
                assert v not in designated
                designated[v] = (key, mark)
        pair(local, normal)
        pair(local, bridge)
        ranks[v] = rank
    for (v, p), (y, q) in links.items():
        assert ranks[v][p] == ranks[y][q]
        for k in range(ranks[v][p]):
            wired[v, p, k] = (y, q, k)
    for v, (key, mark) in designated.items():
        if mark == "end":
            ends[key] = v
    return local, designated, wired, ends


def receiver(data, oracle=None, colors=None):
    # The encoder supplies oracle only for the ideal run. On replay the
    # receiver has neither the matching nor the matrix nor the witnesses.
    links, ports, words, seeds, reads, scales = data
    local, designated, wired, ends = read_words(links, words)
    installed = dict(seeds)
    graph = defaultdict(set)
    order = []
    while True:
        before = len(installed)
        for v in sorted(reads):
            if v in installed:
                continue
            p, moves = reads[v]
            dest = links[v, p]
            for cmd in moves:
                u, _ = dest
                if cmd == -1:
                    if u not in installed:
                        break
                    dest = links[installed[u], ports[dest]]
                else:
                    dest = links[u, cmd]
            else:
                join(installed, v, dest[0])
        if len(installed) == before:
            break
    assert set(reads).issubset(installed)
    while len(installed) < len(words):
        move = None
        for s in sorted(designated):
            p, kind = designated[s]
            if kind != "start" or s in installed:
                continue
            for _ in range(2 * scales[s]):
                p = wired[p]
                v, port, k = p
                if p in ends and v not in installed and scales[s] == scales[v]:
                    if oracle is not None:
                        match = oracle[s] == v
                        if not match:
                            graph[s].add(oracle[v])
                            graph[oracle[v]].add(s)
                    else:
                        match = colors[s] == colors[v]
                    if match and move is None:
                        move = s, v
                if v in installed:
                    p = (installed[v], ports[v, port], k)
                elif p in local:
                    p = local[p]
                else:
                    break
        assert move
        join(installed, *move)
        order.append(move)
    return installed, order, graph


def trial(g, rng, stats, extra=False):
    M, sites, mate, ports, circ, links = input_graph(g, rng)
    B, events, order = plan(g, rng, extra)
    L = multiply(inverse(M), B)
    assert multiply(M, L) == B
    for (r, kind, active, a, b) in events:
        if kind != "seed":
            for h in active:
                if kind != "forward" or h == a:
                    assert sum(B[r] >> j & 1 for j in h) % 2 == (h == a or h == b)
    weights = [x.bit_count() for x in L]
    W = 3 * sum(weights)
    stats["max copies"] = max(stats["max copies"], max(weights))
    stats["weighted mass"] += W
    stats["trials"] += 1

    # Name an occurrence by (site, port, local rank). Associate it to its
    # transformed column here only. These labels never reach the receiver.
    by_site = {v: [] for v in mate}
    name = {}
    for v in mate:
        rank = Counter()
        for j in order:
            for p in range(3):
                if L[circ[v, p]] >> j & 1:
                    key = (v, p, rank[p])
                    rank[p] += 1
                    by_site[v].append(key)
                    name[key] = j
    assert len(name) == 2 * W

    def crossing(key):
        v, p, k = key
        return mate[v], ports[v, p], k

    def selected(v, h):
        return [key for key in by_site[v] if name[key] in h]

    def link(key):
        v, p, k = key
        y, q = links[v, p]
        return y, q, k

    seeds, reads, scales, tags, marks = {}, {}, {}, {}, {}
    for r, kind, *_ in events:
        if kind == "seed":
            join(seeds, *sites[r])
    have = set(seeds)
    chronological = []
    for r, kind, active, a, b in events:
        v, u = sites[r]
        stats[kind] += 1
        if kind == "seed":
            continue
        start = rng.choice(selected(v, a))
        end = crossing(start)
        if kind == "forward":
            turns = {}
            for y in mate:
                if y not in have:
                    sel = [p for p in selected(y, a) if p not in (start, end)]
                    pair(turns, sel)
            pos, moves = start, []
            while True:
                pos = link(pos)
                if pos == end:
                    break
                assert len(moves) < W
                if pos[0] in have:
                    pos = crossing(pos)
                    moves.append(-1)
                else:
                    pos = turns[pos]
                    moves.append(pos[1])
            reads[v] = start[1], moves
            have.update((v, u))
            continue

        chronological.append((v, u))
        marks[start], marks[end] = "start", "end"
        mass = sum(x in a for x in name.values()) // 2
        scales[v] = scales[u] = 1 << (mass.bit_length() - 1)
        for y, tip in ((v, start), (u, end)):
            for h in active:
                sel = selected(y, h)
                if len(sel) >= 4:
                    stats["four or more copies in one history at a site"] += 1
                if h == a:
                    sel.remove(tip)
                    if b:
                        tags[tip] = "bridge"
                if h == b:
                    tags[sel.pop()] = "bridge"
                assert len(sel) % 2 == 0
                for key in sel:
                    tags[key] = "normal"
    words = {
        v: [(p[1], tags.get(p, "block"), marks.get(p)) for p in by_site[v]]
        for v in mate
    }
    data = links, ports, words, seeds, reads, scales
    actual, ideal, graph = receiver(data, oracle=mate)
    assert actual == mate
    stats["conflict edges"] += sum(map(len, graph.values())) // 2
    colors = {}
    for v, u in ideal:
        used = {colors[x] for x in graph[v] if x in colors}
        colors[v] = colors[u] = next(k for k in range(1, len(used) + 2) if k not in used)
    replay, actual_order, _ = receiver(data, colors=colors)
    assert replay == mate and actual_order == ideal
    stats["out of order"] += ideal != chronological[::-1]


def dense_inverse():
    # I + cyclic shift + shift squared. The inverse can be dense while
    # differences at offset three have weight two.
    for n in (7, 11, 28, 101):
        M = [sum(1 << ((i + h) % n) for h in range(3)) for i in range(n)]
        A = inverse(M)
        cols = [sum((x >> j & 1) << i for i, x in enumerate(A)) for j in range(n)]
        assert all(c.bit_count() >= n // 3 for c in cols)
        assert all((c ^ cols[(i + 3) % n]).bit_count() == 2 for i, c in enumerate(cols))


if __name__ == "__main__":
    dense_inverse()
    stats = Counter()
    rng = Random(39301)
    for g in (1, 2, 4, 7, 10, 16, 31):
        for h in range(30):
            trial(g, rng, stats, h % 2)
    trial(96, rng, stats, True)
    assert stats["out of order"] and stats["conflict edges"] and stats["max copies"] > 30
    print(dict(stats))
