"""Compare the positive word systems with the native imprimitive actions."""

from itertools import permutations
from random import Random

from regina import engine as regina

from verify_complementary_packet_returns import component_count, exchange
from verify_permutation_cycle_splits import native_table
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def below(full, row):
    return len(cycles(row)) + len(cycles(compose(inverse(row), full))) == len(full) + 1


def positive_group(rows):
    group = regina.GroupPresentation(len(rows[0]))
    for row in rows:
        for block in cycles(row):
            relation = regina.GroupExpression()
            for site in block:
                relation.addTermLast(site, 1)
            group.addRelation(relation)
    group.simplify()
    return group


def check(clock, r, t, q):
    n = len(q)
    names = tuple(range(n))
    alpha = compose(r, inverse(clock))
    tau = compose(t, inverse(clock))
    a = exchange(names, alpha)
    b = exchange(clock, inverse(clock))
    w = exchange(compose(clock, q), tau)
    table = native_table(a, b, w)
    group = positive_group((q, compose(r, q), compose(t, q)))
    homology = group.abelianisation()
    assert table.size() == 4 * n
    assert homology == table.homology()
    native_group = table.group()
    if group.countRelations() == 0 and native_group.countRelations() == 0:
        assert native_group.countGenerators() == group.countGenerators()
    if group.countGenerators() == 0 or not homology.isTrivial():
        assert table.isSphere() == (group.countGenerators() == 0)
    old_blocks = cycles(r) + cycles(t)
    old_count = component_count(old_blocks, n)
    new_count = component_count(old_blocks + cycles(q), n)
    assert homology.rank() >= old_count - new_count
    if old_count == 1:
        # The smaller native table has matchings 1, r^-1, t^-1, q.
        x = inverse(t)
        small = native_table(x, compose(r, x), compose(t, q))
        assert small.homology() == homology and small.isSphere() == table.isSphere()
    return old_count > new_count


def check_transport_sum(r):
    """Compare both sides on a fixed anchor, including reverse rows outside the clock."""
    from math import prod
    from verify_planar_edge_fold_gate_criterion import classes

    n = len(r)
    clock = tuple((i + 1) % n for i in range(n))
    names = tuple(range(n))
    named = list(permutations(names))
    a = exchange(names, compose(r, inverse(clock)))
    b = exchange(clock, inverse(clock))
    direct = sum(native_table(a, b, exchange(p, tau)).isSphere()
                 for p in named for tau in named)
    total = 0
    for t in named:
        if not below(clock, t):
            continue
        components = classes(cycles(r) + cycles(t), n)
        counts = []
        for component in set(components):
            sites = [i for i, block in enumerate(components) if block == component]
            left = tuple(sites.index(r[i]) for i in sites)
            right = tuple(sites.index(t[i]) for i in sites)
            x = inverse(right)
            counts.append(sum(native_table(x, compose(left, x), compose(right, q)).isSphere()
                              for q in permutations(range(len(sites)))))
        total += prod(counts)
    assert total == direct
    print(f"Fixed four-site rotation {r}: {total} passing pairs in the exact sum.")


def verify():
    rng = Random(4561)
    for r in ((0, 1, 2, 3), (1, 0, 3, 2), (1, 2, 3, 0)):
        check_transport_sum(r)
    cases = crossed = 0
    for n in range(1, 8):
        clock = tuple((i + 1) % n for i in range(n))
        named = list(permutations(range(n)))
        prefixes = [row for row in named if below(clock, row)]
        if n <= 3:
            trials = ((r, t, q) for r in prefixes for t in prefixes for q in named)
        else:
            trials = ((rng.choice(prefixes), rng.choice(prefixes), rng.choice(named))
                      for _ in range(120))
        for r, t, q in trials:
            crossed += check(clock, r, t, q)
            cases += 1
    print(f"Verified {cases} three-row instances, including {crossed} crossing old orbits.")


if __name__ == "__main__":
    verify()
