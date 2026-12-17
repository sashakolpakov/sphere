"""Compare the edge-type inventory with direct enumeration for fixed maps."""
from collections import Counter
from itertools import permutations, product
from math import factorial

from verify_growing_common_power_roots import compose, cycles, inverse
from verify_plane_edge_pairing_commutator_transfer import edge_pairings, small_plane_maps


def reversed_type(t):
    a, b, c, d = t
    return b, a, d, c


def inventory(edges, types):
    counts = Counter(tuple(sorted((types[i], types[j]))) for i, j in edges)
    result = 1
    for edge_type, count in counts.items():
        mate = tuple(sorted(reversed_type(t) for t in edge_type))
        phases = 1 + (edge_type[0] == edge_type[1])
        if counts[mate] != count:
            return 0
        if mate == edge_type:
            if count % 2:
                return 0
            pairs = count // 2
            result *= factorial(count) // (2**pairs * factorial(pairs)) * phases**pairs
        elif edge_type < mate:
            result *= factorial(count) * phases**count
    return result


def labels_and_turns(a, group):
    ai = inverse(a)
    for rest in product(range(len(group)), repeat=len(a)//2 - 1):
        z = (0,) + rest
        inv = [row.index(0) for row in group]
        yield tuple(group[inv[z[i//2]]][z[ai[i]//2]] for i in range(len(a)))


def inventory_moment(a, group, s):
    edges = [(i, i+1) for i in range(0, len(a), 2)]
    palette = range(len(group) * s)
    total = 0
    for d in labels_and_turns(a, group):
        for t in product(palette, repeat=len(a)):
            second = [group[t[i]//s][d[i]] * s + t[i]%s for i in a]
            for v in product(palette, repeat=len(a)):
                types = [(t[i], v[i], second[i], v[j]) for i, j in enumerate(a)]
                total += inventory(edges, types)
    return total


def direct_moment(a, group, s):
    ai = inverse(a)
    c = tuple(i ^ 1 for i in range(len(a)))
    total = 0
    for h in edge_pairings(c):
        circuits = cycles(compose(h, compose(a, compose(h, ai))))
        for d in labels_and_turns(a, group):
            for orbit in circuits:
                value = 0
                for i in orbit:
                    value = group[value][d[i]]
                if value:
                    break
            else:
                total += (s * len(group)) ** len(circuits)
    return total


def check_nonabelian():
    import random

    rng = random.Random(31)
    perms = list(permutations(range(3)))
    group = [[perms.index(compose(p, q)) for q in perms] for p in perms]
    good = 0
    for n, shapes in small_plane_maps(4):
        c = tuple(i ^ 1 for i in range(n))
        pairings = tuple(edge_pairings(c))
        edges = list(zip(range(0, n, 2), range(1, n, 2)))
        for a in sorted(shapes):
            ai = inverse(a)
            for h in pairings:
                orbits = cycles(compose(h, compose(a, compose(h, ai))))
                z = [rng.randrange(6) for _ in edges]
                d = [group[group[z[i//2]].index(0)][z[ai[i]//2]] for i in range(n)]
                t = [0] * n
                for orbit in orbits:
                    v = start = rng.randrange(6)
                    for i in orbit:
                        t[i] = v
                        v = group[v][d[i]]
                    if v != start:
                        break
                else:
                    v = [t[j] for j in h]
                    types = [(t[i], v[i], group[t[j]][d[j]], v[j]) for i, j in enumerate(a)]
                    exact = sum(all(types[other[i]] == reversed_type(types[i]) for i in range(n))
                                for other in pairings)
                    assert exact == inventory(edges, types) and exact >= 1
                    good += 1
    assert good > 0
    print("Nonabelian compatible label records checked", good)


if __name__ == "__main__":
    for n, shapes in small_plane_maps(4):
        for a in sorted(shapes) if n == 4 else [min(shapes)]:
            for q, s in ([(1, 2), (2, 1), (3, 1)] if n == 4 else [(2, 1)]):
                group = [[(i+j) % q for j in range(q)] for i in range(q)]
                first = direct_moment(a, group, s)
                assert inventory_moment(a, group, s) == first
                print("map, q, s, moment", a, q, s, first, flush=True)
    check_nonabelian()
