"""Check the two prime-block examples on their native flags and tetrahedra."""

from itertools import combinations
from math import lcm
from random import Random

from verify_prime_flag_image_census import deck_stabilizer, flag_generators, odd
from verify_tree_shore_positive_cycles import compose, cycles, inverse, regina


def permutation(n, *orbits):
    result = list(range(n))
    for orbit in orbits:
        for source, target in zip(orbit, orbit[1:] + orbit[:1]):
            result[source] = target
    return tuple(result)


def block_kernel_generators(flag_perms, p):
    """Schreier generators for the stabilizer of block 0 in the regular quotient."""
    identity = tuple(range(24 * p))
    transversal = {0: identity}
    queue = [0]
    for block in queue:
        for g in flag_perms:
            target = g[p * block] // p
            if target not in transversal:
                transversal[target] = compose(g, transversal[block])
                queue.append(target)
    assert len(transversal) == 24
    back = {key: inverse(word) for key, word in transversal.items()}
    generators = set()
    for block, word in transversal.items():
        for g in flag_perms:
            target = g[p * block] // p
            generators.add(compose(back[target], compose(g, word)))
    generators.discard(identity)
    return sorted(generators)


def blocks(word, p):
    for start in range(0, 24 * p, p):
        local = tuple(target - start for target in word[start : start + p])
        assert sorted(local) == list(range(p))
        yield local


def separate_kernels(rows):
    p = len(rows[0])
    flags = [tuple(x - 1 for x in g) for g in flag_generators(rows)]
    kernel = block_kernel_generators(flags, p)
    signs = {0}
    for g in kernel:
        vector = sum(odd(local) << i for i, local in enumerate(blocks(g, p)))
        signs |= {x ^ vector for x in signs}
    assert len(signs) == 8

    # Each witness is literally in the commutator subgroup. Distinct orders
    # in two coordinates force distinct kernels, with no probabilistic inference.
    rng = Random(139)
    first = second = product = tuple(range(24 * p))
    signatures = [[] for _ in range(24)]
    for count in range(1, 200):
        for _ in range(4):
            first = compose(rng.choice(kernel), first)
            second = compose(rng.choice(kernel), second)
        commutator = compose(first, compose(second, compose(inverse(first), inverse(second))))
        product = compose(commutator, product)
        for signature, local in zip(signatures, blocks(product, p)):
            signature.append(lcm(*(len(cycle) for cycle in cycles(local))))
        if len({tuple(signature) for signature in signatures}) == 24:
            return count
    raise AssertionError("the witnesses did not separate all coordinate kernels")


def check_colour_trees(rows, betti):
    """Read each complementary cycle in every three-edge incidence graph."""
    p = len(rows[0])
    pairs = tuple(combinations(range(4), 2))
    returns = {(i, j): compose(inverse(rows[j]), rows[i]) for i in range(4) for j in range(4)}
    trees = 0
    for tree in combinations(pairs, 3):
        paths = {}
        for start in range(4):
            paths[start, start] = ()
            queue = [start]
            for i in queue:
                for edge_id, edge in enumerate(tree):
                    if i not in edge:
                        continue
                    j = edge[1] if edge[0] == i else edge[0]
                    if (start, j) not in paths:
                        paths[start, j] = paths[start, i] + ((edge_id, i, j),)
                        queue.append(j)
        if len(paths) != 16:
            continue
        trees += 1
        free_rank = 2 * p + 1 - sum(len(cycles(returns[edge])) for edge in tree)
        relation_rows = []
        written_length = 0
        for edge in pairs:
            if edge in tree:
                continue
            for orbit in cycles(returns[edge]):
                chain = [0] * (3 * p)
                for site in orbit:
                    at = site
                    for edge_id, i, j in paths[edge]:
                        target = returns[i, j][at]
                        chain[p * edge_id + at] += 1
                        chain[p * edge_id + target] -= 1
                        written_length += 2
                        at = target
                    assert at == returns[edge][site]
                relation_rows.append(chain)
        matrix = regina.MatrixInt(relation_rows)
        assert free_rank - matrix.rank() == betti
        is_star = any(all(i in edge for edge in tree) for i in range(4))
        assert written_length == (12 if is_star else 14) * p
    assert trees == 16


def check(rows, sphere, betti, expected_counts):
    p = len(rows[0])
    counts = [len(cycles(compose(inverse(y), x))) for x, y in combinations(rows, 2)]
    assert counts == expected_counts
    assert len(deck_stabilizer(rows)) == 1
    table = regina.Triangulation3()
    cells = table.newTetrahedra(2 * p)
    for colour, row in enumerate(rows):
        for black, white in enumerate(row):
            cells[black].join(colour, cells[p + white], regina.Perm4())
    assert table.isSphere() == sphere and table.homology().rank() == betti
    check_colour_trees(rows, betti)
    witnesses = separate_kernels(rows)
    print(f"sphere={sphere} b1={betti} cycles={counts} commutator witnesses={witnesses}")


if __name__ == "__main__":
    p = 11
    identity = permutation(p)
    clock = permutation(p, tuple(range(p)))
    u = permutation(p, (0, 1, 2, 3, 4), (5, 6), (7, 8, 9))
    v = permutation(p, tuple(range(7)))
    z = (0, 7, 4, 9, 5, 10, 1, 2, 8, 6, 3)
    check((u, clock, v, identity), True, 0, [8, 8, 4, 7, 1, 5])
    check((permutation(p, (0, 1)), clock, z, identity), False, 6, [2, 2, 10, 3, 1, 3])
