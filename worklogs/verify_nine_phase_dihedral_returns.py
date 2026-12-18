"""Check the dihedral formula against the nine-phase lifted words."""

from math import gcd

from verify_interval_exchange_marked_orbits import presentation
from verify_periodic_two_word_exchange import registers, verify_one
from verify_wheel_registration_counts import compose, inverse


def involutions(sites, pairs):
    if not sites:
        yield {}
        return
    i, *rest = sites
    if len(rest) >= 2*pairs:
        for row in involutions(rest, pairs):
            yield {i: i, **row}
    if pairs:
        for offset, j in enumerate(rest):
            for row in involutions(rest[:offset] + rest[offset+1:], pairs-1):
                yield {i: j, j: i, **row}


def check(n, axis):
    e = tuple((i+1) % n for i in range(n))
    p = tuple((axis-i) % n for i in range(n))
    q = compose(p, e)
    expected = gcd(n, 15) == 1 and any(i == j for i, j in enumerate(p))
    root = tuple((i+pow(5, -1, n)) % n for i in range(n)) if gcd(n, 5) == 1 else None
    candidates = set()
    if n <= 9:
        pairs = sum(j != i for i, j in enumerate(p)) // 2
        for mapping in involutions(list(range(n)), pairs):
            x = tuple(mapping[i] for i in range(n))
            sigma = compose(compose(x, compose(p, x)), q)
            if compose(inverse(sigma), compose(p, sigma)) == x:
                candidates.add(sigma)
    elif root is not None:
        candidates.add(root)
    for sigma in candidates:
        lam = compose(inverse(sigma), p)
        (actual_p, actual_q), words = registers(9, 4, 2, lam, sigma)
        assert (actual_p, actual_q) == (p, q)
        group = presentation(2*n, words)
        if expected and sigma == root:
            assert group.countGenerators() == 0
            if n in (2, 7):
                assert verify_one(9, 4, 2, lam, sigma)
        else:
            assert not group.abelianisation().isTrivial()
    if expected:
        assert root in candidates


if __name__ == '__main__':
    for n in range(1, 22):
        for axis in ((0, 1) if n % 2 == 0 else (0,)):
            check(n, axis)
    print('Dihedral checks passed, including native tables at degrees 2 and 7.')
