"""Verify two-corner affine actions in the original cubic Schreier returns."""

from verify_cubic_rectangle_subgroups import native
from verify_origami_johansson_lifts import quotient_group
from verify_wheel_registration_counts import compose, cycles, inverse


def check(a, d):
    identity = list(range(len(a)))
    p, q = native([[identity, identity, identity],
                   [identity, a, identity], [identity, identity, d]])
    commutator = compose(p, compose(q, compose(inverse(p), inverse(q))))
    assert all(len(cycle) == 3 for row in (p, q) for cycle in cycles(row))
    assert all(len(cycle) in (1, 3) for cycle in cycles(commutator))
    group = quotient_group(p, q)
    group.simplify()
    assert group.countGenerators() == 0


if __name__ == '__main__':
    for shift in range(3):
        check([(i-shift) % 3 for i in range(3)],
              [(i+1-shift) % 3 for i in range(3)])
    for prime, slopes in [(7, (2, 4)), (13, (3, 9))]:
        for slope in slopes:
            check([slope*i % prime for i in range(prime)],
                  [(slope*i+1) % prime for i in range(prime)])
    print('Seven ternary two-corner actions pass their original Schreier presentations.')
