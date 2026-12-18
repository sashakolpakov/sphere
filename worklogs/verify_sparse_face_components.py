"""Check the active-site quotient for spheres with arbitrary anchor components."""

from itertools import combinations, permutations, product
from random import Random

from verify_complementary_positive_systems import positive_group
from verify_fixed_paired_prefix_transfer import native_positive
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import inverse


def restrict(row, keep):
    names = {x: i for i, x in enumerate(keep)}
    answer = []
    for x in keep:
        y = row[x]
        while y not in names:
            y = row[y]
        answer.append(names[y])
    return tuple(answer)


def subsets(n):
    for size in range(n + 1):
        yield from combinations(range(n), size)


def check_quotients(rows):
    u, v, w = rows
    n = len(u)
    native = native_positive(inverse(u), inverse(v), w)
    if not native.isSphere():
        return 0, 0, 0
    anchor = [(i, n + row[i]) for row in rows for i in range(n)]
    components = len(set(classes(anchor, 2*n)))
    masks = disconnected = 0
    for keep in subsets(n):
        partial = anchor + [(i, n + i) for i in range(n) if i not in keep]
        predicted = len(set(classes(partial, 2*n))) - 1
        short = tuple(restrict(row, keep) for row in rows)
        group = positive_group(short)
        assert group.countRelations() == 0 and group.countGenerators() == predicted
        masks += 1
        disconnected += predicted > 0
    return masks, components > 1, disconnected


def check_banks(n):
    partial = 0
    for arr in permutations(range(n)):
        # The three edge returns through the branch face all read this matching.
        matching = tuple(n+j for j in arr) + inverse(arr)
        for keep in subsets(2*n):
            reduced = restrict(matching, keep)
            pairs = sum(i in keep and n+arr[i] in keep for i in range(n))
            assert sum(i != j for i, j in enumerate(reduced)) == 2*pairs
            group = positive_group((reduced,) * 3)
            assert group.countRelations() == 0 and group.countGenerators() == pairs
            partial += 1
    return partial


def verify():
    rng = Random(9831)
    spheres = checks = anchors = positive_ranks = 0
    for n in range(1, 7):
        named = list(permutations(range(n)))
        if n <= 3:
            cases = product(named, repeat=3)
        else:
            cases = ((rng.choice(named), rng.choice(named), rng.choice(named))
                     for _ in range(180))
        for rows in cases:
            count, cut_anchor, ranks = check_quotients(rows)
            spheres += bool(count)
            checks += count
            anchors += cut_anchor
            positive_ranks += ranks
    assert anchors and positive_ranks
    banks = sum(check_banks(n) for n in range(1, 5))
    print(f"{spheres} native sphere tables, including {anchors} disconnected anchors; "
          f"{checks} support sets, {positive_ranks} with nonzero free rank. "
          f"Checked {banks} voltage-face subsets.")


if __name__ == "__main__":
    verify()
