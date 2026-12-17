"""Exhaust the reflection-pair sphere slice by connector fixed-point count."""

from collections import Counter
from math import comb, factorial

from verify_two_return_port_order_mass import compose, cycles


def involutions(q):
    row = list(range(q))

    def complete(remaining):
        if not remaining:
            yield tuple(row)
            return
        i, *rest = remaining
        yield from complete(rest)
        for position, j in enumerate(rest):
            row[i], row[j] = j, i
            yield from complete(rest[:position] + rest[position + 1:])
            row[i], row[j] = i, j

    yield from complete(list(range(q)))


def check(m):
    q = 2 * m + 1
    a = tuple((-i) % q for i in range(q))
    b = tuple((1-i) % q for i in range(q))
    observed = Counter()
    candidates = Counter()
    for x in involutions(q):
        fixed = sum(i == j for i, j in enumerate(x))
        candidates[fixed] += 1
        sphere = len(cycles(compose(a, x))) + len(cycles(compose(b, x))) == q + 1
        if q <= 7:
            from verify_full_wreath_native_doubling import triangulation
            example = triangulation((tuple(range(q)), a, b, x))
            assert sphere == (example.isValid() and not example.isIdeal() and example.isSphere())
        if sphere:
            observed[fixed] += 1
    for t in range(m + 1):
        assert candidates[2*t+1] == factorial(q) // (factorial(2*t+1) * 2**(m-t) * factorial(m-t))
        assert observed[2*t+1] == (t+1) * comb(2*m+2, m-t) // (m+1)
    assert sum(observed.values()) == comb(q, m)
    print(f"{q} sheets, {sum(observed.values())} sphere tables. Counts by fixed points: {sorted(observed.items())}")


if __name__ == "__main__":
    for half_size in range(1, 7):
        check(half_size)
