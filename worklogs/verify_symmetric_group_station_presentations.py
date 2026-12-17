"""Check the symmetric-station routes, group and unreduced literal graph."""
from collections import deque
from random import Random

import networkx as nx
from regina import engine as regina


def product(a, b):
    return tuple(a[j] for j in b)


def inverse(a):
    out = [0]*len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def run(n, seed):
    identity = tuple(range(n+1))
    t = (0, *range(2, n+1), 1)
    acts = [t]
    for i in range(1, n+1):
        q = list(identity)
        q[0], q[i] = q[i], q[0]
        acts.append(tuple(q))
    discovery = {identity: ()}
    queue = deque([identity])
    while queue:
        g = queue.popleft()
        for label in range(1, n+1):
            q = product(g, acts[label])
            if q not in discovery:
                discovery[q] = discovery[g]+(label,)
                queue.append(q)
    stations = list(discovery)
    station = {g: i for i, g in enumerate(stations)}
    steps = [tuple(station[product(g, move)] for move in acts) for g in stations]
    routes = {}
    for g, spokes in discovery.items():
        word = [0]
        for j, label in enumerate(spokes):
            word.extend((1+(label-1-j-1) % n, 0))
        word.extend((0,)*((-1-len(spokes)) % n))
        q = 0
        for label in word:
            q = steps[q][label]
        assert stations[q] == g and len(word) <= 5*n+1
        routes[g] = word
    base = [routes[g] if i else () for i, g in enumerate(stations)]
    width = n+1
    words = []

    def edge(i, l):
        return i*width+l+1

    def lifted(i, word):
        out = []
        for l in word:
            out.append(edge(i, l))
            i = steps[i][l]
        return out, i

    def back(w):
        return [-z for z in reversed(w)]

    for i, g in enumerate(stations):
        for s in range(1, n):
            j = steps[i][0]
            k = steps[i][s+1]
            assert steps[j][s] == steps[k][0]
            words.append([edge(i, 0), edge(j, s), -edge(k, 0), -edge(i, s+1)])
        before, u = lifted(0, base[i])
        assert u == i
        for l in (0, 1):
            j = steps[i][l]
            after, v = lifted(0, base[j])
            assert v == j
            words.append(before+[edge(i, l)]+back(after))

    rng = Random(seed)
    classes = [[], []]
    for i, g in enumerate(stations):
        classes[len(discovery[g]) % 2].append(i)
    for items in classes:
        rng.shuffle(items)
        for i, j in zip(items, items[1:]):
            word = routes[product(inverse(stations[i]), stations[j])]
            row, u = lifted(i, word)
            assert u == j
            words.append(row)
    words.append([edge(0, 1)]*2)
    graph = nx.Graph()
    for w in words:
        assert len(w) % 2 == 0
        for u, v in zip(w, w[1:]+w[:1]):
            graph.add_edge(-u, v)
    assert nx.check_planarity(graph)[0]
    gp = regina.GroupPresentation(len(stations)*width)
    for w in words:
        rel = regina.GroupExpression()
        for z in w:
            rel.addTermLast(abs(z)-1, 1 if z > 0 else -1)
        gp.addRelation(rel)
    gp.simplify()
    assert gp.countGenerators() == 1 and str(gp.abelianisation()) == 'Z_2'
    print(f'n={n}, {len(stations)} stations, {len(words)} even rows, group C2 and planar literal graph.')


if __name__ == '__main__':
    for n in (2, 4):
        run(n, 103)
