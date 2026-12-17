"""Verify the raw Klein-four switch count and the degree-twelve sphere/lens pair."""

import argparse
from math import factorial

from verify_four_comparisons_for_paired_doublets import (
    compose,
    cycles,
    from_cycles,
    inverse,
    matchings,
)
from verify_imprimitive_barbell_lifts import lifted_table

SWITCH = (2, 5, 0, 10, 9, 1, 8, 11, 6, 4, 3, 7)
FIRST = (0, 9, 6, 5, 4, 11, 2, 1, 8, 7, 3, 10)
SECOND = (8, 7, 2, 10, 11, 4, 6, 3, 0, 9, 1, 5)
RESTRICTED = (5, 1, 0, 3, 2, 4, 11, 7, 6, 10, 9, 8)


def raw_count(k):
    n = 4*k
    count = 0
    for pairs in matchings(tuple(range(n))):
        s = from_cycles(n, pairs)
        c = [s[(s[(j-1) % n]+1) % n] for j in range(n)]
        if all(c[i] != i and c[c[i]] == i for i in range(n)):
            count += 1
    return count


def fixture(use_regina):
    n = len(SWITCH)
    s = list(SWITCH)
    x = [(i+1) % n for i in range(n)]
    bx = compose(x, compose(s, inverse(x)))
    by = compose(FIRST, compose(s, inverse(FIRST)))
    assert compose(bx, by) == s and all(by[i] != i for i in range(n))
    assert tuple(compose(bx, FIRST)) == SECOND == tuple(compose(s, compose(FIRST, s)))
    for y, target in ((FIRST, 1), (SECOND, 3)):
        t = compose(inverse(x), y)
        z = compose(inverse(t), compose(y, t))
        assert tuple(z) == RESTRICTED
        assert len(cycles(z)) + len(cycles(compose(z, x))) == n+1
        if use_regina:
            from verify_native_auxiliary_fold_spheres import native

            tri = native(*lifted_table(y))
            assert tri.size() == 144 and tri.isValid() and tri.isClosed()
            assert tri.isSphere() == (target == 1)
            assert str(tri.group()) == ('< >' if target == 1 else '< a | a^3 >')
    print('degree 12, same numerical restriction, native groups 1 and C3')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-k', type=int, default=3)
    parser.add_argument('--regina', action='store_true')
    args = parser.parse_args()
    for k in range(1, args.max_k+1):
        count = raw_count(k)
        assert count == factorial(2*k)//factorial(k)
        print(f'degree {4*k}, {count} initial switches', flush=True)
    fixture(args.regina)
