"""Check the tensor cycle filter and the change equation on a passing pair."""

from fractions import Fraction
from itertools import product
from math import factorial, prod

from verify_three_block_twisted_square import word_group
from verify_visible_component_pins import cycles, inverse
from verify_visible_component_pins import product as compose


def matmul(a, b):
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col)) for col in zip(*b)) for row in a
    )


def power_sums(size):
    # Companion matrix of the polynomial with coefficients (-1)^j/j!.
    c = tuple(Fraction((-1) ** j, factorial(j)) for j in range(size + 1))
    return tuple(
        tuple(-c[size - i] if j == size - 1 else int(i == j + 1) for j in range(size))
        for i in range(size)
    )


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def test_tensor(perm, mats):
    n = len(perm)
    # In the trace, the input to factor i comes from position perm^-1(i).
    inv = inverse(perm)
    direct = sum(
        prod(mats[i][labels[i]][labels[inv[i]]] for i in range(n))
        for labels in product(range(len(mats[0])), repeat=n)
    )
    factored = 1
    for cycle in cycles(perm):
        a = mats[cycle[0]]
        for j in cycle[1:]:
            a = matmul(mats[j], a)
        factored *= trace(a)
    assert direct == factored
    return direct


def test_filters():
    for size in range(1, 10):
        a = power_sums(size)
        b = a
        for j in range(1, size + 1):
            assert trace(b) == int(j == 1)
            b = matmul(b, a)
    orders = [(0, 1, 2, 3, 4), (2, 0, 1, 4, 3), (4, 3, 2, 0, 1), (1, 2, 0, 3, 4)]
    mats = [((i + 2, i - 1), (2 * i + 3, 1)) for i in range(5)]
    for perm in orders:
        test_tensor(perm, mats)
        if any(len(c) in (2, 3) for c in cycles(perm)):
            assert test_tensor(perm, [power_sums(3)] * 5) == 0


def test_words():
    # Two-bank form of the two independent eight-letter solutions.
    d = (1, 5, 7, 0, 2, 6, 4, 3)
    e = (1, 2, 4, 7, 3, 6, 0, 5)
    y0 = (1, 3, 4, 0, 2, 6, 7, 5)
    z0 = (2, 1, 0, 3, 5, 4, 6, 7)

    def bank(p):
        return tuple(i + 8 for i in p)

    def matching(p):
        return bank(p) + inverse(p)

    y = matching(tuple(range(8)))
    z = inverse(z0) + bank(y0)
    b = matching(d)
    j = compose(b, y)
    for f in (d, e):
        c = matching(f)
        k = compose(c, z)
        assert compose(k, k) == compose(y, compose(k, z))
        assert word_group(16, k, z).countGenerators() == 0
        h = compose(b, c)
        pi = compose(inverse(d), f)
        assert h[:8] == pi
        assert all(h[8 + d[i]] == 8 + d[inverse(pi)[i]] for i in range(8))
        assert compose(compose(z, h), inverse(z)) == compose(
            compose(j, h), compose(inverse(j), h)
        )
        if f == e:
            assert sorted(map(len, cycles(pi))) == [1, 1, 3, 3]
            assert test_tensor(pi, [power_sums(2)] * 8) != 0
            assert test_tensor(pi, [power_sums(3)] * 8) == 0


if __name__ == "__main__":
    test_filters()
    test_words()
    print(
        "Verified exact power sums, noncommuting cycle traces, the two matching equations and both groups."
    )
