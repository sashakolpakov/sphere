"""Check named Euler inventories for all small involution types, and joint transitivity."""

from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial

from verify_two_return_port_order_mass import cycles


def components(*rows):
    q = len(rows[0])
    roots = list(range(q))
    for row in rows:
        for i, j in enumerate(row):
            a, b = roots[i], roots[j]
            if a != b:
                roots = [a if v == b else v for v in roots]
    return len(set(roots))


def maps(m):
    return 2 * 3**m * factorial(2 * m) // (factorial(m) * factorial(m + 2))


def check(q, m, unrooted):
    f = q - 2 * m
    x = tuple(i ^ 1 if i < 2 * m else i for i in range(q))
    z = 2**m * factorial(m) * factorial(f)
    passing = []
    connected = 0
    for a in permutations(range(q)):
        parts = components(a, x)
        face = tuple(x[i] for i in a)
        if len(cycles(a)) + len(cycles(x)) + len(cycles(face)) != q + 2 * parts:
            continue
        passing.append(a)
        connected += parts == 1
    assert len(passing) == z * comb(q, f) * unrooted[m]
    if m:
        assert 2 * m * connected == z * comb(q - 1, f) * maps(m)
    else:
        assert connected == factorial(f - 1)
    joint = None
    if q <= 4:
        joint = Fraction(sum(components(x, a, b) == 1 for a, b in product(passing, repeat=2)), z)
    return Fraction(len(passing)**2, z), joint


if __name__ == '__main__':
    w = [Fraction(1)]
    for m in range(1, 5):
        w.append(sum(Fraction(maps(r), 2) * w[m-r] for r in range(1, m+1)) / m)
    mass = {(0, 0): Fraction(1)}
    joint = {}
    for q in range(1, 9):
        for m in range(q // 2 + 1):
            f = q - 2 * m
            mass[m, f], actual_joint = check(q, m, w)
            if actual_joint is not None:
                joint[m, f] = actual_joint
                # For total weight q=2m+f, D Mass = Mass * D log(Mass).
                recovered = sum((2*i+j) * val * mass[m-i, f-j]
                                for (i, j), val in joint.items() if i <= m and j <= f)
                assert recovered == q * mass[m, f]
        print(f'All involution types verified at degree {q}.')
