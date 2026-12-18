"""Compare actual three-layer chords with the closed-rail word in p and q."""

from itertools import permutations
from math import gcd
from random import Random

from verify_two_rail_involution_path import after, cycles, inverse, product, reflection


def check(p, origin):
    n = len(p)
    t = tuple((i + 1) % n for i in range(n))
    d = inverse(t)[origin]
    q = product(t, p)
    s = reflection(tuple(range(n)))
    c = reflection(p)
    uncut = reflection(inverse(t))
    u = list(uncut)
    u[origin], u[n + d] = origin, n + d
    x0, x = (product(s, rotation) for rotation in (uncut, u))

    def comparison(clock):
        conjugator = product(c, clock)
        return after(conjugator, c, inverse(conjugator))

    old, new = (comparison(clock) for clock in (x0, x))
    gamma = after(inverse(p), inverse(q), inverse(q), p)
    assert old == reflection(gamma)
    comm = after(inverse(t), inverse(gamma), t, gamma)
    assert len(cycles(product(x0, old))) == len(cycles(comm))
    faces = len(cycles(product(x, new)))
    assert abs(faces - len(cycles(comm))) <= 3
    genus = (n + 1 - faces) // 2
    assert (genus == 0) == (q[origin] == origin and max(map(len, cycles(q))) <= 2)
    return genus


def triple(first, second):
    m = len(first)
    third = inverse(product(second, first))
    return tuple(3 * (first, third, second)[j][i] + (j - 1) % 3 for i in range(m) for j in range(3))


if __name__ == '__main__':
    samples = admitted = 0
    for m in range(1, 5):
        for first in permutations(range(m)):
            for second in permutations(range(m)):
                p = triple(first, second)
                for origin in range(3 * m):
                    admitted += check(p, origin) == 0
                    samples += 1
    rng = Random(32589)
    for m in range(1, 30):
        for _ in range(5):
            p = triple(rng.sample(range(m), m), rng.sample(range(m), m))
            check(p, rng.randrange(3 * m))
        p = triple(range(m), range(m))
        q = product(tuple((i + 1) % (3 * m) for i in range(3 * m)), p)
        omitted = inverse(p)[3 * m - 1]
        killed = {a for a in range(3 * m) if a != omitted and q[a] == a}
        # Native singleton q rows and one p-triple row per packet suffice.
        assert all(len(set(row).difference(killed)) <= 1 for row in cycles(p))
        assert check(p, 0) >= m - gcd(m, 2) - 1
    print(f'{samples} exhaustively checked origins, {admitted} planar comparisons; packet stock verified through 87 sheets per rail.')
