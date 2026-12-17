"""Check the displacement bound directly on the conjugate of the fixed permutation."""

from itertools import permutations, product
from math import comb

from verify_clock_square_pairings import FIVE_SIGMA, cycles, five_block_lift
from verify_ternary_square_triangle_test import compose, inverse
from verify_tree_shore_positive_cycles import native_table


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def put_cycle(permutation, cycle):
    for i, j in zip(cycle, cycle[1:] + cycle[:1]):
        permutation[i] = j


def fill_interval(permutation, start, stop, choice):
    sites = list(range(start, stop))
    if choice == "reflection":
        for i, j in zip(sites, reversed(sites)):
            permutation[i] = j
    if choice == "cycle":
        put_cycle(permutation, list(reversed(sites)))


def test(h, k, left, right):
    t = h // 2
    total = h + 7
    sigma = list(range(total))
    for i in range(k):
        put_cycle(sigma, [2 * i, t + k - 1 - i, 2 * i + 1])
    fill_interval(sigma, 2 * k, t, left)
    fill_interval(sigma, t + k, h - 3 * k, right)
    sigma = tuple(sigma)
    step = tuple((s - 1) % total for s in range(total))
    assert len(cycles(sigma)) + len(cycles(compose(inverse(sigma), step))) == total + 1

    ident = tuple(range(total))
    page = list(ident)
    put_cycle(page, list(reversed(range(h, h + 5))))
    put_cycle(page, [h + 5, h + 6])
    partner, _, fixed = five_block_lift(sigma, ident, tuple(page))
    conjugate = compose(partner, compose(fixed, inverse(partner)))
    out = [conjugate[5 * s + FIVE_SIGMA[3]] for s in range(total)]
    assert all(i % 5 == FIVE_SIGMA[2] for i in out)
    target = tuple(i // 5 for i in out)
    assert target == compose(sigma, sigma)
    energy = min(sum(min((j - i - u) % total, (i + u - j) % total)
                     for i, j in enumerate(target)) for u in range(total))
    assert 2 * energy >= k * h
    return energy


def natural_pair(d):
    clock = tuple((s - 1) % d for s in range(d))
    adjacent = list(range(d))
    adjacent[-2], adjacent[-1] = adjacent[-1], adjacent[-2]
    return clock, tuple(adjacent)


def check_natural_census(d):
    clock, adjacent = natural_pair(d)
    count = 0
    for x in permutations(range(d)):
        # The native constructor emits (clock, adjacent, identity, x).
        tri = native_table(clock, compose(inverse(x), adjacent), x)
        expected = len(cycles(x)) + len(cycles(compose(inverse(x), clock))) == d + 1
        assert tri.isSphere() == expected
        count += expected
    assert count == catalan(d)
    return count


def check_natural_length(d, k, left, right):
    t = d // 2
    clock, _ = natural_pair(d)
    partner = list(range(d))
    for i in range(k):
        put_cycle(partner, [2 * i, t + k - 1 - i])
    fill_interval(partner, 2 * k, t, left)
    fill_interval(partner, t + k, d - k - 1, right)
    partner = tuple(partner)
    conjugate = compose(inverse(partner), compose(clock, partner))
    assert len(cycles(partner)) + len(cycles(compose(inverse(partner), clock))) == d + 1
    energy = min(sum(min((j - i - z) % d, (i + z - j) % d)
                     for i, j in enumerate(conjugate)) for z in range(d))
    assert 4 * energy >= k * d
    return energy


if __name__ == "__main__":
    for d in range(3, 7):
        print(f"d={d}: exact natural-table sphere stock {check_natural_census(d)}")
    for h, k in [(48, 2), (97, 4), (240, 10), (384, 15)]:
        energies = [test(h, k, a, b) for a, b in product(("identity", "reflection", "cycle"), repeat=2)]
        for a, b in product(("identity", "reflection", "cycle"), repeat=2):
            check_natural_length(h, k, a, b)
        stock = catalan(h // 2 - 2 * k) * catalan(h - h // 2 - 4 * k)
        print(f"h={h}, k={k}: minimum sampled displacement {min(energies)}, "
              f"exact interval stock has {stock.bit_length()} binary digits")
