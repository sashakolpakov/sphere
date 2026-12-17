"""Check the exact counts and wreath images against all small native tables."""
from collections import Counter
from itertools import permutations
from math import comb, factorial

from verify_full_wreath_native_doubling import group_order, triangulation


def predicted_counts(d, m):
    """Invert the divisibility counts from the largest possible gcd downwards."""
    divisors = [t for t in range(1, d // m + 1) if d % t == 0]
    primitive = {}
    for t in reversed(divisors):
        total = comb(d // t - 1, m - 1)
        primitive[t] = total - sum(count for u, count in primitive.items() if u % t == 0)
    core_spheres = comb(2 * m, m) // (m + 1)
    return {t: count * core_spheres for t, count in primitive.items() if count}


def check(d, m):
    identity = tuple(range(d))
    a = (*range(1, m), 0, *range(m, d))
    b = (1, 0, *range(2, d))
    expected = predicted_counts(d, m)
    orders = {t * factorial(d // t)**t: t for t in expected}
    assert len(orders) == len(expected)
    actual = Counter()
    for c in permutations(identity):
        tri = triangulation((identity, a, b, c))
        if tri.isConnected() and tri.isValid() and not tri.isIdeal() and tri.isSphere():
            actual[orders[group_order((a, b, c))]] += 1
    assert actual == {t: count * factorial(d - m) for t, count in expected.items()}
    print(f"{d} sheets, core {m}: {expected}", flush=True)


if __name__ == "__main__":
    for degree in range(3, 7):
        for core_size in range(3, degree + 1):
            check(degree, core_size)
