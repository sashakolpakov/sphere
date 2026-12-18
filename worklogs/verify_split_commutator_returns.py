"""Check the native split commutator against direct first-return matrices."""

from itertools import permutations
from math import comb

from verify_two_stem_rotation_transfers import (
    circuits,
    compose,
    first_returns,
    inverse,
    native_dimension,
    rank,
)


def alternating_path(m):
    x = tuple(i ^ 1 for i in range(2 * m))
    y = list(range(2 * m))
    for i in range(1, 2 * m - 1, 2):
        y[i], y[i + 1] = y[i + 1], y[i]
    return x, tuple(y)


def check_fixed_rank(m):
    x, y = alternating_path(m)
    d = len(x)
    g1 = inverse(y)
    g2 = compose(compose(g1, g1), inverse(x))
    c = compose(compose(x, y), compose(inverse(x), inverse(y)))
    accepted = 0
    for v in permutations(range(d)):
        g3 = compose(g2, compose(g1, v))
        dimension = native_dimension(y, y, g1, g2, g3)
        expected = True
        for orbit in circuits(c):
            sites = set(orbit)
            if any(v[i] not in sites for i in orbit):
                expected = False
                break
            right = compose(c, v)
            cycles = sum(
                curve[0] in sites for p in (v, right) for curve in circuits(p)
            )
            if cycles != len(sites) + 1:
                expected = False
                break
        assert (dimension == 0) == expected, (x, y, v, dimension)
        accepted += expected
    assert accepted == (comb(2 * m, m) // (m + 1)) ** 2
    return accepted


def minimal_factorizations(target):
    """Peel a transposition only if it splits a remaining cycle."""
    if all(i == j for i, j in enumerate(target)):
        yield ()
        return
    for cycle in circuits(target):
        for j, b in enumerate(cycle):
            for a in cycle[:j]:
                swap = list(range(len(target)))
                swap[a], swap[b] = b, a
                for tail in minimal_factorizations(compose(swap, target)):
                    yield ((a, b), *tail)


def check_growing_rank(m):
    x, y = alternating_path(m)
    d = len(x)
    # Here [x,y] = (xy)^2. A cycle of its inverse supplies each target.
    xy = compose(x, y)
    first, second = circuits(inverse(compose(xy, xy)))
    target = tuple((i + 1) % m for i in range(m))
    tested = 0
    for edges in minimal_factorizations(target):
        factors = []
        for pos, (a, b) in enumerate(edges):
            # Rightmost-first star product follows the leaves in reverse order.
            leaf = second[m - 1 - pos]
            v = list(range(d))
            i, j = first[a], first[b]
            v[i], v[j] = j, i
            v[second[0]], v[leaf] = leaf, second[0]
            factors.append(v)
        product = compose(xy, xy)
        for v in factors:
            product = compose(product, v)
        assert product == tuple(range(d))
        actions = [x, y, *factors]
        last_word = (*range(len(actions), 2, -1), -2, -1, 2, 1)
        words = [(i + 1,) for i in range(len(actions))] + [last_word]
        relation_rank = rank(
            row for word in words for row in first_returns(actions, word)
        )
        assert relation_rank == (len(actions) - 1) * d + 1
        tested += 1
    assert tested == m ** (m - 2)
    return tested


if __name__ == "__main__":
    print("Passing native path lifts:", [check_fixed_rank(m) for m in (1, 2, 3)])
    print("Paired factorizations:", [check_growing_rank(m) for m in (2, 3, 4, 5)])
