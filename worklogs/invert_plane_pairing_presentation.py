"""Reconstruct plane pairings from cyclic lists of signed factor pairs."""
from collections import defaultdict

from verify_growing_common_power_roots import cycles


def reference_table(rows):
    factors = []
    successor = []
    for row in rows:
        if not row:
            raise ValueError("Empty row")
        start = len(factors)
        factors.extend(row)
        successor.extend([*range(start + 1, len(factors)), start])
    m = len(factors) // 2
    sources = defaultdict(list)
    targets = defaultdict(list)
    for i, (left, right) in enumerate(factors):
        sources[abs(left)].append(i)
        targets[abs(right)].append(i)
    names = set(range(1, m + 1))
    if not m or set(sources) != names or set(targets) != names:
        raise ValueError("Expected consecutive variable names")
    a, c = [-1] * (4 * m), [-1] * (4 * m)
    for name in sorted(names):
        if len(sources[name]) != 2 or len(targets[name]) != 2:
            raise ValueError("Each variable must occur twice in each role")
        u, v = sources[name]
        opposite = int(factors[u][0] != factors[v][0])
        for side in (0, 1):
            i, j = 2*u + side, 2*v + (side ^ opposite)
            c[i], c[j] = j, i
        for source, target in zip(sources[name], targets[name]):
            side = int(-factors[source][0] != factors[target][1])
            predecessor = 2*source + side
            a[predecessor] = 2*target
            a[predecessor ^ 1] = 2*successor[target] + 1
    owner = tuple(abs(left) - 1 for left, _ in factors for _ in (0, 1))
    return tuple(a), tuple(c), owner


def rotation_at_bits(a, c, owner, bits):
    return tuple(a[c[i]] if bits[owner[i]] else a[i] for i in range(len(a)))


def spanning_tree(a, c):
    vertex = {}
    for v, orbit in enumerate(cycles(a)):
        for i in orbit:
            vertex[i] = v
    parent = list(range(max(vertex.values()) + 1))

    def root(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    tree = set()
    for i, j in enumerate(c):
        if i >= j:
            continue
        u, v = root(vertex[i]), root(vertex[j])
        if u != v:
            tree.update((i, j))
            parent[u] = v
    return tree if len(tree) // 2 == len(parent) - 1 else None


def planar_realizations(rows):
    """Return the number of marked plane lifts and one (rotation, reversal, h)."""
    a, c, owner = reference_table(rows)
    tree = spanning_tree(a, c)
    if tree is None:
        return 0, None
    bouquet = tuple(a[c[i]] if i in tree else a[i] for i in range(len(a)))
    circle, = cycles(bouquet)
    index = {i: k for k, i in enumerate(circle)}
    chords = [(min(index[i], index[j]), max(index[i], index[j]), i)
              for i, j in enumerate(c) if i < j]
    graph = [[] for _ in range(max(owner) + 1)]
    for k, (p, q, i) in enumerate(chords):
        for u, v, j in chords[:k]:
            if not (u < p < v < q or p < u < q < v):
                continue
            parity = 1 ^ (i in tree) ^ (j in tree)
            graph[owner[i]].append((owner[j], parity))
            graph[owner[j]].append((owner[i], parity))
    bits = [None] * len(graph)
    components = 0
    for i in range(len(graph)):
        if bits[i] is not None:
            continue
        bits[i] = 0
        components += 1
        todo = [i]
        for u in todo:
            for v, parity in graph[u]:
                value = bits[u] ^ parity
                if bits[v] is None:
                    bits[v] = value
                    todo.append(v)
                elif bits[v] != value:
                    return 0, None
    h = tuple(i ^ 1 for i in range(len(a)))
    return 2**components, (rotation_at_bits(a, c, owner, bits), c, h)
