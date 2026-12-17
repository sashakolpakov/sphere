"""Read a K_p,q subdivision directly in the two quotient orbit partitions."""
from itertools import permutations

from verify_four_comparisons_for_paired_doublets import components
from verify_universal_cross_separator import paired_chart


def polygon_flags(p, q):
    cells = [(i, (i+1) % p, p+j, p+(j+1) % q) for i in range(p) for j in range(q)]
    by_face = {}
    for t, cell in enumerate(cells):
        for v in cell:
            f = frozenset(cell) - {v}
            by_face.setdefault(f, []).append((t, v))
    def sign(order):
        return sum(order[i] > order[j] for i in range(4) for j in range(i+1, 4)) % 2
    flags = [(t, tuple(cell[s] for s in order))
             for shore in (0, 1) for t, cell in enumerate(cells)
             for order in permutations(range(4)) if sign(order) == shore]
    number = {flag: i for i, flag in enumerate(flags)}
    steps = [[] for _ in range(4)]
    for t, flag in flags:
        for r in range(3):
            adj = list(flag)
            adj[r], adj[r+1] = adj[r+1], adj[r]
            steps[r].append(number[t, tuple(adj)])
        (nt, end), = [entry for entry in by_face[frozenset(flag[:3])] if entry[0] != t]
        steps[3].append(number[nt, flag[:3] + (end,)])
    return flags, steps


def check(p, q):
    flags, steps = polygon_flags(p, q)
    rot1, rot2, rho, bridges = paired_chart(steps)
    roots = [components(rot, rho) for rot in (rot1, rot2)]
    expected_edges = 50*p*q + 2*(p+q-1)
    assert len(rho) == expected_edges
    vertices = {}
    adjacency = set()
    for d, (_, order) in enumerate(flags):
        endpoints = []
        for rank, owner in enumerate(roots, 1):
            old_face = frozenset(order[:rank+1])
            label = rank, owner[d]
            assert vertices.setdefault(old_face, label) == label
            endpoints.append(label)
        adjacency.add(frozenset(endpoints))
    assert len(set(vertices.values())) == len(vertices)

    internals = set()
    for i in range(p):
        for j in range(q):
            ii, jj = (i+1) % p, p+(j+1) % q
            b = p+j
            path = [vertices[frozenset(s)] for s in
                    [(i, ii), (i, ii, b), (i, b), (i, b, jj), (b, jj)]]
            inside = set(path[1:-1])
            assert len(inside) == 3 and inside.isdisjoint(internals)
            internals |= inside
            assert all(frozenset(edge) in adjacency for edge in zip(path, path[1:]))
    print(f'{p} by {q}: {len(rho)} paired-map edges, {p*q} internally disjoint paths')


if __name__ == '__main__':
    for p, q in [(4, 4), (4, 7), (12, 15)]:
        check(p, q)
