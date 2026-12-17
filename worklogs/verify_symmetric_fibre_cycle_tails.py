"""Exhaust the fibres of small retained pairs and check the exact moment bound."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import factorial, prod


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return tuple(result)


def compose(p, q):
    return tuple(p[i] for i in q)


def cycles(p):
    seen = set()
    count = 0
    for i in range(len(p)):
        if i in seen:
            continue
        count += 1
        while i not in seen:
            seen.add(i)
            i = p[i]
    return count


def named_conjugate(x, pair):
    inv = inverse(x)
    return tuple(compose(inv, compose(p, x)) for p in pair)


def moment_bound(types, colours, z):
    return prod(1 + (z ** (colours * size) - 1) / k
                for size, count in types for k in range(1, count + 1))


def check_fibres(pair, types, expected_order):
    size = len(pair[0])
    identity = tuple(range(size))
    fibres = defaultdict(list)
    for x in permutations(identity):
        fibres[named_conjugate(x, pair)].append(x)
    assert len(fibres) * expected_order == factorial(size)
    for jlist in ((identity,), (identity, pair[1]), (identity, *pair)):
        inverses = [inverse(j) for j in jlist]
        z = Fraction(65, 64)
        limit = moment_bound(types, len(jlist), z)
        for fibre in fibres.values():
            assert len(fibre) == expected_order
            counts = Counter(sum(cycles(compose(j, x)) for j in inverses) for x in fibre)
            assert sum(z**c * f for c, f in counts.items()) <= len(fibre) * limit
    return len(fibres)


def check_sharp_example():
    # Each 3-site component carries generators of S_3, so only its identity
    # commutes with the retained pair. With x0=1, a block cycle gives 3 cycles.
    z = Fraction(3, 2)
    for m in range(1, 7):
        measured = sum(z ** (3 * cycles(p)) for p in permutations(range(m))) / factorial(m)
        assert measured == moment_bound([(3, m)], 1, z)


def check_cubic_moment(n):
    v = tuple(3 * (i // 3) + (i + 1) % 3 for i in range(3 * n))
    permutations_on_sites = list(permutations(range(3 * n)))
    centralizer = [p for p in permutations_on_sites if compose(v, p) == compose(p, v)]
    rotations = {named_conjugate(p, (v,))[0] for p in permutations_on_sites}
    squares = []
    for w in rotations:
        aut = sum(compose(w, p) == compose(p, w) for p in centralizer)
        squares.append(aut**2)
    assert sum(squares) <= len(squares) * 2 ** (6*n + n - 1)
    return Fraction(sum(squares), len(squares))


if __name__ == '__main__':
    u = (1, 0, 3, 2, 5, 4)
    v = (1, 2, 0, 4, 5, 3)
    identity = tuple(range(6))
    a = check_fibres((u, identity), [(2, 3)], 48)
    b = check_fibres((identity, v), [(3, 2)], 18)
    c = check_fibres(((1, 0, 2, 4, 3, 5), v), [(3, 2)], 2)
    t = (1, 0, 2, 3, 4, 5)
    d = check_fibres((t, identity), [(2, 1), (1, 4)], 48)
    check_sharp_example()
    print(f'{a+b+c+d} fibres, three choices of moving returns per fibre')
    print('exact cubic centralizer second moments at N=1,2:', *(check_cubic_moment(n) for n in (1, 2)))
