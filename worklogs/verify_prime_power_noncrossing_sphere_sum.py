"""Count primitive noncrossing pages on prime powers by their cycle counts."""

from collections import Counter
from functools import cache
from math import comb

from verify_hamilton_pair_sphere_atoms import cycle_count, noncrossing_permutations


def narayana(n):
    return Counter({u: comb(n,u)*comb(n,u-1)//n for u in range(1, n+1)})


def refinements(d, b, parents):
    result = Counter()
    for u, count in parents.items():
        for k in range(b):
            numerator = comb(b*u, k)*comb(b*(d+1-u), b-1-k)
            assert numerator % b == 0
            result[b*u-k] += count*(numerator//b)
    return result


@cache
def primitive(p, exponent):
    n = p**exponent
    result = narayana(n)
    for i in range(1, exponent):
        d = p**i
        result.subtract(refinements(d, n//d, primitive(p, i)))
    assert min(result.values()) >= 0
    return +result


def preserves(y, d):
    return all(y[i] % d == y[(i+d) % len(y)] % d for i in range(len(y)))


def verify(n):
    rows = noncrossing_permutations(n)
    divs = [d for d in range(2,n) if n % d == 0]
    for d in divs:
        counts = Counter(cycle_count(y) for y in rows if preserves(y, d))
        assert counts == refinements(d, n//d, narayana(d))
    for p in (2, 3, 5, 7):
        j = 1
        while p**j < n:
            j += 1
        if p**j == n:
            actual = Counter(cycle_count(y) for y in rows if all(not preserves(y, d) for d in divs))
            assert actual == primitive(p,j)


def full_symmetric(p, exponent):
    n = p**exponent
    assert exponent >= 2 and n % 2 and n > 9
    return sum(count for u, count in primitive(p, exponent).items()
               if (n//2) % 2 or (n-u) % 2)


if __name__ == "__main__":
    for size in (4, 6, 8, 9, 10, 12):
        verify(size)
    for p, exponent in ((5,2), (3,3), (7,2), (3,4)):
        print(p**exponent, full_symmetric(p,exponent))
