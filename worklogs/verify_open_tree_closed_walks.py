"""Run python3 -B worklogs/verify_open_tree_closed_walks.py."""

import itertools
from collections import defaultdict
from random import Random

from verify_alternating_paired_products import check_det
from verify_direct_paired_walks import construct as direct_walks
from verify_letter_choices import Symmetric, chart
from verify_positive_three_letter_return import inv, mul, orbits
from verify_static_coset_intervals import permutation
from verify_two_block_return_endomorphism import eliminate


def components(links, nodes=()):
    adj = defaultdict(set)
    for a, b in links:
        adj[a].add(b)
        adj[b].add(a)
    labels, num = {}, 0
    for root in set(nodes) | set(adj):
        if root in labels:
            continue
        labels[root] = num
        queue = [root]
        for a in queue:
            for b in adj[a]:
                if b not in labels:
                    labels[b] = num
                    queue.append(b)
        num += 1
    return labels, num


def rotations(edges, closed, opened, positive):
    words = closed + opened
    uses, edge, cycles = [[] for _ in edges], [], []
    for t, word in enumerate(words):
        assert word
        assert all(edges[a][1] == edges[b][0] for a, b in itertools.pairwise(word))
        loop = edges[word[0]][0] == edges[word[-1]][1]
        assert loop == (t < len(closed))
        assert not loop or len(word) % 2 == 0
        cycle = []
        for e in word:
            cycle.append(len(edge))
            uses[e].append(len(edge))
            edge.append(e)
        cycles.append(cycle)
    for e, (s, t) in enumerate(edges):
        assert uses[e] and (s in positive) != (t in positive)
        if s not in positive:
            uses[e].reverse()
    return permutation(uses), permutation(cycles), cycles, edge


def test_labels(
    edges, positive, R, P, edge, endpoints, S, E, component, closed_count, rng
):
    """Build actual noncommuting l,m and transport one value per component."""
    group = Symmetric(3)
    back = group.back

    def sample():
        return rng.randrange(6)

    nodes = {v for pair in edges for v in pair}
    adj = defaultdict(list)
    for s, t, f in endpoints:
        adj[s].append((t, f))
        adj[t].append((s, f))
    m = {v: sample() for v in nodes}
    offsets = {value: sample() for value in set(component.values())}
    values = {n: offsets[label] for n, label in component.items()}

    def sign(v, x):
        return x if v in positive else back[x]

    root = min(nodes)
    left = {root: sample()}
    queue = [root]
    for v in queue:
        for w, f in adj[v]:
            if w in left:
                continue
            x = sign(v, group(back[left[v]], values[v, f], m[v]))
            left[w] = group(values[w, f], m[w], back[sign(w, x)])
            queue.append(w)
    assert set(left) == nodes
    F = {}
    for (v, f), y in values.items():
        x = sign(v, group(back[left[v]], y, m[v]))
        assert F.setdefault(f, x) == x
    A, B = [], []
    for s, t in edges:
        a = group(back[left[s]], left[t])
        b = group(back[m[s]], m[t])
        if s not in positive:
            a, b = b, a
        A.append(a)
        B.append(b)
    X = [group(back[F[S[i][1]]], A[e]) for i, e in enumerate(edge)]
    assert X == [group(B[e], F[E[i][1]]) for i, e in enumerate(edge)]
    W = [group(X[R[i]], back[X[i]]) for i in range(len(X))]
    for i in range(len(X)):
        assert W[P[i]] == group(back[X[i]], W[i], X[i])
    for j, row in enumerate(orbits(P)):
        if j < closed_count:
            power = group.power(W[row[0]], len(row) // 2)
            assert group(power, *(X[i] for i in row)) == 0
        else:
            assert all(W[i] == 0 for i in row)
    if len(offsets) == 1:
        assert not any(W)
    return any(W), any(group(a, b) != group(b, a) for a, b in zip(A, B))


def verify(edges, closed, opened, positive, expected, rng):
    R, P, cycles, edge = rotations(edges, closed, opened, positive)
    n = len(P)
    vertices = {v for e in edges for v in e}
    local, ends = defaultdict(list), defaultdict(list)
    for e, (s, t) in enumerate(edges):
        ends[s].append((e, 0))
        ends[t].append((e, 1))
    closures = {c[-1] for c in cycles[len(closed) :]}
    for i in set(range(n)) - closures:
        a, b = edge[i], edge[P[i]]
        assert edges[a][1] == edges[b][0]
        local[edges[a][1]].append(((a, 1), (b, 0)))
    assert all(components(local[v], ends[v])[1] == 1 for v in vertices)
    assert len(opened) == len(vertices) - 1
    assert chart(R, P) == (1, 2)
    D = mul(R, P)
    L = mul(R, P, R, inv(P))
    face = {i: c[0] for c in orbits(L) for i in c}
    S = [(edges[e][0], face[i]) for i, e in enumerate(edge)]
    E = [(edges[e][1], face[D[i]]) for i, e in enumerate(edge)]
    endpoint_graph = []
    for i in range(n):
        assert E[R[i]][1] == face[P[i]]
        if i in closures:
            assert E[R[i]] == E[i]
            endpoint_graph.append((S[P[i]][0], E[i][0], E[i][1]))
        else:
            assert S[P[i]] == E[R[i]] and S[R[P[i]]] == E[i]
    assert components([(v, w) for v, w, f in endpoint_graph], vertices)[1] == 1
    labels, count = components(zip(S, E))
    if expected == 1:
        assert len(closed) == len(edges) - len(vertices) + 1
        assert count == 1
        # Pin a spanning tree and run exact free substitutions on the closed list.
        forest, remaining = [], {}
        for e, (s, t) in enumerate(edges):
            sets, _ = components(forest, vertices)
            if sets[s] == sets[t]:
                remaining[e] = 1 + len(remaining)
            else:
                forest.append((s, t))
        eliminate(
            [[remaining[e] for e in w if e in remaining] for w in closed],
            len(remaining),
        )
    powers = [len(w) // 2 for w in closed] + [rng.randrange(-2, 3) for w in opened]
    assert check_det(R, P, powers) == expected
    direct_walks(R, P, ["B" if len(c) % 2 == 0 else "A" for c in cycles])
    flags = [
        test_labels(
            edges, positive, R, P, edge, endpoint_graph, S, E, labels, len(closed), rng
        )
        for _ in range(8)
    ]
    return tuple(map(any, zip(*flags)))


def bouquet(lengths):
    edges, closed, opened, positive = [], [], [], {0}
    v = 1
    for n in lengths:
        sites = [0] + list(range(v, v + n - 1))
        v += n - 1
        positive.update(sites[::2])
        closed.append(list(range(len(edges), len(edges) + n)))
        edges.extend(zip(sites, sites[1:] + [0]))
    for j, cycle in enumerate(closed):
        for i in range(1, len(cycle)):
            word = cycle[i:]
            if i == 1 and j + 1 < len(closed):
                word += closed[j + 1]
            opened.append(word)
    return edges, closed, opened, positive


def main():
    rng = Random(81171)
    flags = []
    for n in (2, 4, 6):
        edges, closed, opened, positive = bouquet([n])
        flags.append(verify(edges, closed, opened, positive, 1, rng))
        opened = [[i] for i in range(n - 1)]
        # Doubling one walk leaves torsion. Duplicating the walk adds a kernel.
        flags.append(verify(edges, [closed[0] * 2], opened, positive, 4, rng))
        flags.append(verify(edges, closed * 2, opened, positive, 0, rng))
        long_walks = [w + closed[0] for w in bouquet([n])[2]]
        flags.append(verify(edges, closed, long_walks, positive, 1, rng))
    for lengths in ([2, 2], [4, 2, 4], [2, 2, 2, 2]):
        flags.append(verify(*bouquet(lengths), 1, rng))
    for n in (2, 4, 7):
        edges = [(0, 1), (1, 0)] * n
        closed = [[i, i + 1] for i in range(2 * n - 1)]
        flags.append(verify(edges, closed, [[0]], {0}, 1, rng))
    assert all(map(any, zip(*flags)))
    print("Open trees, closed products, component labels and determinants verified.")


if __name__ == "__main__":
    main()
