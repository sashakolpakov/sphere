"""Check the literal potential graph quotient and the two full-contour counts."""
from fractions import Fraction
from itertools import permutations
from math import comb, factorial
from random import Random

from verify_reversing_cycle_registrations import compose, cycles, group_from_words
from verify_two_rim_triangle_returns import rim_chart


def probability(d, h):
    k = d*h
    return sum(Fraction((-1)**r * comb(h-1, r//d)**2, k*comb(k-1, r))
               for r in range(k))


def check_count(d, h):
    k = d*h
    c = tuple(d*(i//d)+(i+1)%d for i in range(k))
    good = 0
    inverse = [0]*k
    for pi in permutations(range(k)):
        for i, value in enumerate(pi):
            inverse[value] = i
        far = [c[inverse[c[v]]] for v in pi]
        x = far[0]
        length = 1
        while x:
            x = far[x]
            length += 1
        good += length == k
    assert Fraction(good, factorial(k)) == probability(d, h)


def check_group(d, h, rng):
    k = d*h
    m = 3*k
    rho = [d*(i//d)+(i+1)%d for i in range(2*k)] + list(range(2*k,m))
    perm = list(range(k))
    while True:
        rng.shuffle(perm)
        tau = list(range(m))
        for i, v in enumerate(perm):
            j, dummy = k+v, 2*k+i
            tau[i], tau[j], tau[dummy] = j, dummy, i
        if len(list(cycles(compose(rho, tau)))) == 1:
            break
    perimeter, physical, _, _, labels = rim_chart(tau, rho)
    n = len(perimeter)
    rotation = tuple(3*(i//3)+(i+1)%3 for i in range(6*n))
    sigma = (*range(2*m,3*m), *range(m), *range(m,2*m), *(3*m+t for t in tau))
    q = [-1]*(6*n)
    for s, j in enumerate(sigma):
        for t in range(3):
            x = 3*s+t
            y = 3*(n+j)+(int(s<k)-t-1)%3
            q[x], q[y] = y, x
    disks = list(cycles(compose(physical,rotation)))
    owner = {i:j for j, disk in enumerate(disks) for i in disk}
    parents = list(range(len(disks)))

    def root(i):
        while parents[i] != i:
            i = parents[i]
        return i

    # One B-letter per secondary component is the old component tree.
    rows = [(m+1+c[0],) for c in cycles(rho)]
    for x, y in enumerate(q):
        if x < y:
            u, v = owner[x], owner[y]
            parents[root(u)] = root(v)
            rows.append((n+1+u, labels[x], -(n+1+v)))
    rows.extend((n+1+i,) for i in range(len(disks)) if root(i) == i)
    group = group_from_words(n+len(disks), rows)
    if d%3:
        assert group.countGenerators() == 0
    else:
        assert group.identifyAbelian() and group.abelianisation().rank() == 0
        assert group.abelianisation().countInvariantFactors() <= 1
        if group.abelianisation().countInvariantFactors():
            assert group.abelianisation().invariantFactor(0) == 3


if __name__ == '__main__':
    for row in ((3,1), (5,1), (7,1), (3,3)):
        check_count(*row)
    for d in range(3,32,2):
        assert probability(d, 1) == Fraction(2, d+1)
    random = Random(65417)
    for row in ((3,1), (3,3), (5,1), (5,3), (5,5), (7,1), (7,3)):
        check_group(*row, random)
    print('Checked seven literal facial groups, four enumerations and fifteen one-bank sizes.')
