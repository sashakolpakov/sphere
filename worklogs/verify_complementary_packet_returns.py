"""Verify the free-rank formula and the explicit reverse transports in native tables."""

from itertools import permutations, product

from verify_permutation_cycle_splits import native_table, planar
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def exchange(forward, backward):
    return tuple(len(forward) + j for j in forward) + tuple(backward)


def triplets(r):
    size = 3 * r
    names = tuple(range(size))
    cycle = tuple(3 * (i // 3) + (i + 1) % 3 for i in names)
    seam = tuple((i + 3) % size if i % 3 == 0 else i for i in names)
    alpha = tuple(3 * (i // 3) + (1, 0, 2)[i % 3] for i in names)
    zeta = compose(seam, cycle)
    forward = compose(seam, inverse(cycle))
    a = exchange(names, alpha)
    b = exchange(zeta, inverse(zeta))
    assert planar(a, inverse(b))
    return a, b, cycle, forward


def component_count(parts, n):
    return len(set(classes(parts, n)))


def check(r, reverse, *, expected_rank=None):
    a, b, q, forward = triplets(r)
    w = exchange(forward, reverse)
    if not (planar(a, w) and planar(b, w)):
        assert expected_rank is None
        return False
    u_blocks = cycles(compose(reverse, forward))
    identified = [(i, i + 2) for i in range(0, 3 * r, 3)]
    rank = component_count(u_blocks + identified, 3 * r) - component_count(
        u_blocks + cycles(q), 3 * r
    )
    if expected_rank is not None:
        assert rank == expected_rank
    table = native_table(a, b, w)
    group = table.group()
    assert group.countRelations() == 0 and group.countGenerators() == rank
    assert table.isSphere() == (rank == 0)
    assert table.size() == 12 * r
    return True


def verify():
    checked = 0
    for r in (1, 2):
        checked += sum(check(r, reverse) for reverse in permutations(range(3 * r)))
    selected = 0
    for r in (1, 2, 3, 4, 6):
        forward = triplets(r)[-1]
        check(r, inverse(forward), expected_rank=r)
        for mask in product((0, 1), repeat=r):
            reverse = tuple(
                3 * i + j for i, bit in enumerate(mask)
                for j in ((0, 2, 1) if bit == 0 else (2, 1, 0))
            )
            check(r, reverse, expected_rank=0)
            selected += 1
    print(f"Free quotient checked on {checked} admissible small reverse permutations.")
    print(f"Verified {selected} specified sphere rows and five free reference quotients.")


if __name__ == "__main__":
    verify()
