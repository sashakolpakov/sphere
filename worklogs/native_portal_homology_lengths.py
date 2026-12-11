"""Shortest rooted homology relations in a physically paired two-face portal."""
from collections import Counter
from heapq import heappop, heappush


def face_tree(order, rows, chords, reverse):
    """Node 0 is the region at the initial corner. A node's parent crosses one chord."""
    mate = {a: b for x, y in chords for a, b in ((x, y), (y, x))}
    parents = [-1]
    slots = {}
    stack = []
    active = 0
    for band in order:
        word = rows[band]
        entries = reversed(word) if reverse else iter(word)
        for i in range(len(word) + 1):
            gap = len(word)-i if reverse else i
            slots[band, gap] = active
            if i < len(word):
                port = next(entries)
                if stack and mate[port] == stack[-1]:
                    stack.pop()
                    active = parents[active]
                else:
                    stack.append(port)
                    parents.append(active)
                    active = len(parents)-1
    assert not stack and len(parents) == len(chords)+1
    return parents, slots


def marked_tree_edges(parents, terminals):
    """Return child IDs of the minimal subtree joining all requested terminals."""
    counts = [0] * len(parents)
    for v in terminals:
        counts[v] += 1
    total = sum(counts)
    keep = set()
    for v in reversed(range(1, len(parents))):
        if 0 < counts[v] < total:
            keep.add(v)
        counts[parents[v]] += counts[v]
    return keep


def native_graph(orders, rows, chords, free_marks=((), ()), free_lanes=(), band_labels=None):
    """Use both extremal lanes for the rim, together with supplied physical seed trees."""
    if band_labels is None:
        band_labels = {b: 1 << b for b in rows}
    free_lanes = set(free_lanes)
    edges, slots, size = [], [], 0
    for side in range(2):
        parents, lane = face_tree(orders[side], rows, chords[side], bool(side))
        free = marked_tree_edges(parents, [lane[key] for key in free_marks[side]])
        for v in range(1, len(parents)):
            edges.append((size+parents[v], size+v, int(v not in free), 0))
        slots.append({k: size+v for k, v in lane.items()})
        size += len(parents)
    for (b, k), u in slots[0].items():
        on_rim = k in (0, len(rows[b]))
        cost = 0 if on_rim or (b, k) in free_lanes else 1 + b % 2
        edges.append((u, slots[1][b,k], cost, band_labels.get(b, 0)))
    return size, edges, slots[0][0, 0]


def independent(pivots, value):
    while value:
        i = value.bit_length()
        if i not in pivots:
            pivots[i] = value
            return True
        value ^= pivots[i]
    return False


def profile(graph):
    """Return (price, physical fundamental voltage, underlying edge id) for a minimum basis."""
    size, edges, root = graph
    adj = [[] for _ in range(size)]
    for i, (u, v, cost, voltage) in enumerate(edges):
        adj[u].append((v, cost, voltage, i))
        adj[v].append((u, cost, voltage, i))
    distance = [float('inf')] * size
    parity = [0] * size
    predecessor = [-1] * size
    distance[root] = 0
    queue = [(0, root)]
    while queue:
        price, u = heappop(queue)
        if price != distance[u]:
            continue
        for v, cost, voltage, i in adj[u]:
            new = price + cost
            if new < distance[v]:
                distance[v] = new
                parity[v] = parity[u] ^ voltage
                predecessor[v] = i
                heappush(queue, (new, v))
    assert all(w < float('inf') for w in distance)
    candidates = []
    for i, (u, v, w, z) in enumerate(edges):
        value = parity[u] ^ z ^ parity[v]
        if value:
            candidates.append((distance[u] + w + distance[v], value, i))
    pivots, basis = {}, []
    for price, vector, i in sorted(candidates):
        if independent(pivots, vector):
            basis.append((price, vector, i))
    return basis, predecessor


def telescoping(p):
    """Direct slot construction for the inexpensive seed of the insertion chart."""
    n = len(p)
    if sorted(p) != list(range(n)) or n == 0:
        raise ValueError('a nonempty permutation of zero-based ranks is required')
    lower = [tuple(2*n+2*s+1 for s in sorted(range(t), key=lambda s: -p[s]) if p[s] < j)
             for t, j in enumerate(p)]
    active = [6*j+i for j in range(n) for i in (1, 5)]
    tails = [6*n+2*t for t in range(n)]
    words = {b: () for b in range(8*n+1)}
    words[0] = tuple(-i for i in reversed(range(1, 4*n+1)))
    for j, b in enumerate(active, 1):
        words[b] = (j,)
    marks = {b: 0 for b in words}
    for t, j in enumerate(p):
        a, b, z = 6*j+3, tails[t]+1, 2*n+2*t+1
        suffix = lower[t]
        prefix = tuple(-s for s in reversed(suffix))
        words[a-1], words[a+1] = suffix, (*prefix, -z)
        words[a] = words[b-1] = (*prefix, z, *suffix)
        words[b] = (*prefix, z+1, *(lower[t+1] if t+1 < n else ()))
        active.extend((a, b))
        marks[a] = marks[b] = marks[b-1] = len(suffix)
        marks[a+1] = len(words[a+1])
    forward = [0, *range(2,8*n+1,2), *active]
    backward = [0, *(b for i in reversed(range(1,4*n+1)) for b in (2*i,2*i-1))]
    rows, labels = {}, []
    for b, word in words.items():
        rows[b] = list(range(len(labels), len(labels)+len(word)))
        labels.extend(word)
    start = forward.index(tails[0])
    chords = []
    for order in (forward[start:]+forward[:start], list(reversed(backward))):
        stack, face = [], []
        for b in order:
            for a in rows[b]:
                if stack and labels[stack[-1]] == -labels[a]:
                    face.append((stack.pop(), a))
                else:
                    stack.append(a)
        assert not stack
        chords.append(face)
    tracked = {b: 1 << t for t, b in enumerate(tails)}
    lanes = list(marks.items())
    first = [(b, k) for b, k in lanes if b not in tracked]
    first.extend([(tails[0], 0), (tails[-1], len(rows[tails[-1]]))])
    return (forward, backward), rows, chords, (first, lanes), lanes, tracked


def price_histogram(p):
    data = telescoping(p)
    basis, _ = profile(native_graph(*data))
    assert len(basis) == len(p)
    return Counter(w for w, _, _ in basis)
