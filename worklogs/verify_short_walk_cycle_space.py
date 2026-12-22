"""Check the short-walk reconstruction of a labelled subcubic graph."""

from collections import Counter, defaultdict
from itertools import pairwise
from random import Random

from verify_opposite_conjugates import (
    check,
    cycles,
    inv,
    mul,
    names,
    regina,
)
from verify_pure_square_trees import Forest


def graph(edges):
    sites = defaultdict(dict)
    for i, (u, v) in enumerate(edges):
        assert u != v
        sites[u][i] = v
        sites[v][i] = u
    assert max(map(len, sites.values())) <= 3
    return sites


def fundamental(edges):
    f = Forest()
    tree = defaultdict(dict)
    extra = []
    for i, (u, v) in enumerate(edges):
        if f.add(u, v):
            tree[u][i] = v
            tree[v][i] = u
        else:
            extra.append(i)
    start = edges[0][0]
    todo = [start]
    path = {start: set()}
    for u in todo:
        for i, v in tree[u].items():
            if v not in path:
                path[v] = path[u] | {i}
                todo.append(v)
    assert len(todo) == len(tree)
    return [path[edges[i][0]] ^ path[edges[i][1]] ^ {i} for i in extra]


def parts(cols):
    f = Forest()
    for s in cols:
        i = min(s)
        for j in s:
            f.add(i, j)
    return {i: f.root(i) for i in f.parent}


def deletion(masks, i):
    # A single tree exchange puts i in the cotree. Omit its new circuit.
    bit = 1 << i
    pivot = next(s for s in masks if s & bit)
    components = []
    for mask in masks:
        row = mask ^ pivot if mask & bit else mask
        if not row:
            continue
        j = 0
        while j < len(components):
            if components[j] & row:
                row |= components.pop(j)
            else:
                j += 1
        components.append(row)
    out = {}
    for k, m in enumerate(components):
        while m:
            x = m & -m
            out[x.bit_length() - 1] = k
            m ^= x
    return out


def order_cycle(S, comp, edges, sites, visits):
    # The given order supplies all names. Use the true circuit only for encoding.
    vertex = {}
    for i in S:
        for u in edges[i]:
            adjacent = set(sites[u]) & comp.keys()
            vertex[u] = (1, comp[min(adjacent)]) if adjacent else (0, u)
    inc = defaultdict(list)
    for i in S:
        for u in edges[i]:
            inc[vertex[u]].append(i)
    assert len(inc) == len(S) and all(len(v) == 2 for v in inc.values())
    reps = {}
    for i, j in sorted(comp.items()):
        reps.setdefault(j, i)
    marks = {i: (2, i) for i in S}
    marks.update({i: (1, j) for j, i in reps.items()})
    line = []
    i = min(S)
    u = vertex[edges[i][0]]
    for _ in S:
        line.extend([u, (2, i)])
        x, y = (vertex[v] for v in edges[i])
        u = x if u == y else y
        s, t = inc[u]
        i = t if s == i else s
    assert len(set(line)) == len(line)
    ordered = [marks[i] for i in visits if i in marks]
    n = len(line)
    pos = {e: k for k, e in enumerate(line)}
    jumps = [(pos[y] - pos[x] + n // 2) % n - n // 2 for x, y in pairwise(ordered)]
    # Decode from signed distances, naming isolated vertices by position.
    out = [None] * n
    j = int(ordered[0][0] == 2)
    for e, t in zip(ordered, [0, *jumps], strict=True):
        j = (j + t) % n
        out[j] = e
    slots = {}
    pairs = []
    for k in range(0, n, 2):
        twin = (out[k - 1][1], out[(k + 1) % n][1])
        if out[k] is None:
            pairs.append(tuple(sorted(twin)))
        else:
            slots[out[k][1]] = twin
    return pairs, slots, sum(map(abs, jumps))


def verify_space(edges, walk, mark):
    cols = fundamental(edges)
    sites = graph(edges)
    block = parts(cols)
    classes = defaultdict(set)
    vec = [0] * len(edges)
    for j, s in enumerate(cols):
        for i in s:
            vec[i] |= 1 << j
    for i in block:
        classes[vec[i]].add(i)
    assert {i for i, m in enumerate(vec) if m} == set(block)
    choices = {
        tuple(sorted((a, b, a ^ b)))
        for a in classes
        for b in classes
        if a ^ b in classes
    }
    assert len(choices) <= 2 * len(edges)
    # Use compact class names for pair lookups. Powers of two can collide
    # repeatedly under Python's integer hash on large inputs.
    name = {x: i for i, x in enumerate(classes)}
    reconstructed = []
    slots = {}
    total = 0
    visits = [walk[t][1] for t in sorted(mark)]
    assert sorted(visits) == list(range(len(edges)))
    masks = defaultdict(list)
    for col in cols:
        masks[block[min(col)]].append(sum(1 << i for i in col))
    needed = defaultdict(set)
    for row in choices:
        for x in row:
            needed[x].update(set(row) - {x})
    for m, S in classes.items():
        j = min(S)
        comp = deletion(masks[block[j]], j)
        pairs, endpoints, cost = order_cycle(S, comp, edges, sites, visits)
        total += cost
        reconstructed.extend(pairs)
        for n in needed[m]:
            hits = {comp[i] for i in classes[n]}
            assert len(hits) == 1
            slots[name[m], name[n]] = endpoints[hits.pop()]
    assert total <= 2 * len(walk)
    actual = []
    for s in sites.values():
        row = tuple(sorted(i for i in s if vec[i]))
        if not row:
            continue
        actual.append(row)
        if len(row) == 3:
            x, y, z = map(vec.__getitem__, row)
            assert tuple(sorted((x, y, z))) in choices
            triple = sorted((x, y, z))
            look = [
                slots[name[u], name[v]] for u, v in zip(triple, triple[1:] + triple[:1])
            ]
            bits = [
                pair.index(next(i for i in row if vec[i] == m))
                for m, pair in zip(triple, look)
            ]
            reconstructed.append(tuple(sorted(pair[b] for b, pair in zip(bits, look))))
    assert Counter(actual) == Counter(reconstructed)
    verify_bridges(sites, block, walk, mark)


def verify_bridges(sites, block, walk, mark):
    # Encode a trail of internal, down and up steps with outgoing ports.
    def node(u):
        labs = {block[i] for i in sites[u] if i in block}
        assert len(labs) <= 1
        return (1, labs.pop()) if labs else (0, u)

    entry = {node(walk[0][0]): walk[0][0]}
    path = [node(walk[0][0])]
    stack = []
    close = {}
    internal = {}
    ports = {}
    tags = {}
    for t, (u, i, v) in enumerate(walk):
        assert u == walk[t - 1][2] and sites[u][i] == v and node(u) == path[-1]
        if t in mark:
            tags[t] = i
        ports[t] = sorted(sites[u]).index(i)
        if i in block:
            assert node(u) == node(v)
            internal[t] = True
        elif len(path) > 1 and node(v) == path[-2]:
            path.pop()
            close[stack.pop()] = t
        else:
            path.append(node(v))
            entry.setdefault(node(v), v)
            stack.append(t)
    assert not stack and len(path) == 1
    # Read all visits to a node at once, skipping nested excursions.
    todo = [[(0, len(walk))]]
    seen = set()
    for intervals in todo:
        steps = []
        hit = set()
        for lo, hi in intervals:
            t = lo
            while t < hi:
                steps.append(t)
                if t in internal:
                    if t in tags:
                        hit.add(block[tags[t]])
                    t += 1
                else:
                    t = close[t] + 1
            assert t == hi
        actual = node(walk[intervals[0][0]][0])
        assert actual not in seen
        seen.add(actual)
        assert hit == ({actual[1]} if actual[0] else set())
        children = defaultdict(list)
        for lo, hi in intervals:
            u = entry[actual]
            t = lo
            while t < hi:
                i = sorted(sites[u])[ports[t]]
                if t in tags:
                    assert tags[t] == i
                if t in internal:
                    u = sites[u][i]
                    t += 1
                else:
                    children[(u, ports[t])].append((t + 1, close[t]))
                    if close[t] in tags:
                        assert tags[close[t]] == i
                    t = close[t] + 1
            assert u == entry[actual]
        todo.extend(children.values())
    assert seen == set(entry)


def tour(edges, rng):
    sites = graph(edges)
    start = edges[0][0]
    walk = []
    seen = set()

    def dfs(u):
        for i in rng.sample(list(sites[u]), len(sites[u])):
            if i in seen:
                continue
            seen.add(i)
            v = sites[u][i]
            walk.append((u, i, v))
            dfs(v)
            walk.append((v, i, u))

    dfs(start)
    idx = defaultdict(list)
    for _ in range(2 * len(edges)):
        i = rng.choice(list(sites[start]))
        v = sites[start][i]
        walk.extend([(start, i, v), (v, i, start)])
    for t, (_, i, _) in enumerate(walk):
        idx[i].append(t)
    verify_space(edges, walk, {rng.choice(row) for row in idx.values()})


def square(p, r):
    q = len(p)
    A = mul(inv(p), r, p)
    C = mul(inv(r), p, r)
    v = mul(inv(p), r)
    lam = names(mul(C, A))
    h = [(1 << lam[i]) ^ (1 << lam[C[i]]) for i in range(q)]
    rows = [h[i] ^ h[v[i]] ^ h[v[C[i]]] for i in range(q)]
    left, right = names(C), names(r)
    edges = [(left[i], q + right[i]) for i in range(q)]
    for perm in (C, r):
        for row in cycles(perm):
            acc = 0
            for i in row:
                acc ^= rows[i]
            assert acc == 0
    rank = {}
    for w in rows:
        while w and w.bit_length() in rank:
            w ^= rank[w.bit_length()]
        if w:
            rank[w.bit_length()] = w
    assert len(rank) == len(fundamental(edges)) == len(set(lam.values())) - 1
    check_order(A, C, r, edges)


def check_order(A, C, r, edges):
    # Record a fixed spanning tree on A,C names. Expand A via r,C.
    paths = [(A, [inv(r), C, r, inv(C), r]), (C, [C])]
    steps = []
    todo = [0]
    seen = {0}
    kids = defaultdict(list)
    for i in todo:
        for perm, w in paths:
            j = perm[i]
            if j not in seen:
                seen.add(j)
                todo.append(j)
                kids[i].append((j, w))
    assert len(todo) == len(A)

    def trace(i):
        steps.append((i, None))
        for j, w in kids[i]:
            steps.append((i, w))
            trace(j)
            steps.append((j, [inv(x) for x in w[::-1]]))

    trace(0)
    walk = []
    mark = set()
    for i, w in steps:
        if w is None:
            u, v = edges[i]
            mark.add(len(walk))
            walk.extend([(u, i, v), (v, i, u)])
        else:
            for perm in w:
                j = perm[i]
                u, v = edges[i]
                if u != edges[j][0]:
                    assert v == edges[j][1]
                    walk.extend([(u, i, v), (v, j, edges[j][0])])
                i = j
    assert len(walk) <= 22 * len(edges)
    verify_space(edges, walk, mark)


if __name__ == "__main__":
    rng = Random(701)
    # A binary tree, a cycle of digons, and nested pieces connected by bridges.
    for n in (4, 17, 50):
        forest = [((i - 1) // 2, i) for i in range(1, n)]
        ring = [(2 * j, 2 * j + 1) for j in range(n) for _ in range(2)]
        ring += [(2 * j + 1, 2 * ((j + 1) % n)) for j in range(n)]
        branches = [(i, (i + 1) % n) for i in range(n)]
        for i in range(n):
            a = n + 3 * i
            branches.extend(
                [(i, a), (a, a + 1), (a, a + 2), (a + 1, a + 2), (a + 1, a + 2)]
            )
        for fixture in (forest, ring, branches):
            for _ in range(5):
                rng.shuffle(fixture)
                tour(fixture, rng)
    print("Replayed marked walks with series classes and nested bridges.")
    for sph in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        check(sph, square)
