"""Compare prime affine block lifts with the two-reflection construction."""

from collections import Counter
from itertools import permutations, product

from verify_cyclic_barbell_block_towers import checked_sphere
from verify_four_comparisons_for_paired_doublets import (
    compose, cycles, from_cycles, inverse, nc_partitions,
)
from verify_imprimitive_barbell_lifts import lifted_table


def quotient_rotations(values, b):
    n = len(values)
    return min(tuple((values[(i+s) % n]-s) % n for i in range(n)) for s in range(0, n, b))


def affine(arrow, p):
    slope = (arrow[1]-arrow[0]) % p
    return all((slope*i+arrow[0]) % p == v for i, v in enumerate(arrow))


def selected_pages(parent, p, test_native):
    b = len(parent)
    n = b*p
    x = [(i+1) % n for i in range(n)]
    keys = set()
    by_type = Counter()
    for partition in nc_partitions(n//2):
        even_row = inverse(from_cycles(n//2, partition))
        z = list(range(n))
        for i, j in enumerate(even_row):
            z[2*i] = 2*j
        if any(v % b != parent[i % b] for i, v in enumerate(z)):
            continue
        arrows = [[z[j+b*t]//b for t in range(p)] for j in range(b)]
        if not all(affine(arrow, p) for arrow in arrows):
            continue
        key = quotient_rotations(z, b)
        if key in keys:
            continue
        keys.add(key)
        relative_normal = all((arrow[1]-arrow[0]) % p == 1 for arrow in arrows)
        by_type['cyclic' if relative_normal else 'dihedral'] += 1
        checked_sphere(z, use_regina=test_native)
        assert len(cycles(z)) + len(cycles(compose(z, x))) == n+1
    t = b//2+1
    assert by_type == {'cyclic': t, 'dihedral': t*(t-1)//2}
    print(f"b={b}, p={p}, cyclic={by_type['cyclic']}, dihedral={by_type['dihedral']}")


def unrestricted_small_parent():
    # Above the identity in degree two try all S3 arrows of the mother generator y.
    from verify_native_auxiliary_fold_spheres import native
    b, p = 2, 3
    n = b*p
    x = [(i+1) % n for i in range(n)]
    fibres = {}
    for arrows in product(permutations(range(p)), repeat=b):
        y = [i % b + b*arrows[i % b][i//b] for i in range(n)]
        t = compose(inverse(x), y)
        z = compose(inverse(t), compose(y, t))
        if len(cycles(z)) + len(cycles(compose(z, x))) != n+1:
            continue
        if not native(*lifted_table(y)).isSphere():
            continue
        if tuple(z) in fibres:
            assert fibres[tuple(z)] == tuple(y)
        fibres[tuple(z)] = tuple(y)
    print(f"all successful named ternary lifts over degree two: {len(fibres)}")


if __name__ == '__main__':
    for parent, p in (([0, 1], 5), ([2, 1, 0, 3], 5), ([2, 1, 0, 3, 4, 5], 3)):
        selected_pages(parent, p, len(parent) == 2)
    unrestricted_small_parent()
