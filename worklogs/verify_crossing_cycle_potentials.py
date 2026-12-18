"""Check the split-cycle free quotient in the original three-word presentation."""

from itertools import permutations
from random import Random

from verify_complementary_positive_systems import below, positive_group
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import compose, cycles


def plane(row, q):
    size = len(row)
    components = classes(cycles(row) + cycles(q), size)
    return (len(cycles(row)) + len(cycles(q)) + len(cycles(compose(row, q)))
            == size + 2 * len(set(components)))


def split_rank(r, t, q):
    size = len(r)
    r_parts = cycles(r)
    r_id = classes(r_parts, size)
    crossing = []
    local = []
    for block in cycles(t):
        (crossing if len({r_id[i] for i in block}) > 1 else local).append(block)
    marked = {i for block in crossing for i in block}
    split_orbits = classes(local + cycles(q), size)
    contacts = [[i for i in marked if split_orbits[i] == orbit]
                for orbit in set(split_orbits)]
    incidence = classes(r_parts + [block for block in contacts if block], size)
    joint = classes(r_parts + cycles(q), size)
    return len(crossing), len(set(incidence)) - len(set(joint))


def verify():
    rng = Random(18928)
    checked = exact = positive_rank = 0
    for size in range(2, 8):
        rows = list(permutations(range(size)))
        clock = tuple((i + 1) % size for i in range(size))
        prefixes = [row for row in rows if below(clock, row)]
        if size <= 4:
            cases = ((r, t, q) for r in prefixes for t in prefixes for q in rows)
        else:
            cases = ((rng.choice(prefixes), rng.choice(prefixes), rng.choice(rows))
                     for _ in range(900))
        for r, t, q in cases:
            crossing_count, predicted = split_rank(r, t, q)
            group = positive_group((q, compose(r, q), compose(t, q)))
            assert group.abelianisation().rank() >= predicted
            checked += 1
            if crossing_count == 1 and plane(r, q) and plane(t, q):
                assert group.countRelations() == 0
                assert group.countGenerators() == predicted
                exact += 1
                positive_rank += predicted > 0
    assert positive_rank > 0
    print(f"{checked} free-rank bounds, {exact} one-hub equalities, "
          f"{positive_rank} with positive rank.")


if __name__ == "__main__":
    verify()
