"""Compare old and doubled restricted pages and literal Schreier first homology."""
from itertools import permutations
from math import gcd
from random import Random

from verify_four_comparisons_for_paired_doublets import components, compose, cycles, inverse
from verify_involutive_barbell_component_bound import schreier_betti


def registered(x, y):
    t = compose(inverse(x), y)
    return compose(inverse(t), compose(y, t))


def check(x, y):
    d = len(x)
    if len(set(components(x, y))) != 1:
        return False
    a = inverse(x) + [d+j for j in inverse(y)]
    b = list(range(d, 2*d)) + list(range(d))
    z = registered(x, y)
    zp = registered(a, b)
    assert compose(zp, compose(a, zp))[:d] == inverse(z)
    assert compose(b, compose(a, b))[:d] == inverse(y)
    old = len(cycles(x)) + len(cycles(z)) + len(cycles(compose(x, z))) - d
    new = len(cycles(a)) + len(cycles(zp)) + len(cycles(compose(a, zp))) - 2*d
    assert new == old
    assert len(set(components(a, zp))) == len(set(components(x, z)))
    assert schreier_betti(x, y, z) == schreier_betti(a, b, zp)
    return True


def debt(d):
    x = list(range(1, d)) + [0] + list(range(d, 2*d))
    y = list(range(d, 2*d)) + list(range(d))
    z = registered(x, y)
    a, b = compose(y, z), compose(x, z)
    c = compose(z, compose(inverse(b), z))
    p = compose(a, compose(b, inverse(a)))
    cube = compose(p, c)
    g = (2*len(set(components(p, c))) + 2*d - len(cycles(p))
         - len(cycles(c)) - len(cycles(cube))) // 2
    j = (len(set(components(cube, y))) - len(set(components(a, y)))
         - len(set(components(c, y))) + 1)
    assert (g, j) == (d-gcd(3, d), gcd(3, d)-1)


if __name__ == '__main__':
    count = 0
    for n in range(1, 6):
        for x in permutations(range(n)):
            for y in permutations(range(n)):
                count += check(x, y)
    rng = Random(206)
    for _ in range(200):
        count += check(rng.sample(range(12), 12), rng.sample(range(12), 12))
    for n in range(1, 40):
        debt(n)
    print(f"Checked {count:,} transitive doubled actions and the unbounded-genus family.")
