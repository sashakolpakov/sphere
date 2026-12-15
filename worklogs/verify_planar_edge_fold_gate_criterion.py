"""Compare the two-slot word homology with the homology of the graph mapping cone."""

from itertools import permutations
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def classes(blocks, n):
    value = list(range(n))

    def root(k):
        while k != value[k]:
            value[k] = value[value[k]]
            k = value[k]
        return k

    for block in blocks:
        for i in block[1:]:
            a, b = root(block[0]), root(i)
            value[a] = b
    return tuple(root(i) for i in range(n))


def rank(rows):
    base = {}
    for x in rows:
        while x and x.bit_length() in base:
            x ^= base[x.bit_length()]
        if x:
            base[x.bit_length()] = x
    return len(base)


def stats(gate, rho, m):
    group = classes(list(cycles(gate))+list(cycles(rho)), 2*m)
    walks = cycles(compose(rho, gate))
    genus_twice = 2*len(set(group))-len(cycles(gate))+m-len(walks)
    assert genus_twice % 2 == 0
    rows = []
    for walk in walks:
        x = 0
        for dart in walk:
            x ^= 1 << min(dart, rho[dart])
        rows.append(x)
    return genus_twice//2, rows


def cone_homology(p, b, rho, m):
    n = 2*m
    pp, bb = classes(cycles(p), n), classes(cycles(b), n)
    endpoints = [(pp[i], n+bb[i]) for i in range(n)]
    vertices = set(v for edge in endpoints for v in edge)
    identified = classes([(pp[i], pp[rho[i]]) for i in range(n)]
                         + [(n+bb[i], n+bb[rho[i]]) for i in range(n)], 2*n)
    h_vertices = len({identified[v] for v in vertices})
    adjacency = {v: [] for v in vertices}
    for i, (x, y) in enumerate(endpoints):
        edge = 1 << min(i, rho[i])
        adjacency[x].append((y, edge))
        adjacency[y].append((x, edge))
    potentials = {}
    ncomponents = 0
    for start in vertices:
        if start in potentials:
            continue
        ncomponents += 1
        potentials[start] = 0
        stack = [start]
        while stack:
            x = stack.pop()
            for y, edge in adjacency[x]:
                if y not in potentials:
                    potentials[y] = potentials[x] ^ edge
                    stack.append(y)
    image_rows = [potentials[x] ^ (1 << min(i, rho[i])) ^ potentials[y]
                  for i, (x, y) in enumerate(endpoints)]
    return m-h_vertices+ncomponents-rank(image_rows)


if __name__ == "__main__":
    for m in (1, 2, 3):
        n = 2*m
        circle = tuple((i+1) % n for i in range(n))
        gates = [p for p in permutations(range(n)) if
                 len(cycles(p))+len(cycles(compose(inverse(circle), p))) == n+1]
        ntests = nplanar = 0
        for mates in permutations(range(m, n)):
            rho = mates+tuple(mates.index(i) for i in range(m, n))
            gate_data = [stats(p, rho, m) for p in gates]
            for i, p in enumerate(gates):
                gp, rows = gate_data[i]
                for j in range(i+1):
                    gb, other = gate_data[j]
                    b1 = m-rank(rows+other)
                    assert b1 >= gp+gb
                    ntests += 1
                    if gp == gb == 0:
                        assert cone_homology(p, gates[j], rho, m) == b1
                        nplanar += 1
        print(m, ntests, nplanar, flush=True)
