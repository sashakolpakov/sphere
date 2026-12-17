"""Compare native flag-return homology to full edge fans in original tetrahedra."""

from collections import defaultdict
from itertools import combinations, permutations, product
from random import Random


def cells(tetrahedra, size):
    incidence = defaultdict(set)
    for tetrahedron in tetrahedra:
        for face in combinations(tetrahedron, size):
            incidence[face].add(tetrahedron)
    return incidence


def binary_rank(rows):
    pivots = {}
    for value in rows:
        while value:
            lead = value.bit_length()
            if lead not in pivots:
                pivots[lead] = value
                break
            value ^= pivots[lead]
    return len(pivots)


def component_count(neighbours):
    unseen = set(range(len(neighbours)))
    count = 0
    while unseen:
        count += 1
        queue = [unseen.pop()]
        for vertex in queue:
            for target in neighbours[vertex]:
                if target in unseen:
                    unseen.remove(target)
                    queue.append(target)
    return count


def dual_homology(selected, triangles, old_edges):
    sites = {tetrahedron: i for i, tetrahedron in enumerate(selected)}
    neighbours = [[] for _ in sites]
    generators = {}
    for face, incident in triangles.items():
        if incident <= selected:
            left, right = (sites[t] for t in incident)
            neighbours[left].append(right)
            neighbours[right].append(left)
            generators[face] = 1 << len(generators)
    disks = []
    for edge, incident in old_edges.items():
        if incident <= selected:
            disks.append(sum(bit for face, bit in generators.items() if set(edge) <= set(face)))
    count = component_count(neighbours)
    return count, len(generators) - len(sites) + count - binary_rank(disks)


def flag_homology(selected, triangles):
    flags = [flag for tet in sorted(selected) for flag in permutations(tet)]
    names = {flag: i for i, flag in enumerate(flags)}
    mates = []
    for flag in flags:
        local = []
        for j in range(3):
            target = list(flag)
            target[j], target[j + 1] = target[j + 1], target[j]
            local.append(names[tuple(target)])
        face = tuple(sorted(flag[:3]))
        other, = triangles[face] - {tuple(sorted(flag))}
        apex, = set(other).difference(face)
        across = names[flag[:3] + (apex,)] if other in selected else local[0]
        mates.append([*local, across])
    indices = {}
    for i, adjacent in enumerate(mates):
        for colour, j in enumerate(adjacent):
            indices.setdefault((colour, min(i, j)), len(indices))
    disks = []
    for first, second in combinations(range(4), 2):
        unseen = set(range(len(flags)))
        while unseen:
            i = min(unseen)
            row = 0
            while i in unseen:
                for colour in (first, second):
                    unseen.remove(i)
                    j = mates[i][colour]
                    row ^= 1 << indices[colour, min(i, j)]
                    i = j
            disks.append(row)
    count = component_count(mates)
    return count, len(indices) - len(flags) + count - binary_rank(disks)


def main():
    simplex = list(combinations(range(5), 4))
    cross = list(product(*[(2*j, 2*j + 1) for j in range(4)]))
    rng = Random(6307)
    torus = {cross[i] for i in (0, 1, 3, 7, 6, 4)}
    examples = [(simplex, [set(sub) for k in range(1, 6) for sub in combinations(simplex, k)]),
                (cross, [torus, set(cross), *(set(rng.sample(cross, rng.randrange(1, 17)))
                                              for _ in range(160))])]
    number = 0
    for tetrahedra, subsets in examples:
        triangles = cells(tetrahedra, 3)
        old_edges = cells(tetrahedra, 2)
        for subset in subsets:
            expected = dual_homology(subset, triangles, old_edges)
            assert flag_homology(subset, triangles) == expected
            if subset == torus:
                assert expected == (1, 1)
            number += 1
    print(f"Native and dual component counts and binary first Betti numbers agree on {number} subsets.")


if __name__ == "__main__":
    main()
