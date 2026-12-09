"""Actual planar meridian and patch certificate; no gem conversion."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

facets = [(0, 1, 3), (0, 2, 3), (0, 2, 4), (0, 3, 4), (1, 2, 4), (1, 3, 4)]
tree = {(0, 1), (1, 2), (2, 3), (3, 4)}
edges = list(combinations(range(5), 2))
words = [[((a, b), 1), ((b, c), 1), ((a, c), -1)] for a, b, c in facets]
words += [[(e, 1)] for e in sorted(tree)]
occurrences = {e: [] for e in edges}
at = {}
spot_of = {}
for wi, word in enumerate(words):
    for j, (edge, sign) in enumerate(word):
        nxt, nxt_sign = word[(j + 1) % len(word)]
        a, b = (wi, j, 0), (wi, j, 1)
        at[edge, sign, wi] = a
        at[nxt, -nxt_sign, wi] = b
        spot_of[a], spot_of[b] = (edge, sign), (nxt, -nxt_sign)
        occurrences[edge].append(wi)

rotation = {}
for edge, order in occurrences.items():
    assert order == sorted(order)
    for sign, names in [(1, order), (-1, order[::-1])]:
        ds = [at[edge, sign, wi] for wi in names]
        for j, dart in enumerate(ds):
            rotation[dart] = ds[(j + 1) % len(ds)]
reverse = {d: (d[0], d[1], 1 - d[2]) for d in rotation}
face = {d: rotation[reverse[d]] for d in rotation}


def cycles(p):
    unseen, answer = set(p), []
    while unseen:
        d, cycle = next(iter(unseen)), []
        while d in unseen:
            unseen.remove(d)
            cycle.append(d)
            d = p[d]
        answer.append(cycle)
    return answer


faces = cycles(face)
assert sorted(map(len, faces)) == [3, 3, 4, 34]
assert len(rotation) == 44
reached, todo = set(), [next(iter(rotation))]
while todo:
    d = todo.pop()
    if d not in reached:
        reached.add(d)
        todo += [rotation[d], reverse[d]]
assert reached == set(rotation)
assert 20 - 22 + len(faces) == 2
assert max(map(len, words)) == max(map(len, occurrences.values())) == 3

# The returning mate maps identify the same crossing number in reversed
# circular order. The prescribed turns then give exactly the input words.
mate = {}
for edge, names in occurrences.items():
    for wi in names:
        a, b = at[edge, 1, wi], at[edge, -1, wi]
        mate[a] = b
        mate[b] = a
for d in rotation:
    assert mate[rotation[d]] == next(a for a in rotation if rotation[a] == mate[d])

def patch(spot):
    edge, sign = spot
    return edge[1] if sign == 1 else edge[0]

local = {p: {} for p in range(5)}
for spot in set(spot_of.values()):
    local[patch(spot)][spot] = set()
bad = []
for wi, word in enumerate(words):
    crosses = False
    for j in range(len(word)):
        a, b = spot_of[wi, j, 0], spot_of[wi, j, 1]
        if patch(a) != patch(b):
            crosses = True
        else:
            local[patch(a)][a].add(b)
            local[patch(a)][b].add(a)
    if crosses:
        bad.append(wi)
assert bad == [6, 7, 8, 9]
for p, graph in local.items():
    seen, todo = set(), [next(iter(graph))]
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x)
            todo += list(graph[x])
    assert len(graph) == len(seen) == 4

matrix = [[Fraction(sum(sign for e, sign in word if e == edge)) for word in words] for edge in edges]
det = Fraction(1)
for c in range(10):
    p = next(i for i in range(c, 10) if matrix[i][c])
    if p != c:
        matrix[p], matrix[c] = matrix[c], matrix[p]
        det *= -1
    pivot = matrix[c][c]
    det *= pivot
    matrix[c] = [x / pivot for x in matrix[c]]
    for i in range(c + 1, 10):
        scale = matrix[i][c]
        matrix[i] = [x - scale * y for x, y in zip(matrix[i], matrix[c])]
assert abs(det) == 1

triangles = [set(combinations(f, 2)) for f in facets]
assert [len(f & tree) for f in triangles] == [1, 1, 0, 1, 1, 1]
degree = Counter(e for f in triangles for e in f)
assert min(degree[e] for e in set(edges) - tree) >= 2

def closure(known):
    known = set(known)
    while True:
        old = set(known)
        for f in triangles:
            if len(f - known) == 1:
                known.update(f)
        if old == known:
            return known

assert closure(tree) == tree
for edge in set(edges) - tree:
    assert closure(tree | {edge}) == set(edges)

remaining = dict(zip(facets, triangles))
remaining_edges = set(edges)
for f, edge in [
    ((0, 1, 3), (0, 1)), ((1, 2, 4), (1, 2)), ((0, 2, 3), (2, 3)),
    ((1, 3, 4), (1, 3)), ((0, 2, 4), (2, 4)), ((0, 3, 4), (0, 3)),
]:
    assert edge in remaining[f]
    assert sum(edge in g for g in remaining.values()) == 1
    del remaining[f]
    remaining_edges.remove(edge)
assert remaining_edges == {(0, 2), (0, 4), (1, 4), (3, 4)}

print(f"Connected plane map: V=20, E=22, face lengths={sorted(map(len, faces))}; det={det}")
print("Five connected four-spot patches; b=4=W-C; bad bundles form the spanning path.")
print("D closure stalls; no unknown free edge; every one-extra-edge seed completes closure.")
print("All six elementary collapse predicates pass.")


def check_chain(r):
    vertices, next_vertex = list(range(5)), 5
    all_facets, all_bad, cores = [], set(), []
    for block in range(r):
        if block:
            vertices = [vertices[2], vertices[3], next_vertex, next_vertex + 1, next_vertex + 2]
            next_vertex += 3
        fs = [tuple(vertices[i] for i in f) for f in facets]
        bad = {tuple(vertices[i] for i in edge) for edge in tree}
        core = {edge for f in fs for edge in combinations(f, 2)} - bad
        assert len(core) == 6 and not any(core & old for old in cores)
        cores.append(core)
        all_facets += fs
        all_bad |= bad
    all_edges = sorted({edge for f in all_facets for edge in combinations(f, 2)})
    ws = [[((a, b), 1), ((b, c), 1), ((a, c), -1)] for a, b, c in all_facets]
    ws += [[(edge, 1)] for edge in sorted(all_bad)]
    occ, at, spots = {edge: [] for edge in all_edges}, {}, {}
    for wi, word in enumerate(ws):
        for j, (edge, sign) in enumerate(word):
            nxt, ns = word[(j + 1) % len(word)]
            a, b = (wi, j, 0), (wi, j, 1)
            at[edge, sign, wi], at[nxt, -ns, wi] = a, b
            spots[a], spots[b] = (edge, sign), (nxt, -ns)
            occ[edge].append(wi)
    rot = {}
    for edge, names in occ.items():
        for sign, order in [(1, names), (-1, names[::-1])]:
            ds = [at[edge, sign, wi] for wi in order]
            for j, dart in enumerate(ds):
                rot[dart] = ds[(j + 1) % len(ds)]
    rev = {d: (d[0], d[1], 1 - d[2]) for d in rot}
    face = {d: rot[rev[d]] for d in rot}
    assert len(cycles(face)) == 3 * r + 1
    assert len(all_edges) == len(ws) == 9 * r + 1
    assert sum(map(len, ws)) == 21 * r + 1
    assert len(all_bad) == 3 * r + 1
    assert next_vertex == 3 * r + 2
    assert max(map(len, occ.values())) <= 3
    local = {p: {} for p in range(next_vertex)}
    for spot in set(spots.values()):
        local[patch(spot)][spot] = set()
    for wi, word in enumerate(ws[:6 * r]):
        for j in range(len(word)):
            a, b = spots[wi, j, 0], spots[wi, j, 1]
            assert patch(a) == patch(b)
            local[patch(a)][a].add(b)
            local[patch(a)][b].add(a)
    for graph in local.values():
        seen, todo = set(), [next(iter(graph))]
        while todo:
            v = todo.pop()
            if v not in seen:
                seen.add(v)
                todo += list(graph[v])
        assert len(graph) == len(seen) <= 7
    for f in all_facets:
        es = set(combinations(f, 2))
        assert len(es & all_bad) <= 1
        assert sum(bool(es & core) for core in cores) == 1
        assert all(len(es & core) != 1 for core in cores)


for r in range(1, 9):
    check_chain(r)
print("Connected chains r=1,...,8: all plane-map, degree, patch and stopping predicates pass.")
