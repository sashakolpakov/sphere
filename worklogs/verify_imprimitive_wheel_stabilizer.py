"""Check the finite image, its normal closure, and the shorter patch inverse."""

from itertools import permutations, product
from math import factorial, lcm

from sympy.combinatorics import Permutation, PermutationGroup


def all_cycles(p):
    unseen = set(range(len(p)))
    result = []
    while unseen:
        i = min(unseen)
        cycle = []
        while i in unseen:
            unseen.remove(i)
            cycle.append(i)
            i = p[i]
        result.append(cycle)
    return result


def recover(g, arrows):
    # Each component is a path after deleting one incoming arrow per cycle.
    out = dict(arrows)
    targets = set(out.values())
    for start in range(g):
        if start not in targets:
            end = start
            while end in out:
                end = out[end]
            out[end] = start
    return tuple(out[i] for i in range(g))


def wheel(a, b, k, reverse):
    g = a * b
    p = list(range(g))
    for t in range(k):
        first = 3 if t == 0 else 1
        orbit = list(range(first, b))
        if reverse:
            orbit.reverse()
        for i, j in zip(orbit, orbit[1:] + orbit[:1]):
            p[t + a * i] = t + a * j
    p[a], p[2 * a] = p[2 * a], p[a]
    return p


def check_stabilizer(a, b, k, reverse):
    g = a * b
    p = wheel(a, b, k, reverse)
    assert g - len(all_cycles(p)) == k * (b - 2) - 1
    x = Permutation(p)
    r = Permutation(list(range(1, g)) + [0])
    group = PermutationGroup([x, r])
    stabilizer = group.stabilizer(0)
    assert group.order() == a * factorial(b) ** a
    assert stabilizer.order() == factorial(b - 1) * factorial(b) ** (a - 1)
    returns = [r**t * x * r**(-t) for t in range(a)]
    assert all(f(0) == 0 for f in returns)
    exponent = lcm(b - 3, b - 1)
    moves = [(f**exponent).support() for f in returns]
    assert all(len(pair) == 2 and pair[0] % a == pair[1] % a for pair in moves)
    assert {pair[0] % a for pair in moves} == set(range(a))
    assert stabilizer.normal_closure(returns).order() == stabilizer.order()


def check_patch_inverse(maximum):
    count = 0
    for g in range(1, maximum + 1):
        for p in permutations(range(g)):
            for omitted in product(*all_cycles(p)):
                marked = set(range(g)).difference(omitted)
                sources = [i for i in range(g) if p[i] in marked]
                order_at_h = [p[i] for i in sources]
                assert recover(g, zip(sources, order_at_h)) == p
                count += 1
    return count


if __name__ == "__main__":
    samples = [(2, 8, 1), (2, 8, 2), (3, 8, 2), (2, 10, 2)]
    for sample, reversed_cycle in product(samples, (False, True)):
        check_stabilizer(*sample, reversed_cycle)
    print(f"Verified full wreath products and normal closures on {2 * len(samples)} tables.")
    print(f"Recovered {check_patch_inverse(7):,} permutation and omission choices.")
