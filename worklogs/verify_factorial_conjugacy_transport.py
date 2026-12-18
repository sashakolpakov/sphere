"""Check the two-generator conjugacy stock and its actual native marginal."""

from itertools import permutations
from math import factorial, gcd


def inverse(p):
    arr = [0] * len(p)
    for i, j in enumerate(p):
        arr[j] = i
    return tuple(arr)


def cycles(p):
    todo = set(range(len(p)))
    result = []
    while todo:
        i = next(iter(todo))
        circuit = []
        while i in todo:
            todo.remove(i)
            circuit.append(i)
            i = p[i]
        result.append(tuple(circuit))
    return result


def check(q, prime):
    active = list(range(4, q))
    stock = 0
    planar = []
    for tail in permutations(active[1:]):
        long_cycle = [active[0], *tail]
        a = list(range(q))
        a[1], a[2] = 2, 1
        for i, j in zip(long_cycle, long_cycle[1:] + long_cycle[:1]):
            a[i] = j
        power = tuple(range(q))
        for _ in range(q - 4):
            power = tuple(a[i] for i in power)
        assert power[1] == 2 and power[2] == 1
        assert sum(i != j for i, j in enumerate(power)) == 2

        if prime:
            assert a[3] == 3
            delta = (a[-3] + 3) % q
            assert gcd(delta, q) == 1
            assert len({(i * delta) % q for i in range(q)}) == q

        inv = inverse(a)
        face = tuple(inv[(i + 1) % q] for i in range(q))
        euler = len(cycles(a)) + 1 + len(cycles(face)) - q
        if euler == 2:
            planar.append(long_cycle)
        stock += 1
    assert stock == factorial(q - 5)
    assert planar == [active]
    return stock


if __name__ == "__main__":
    print("Verified", check(9, False) + check(11, True),
          "registrations and the unique planar marginal at each degree.")
