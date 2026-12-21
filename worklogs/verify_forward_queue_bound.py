"""Audit the uniform signed seed estimate and the logarithmic block constant."""

from fractions import Fraction as F
from itertools import product


def verify(k):
    alpha = 3 - F(2, k)
    c = 4 + 4 / alpha
    theta = F(16 * k - 8, 83 * k - 42)
    assert 5 * c + 1 == c / theta
    assert 8 * (5 * c + 1) <= 228
    assert theta - F(16, 83) == F(8, 83 * (83 * k - 42))
    for d, r in product(range(7), range(9)):
        p = d + r
        if p < 2:
            continue
        if not r:
            assert p + 1 <= c * (p - 1)
            continue
        extra = (3 * alpha - 1) * d
        if d <= 2:
            extra += 3 * min(5, r) + int(d == 0)
        if extra >= 5 * alpha + 1:
            continue
        if d == 0 and p == 2:
            assert 2 * p - 2 < 3 + 1 and 2 * p - 1 < 3 + 3
            continue
        upper = {(0, 3): 8, (0, 4): 15, (1, 1): 5, (1, 2): 10}[d, r]
        assert upper + F(p, 8) <= c * (p - 1)
    for p in [2, 3, 4]:
        # D=0, initial A* forces an additional free unit.
        good = 2 * p - 2 - 4
        if good >= 0:
            assert 1 + good + 1 + 2 * (p - 1) + p - 1 <= c * (p - 1) - F(p, 8)
    # D=1, r=2. Three nonexceptional fives cannot cost only 3.
    assert 3 * alpha - 2 * (alpha - 1) > 3
    assert (4 + 2 * alpha) / alpha < 4


if __name__ == "__main__":
    for k in [*range(6, 100), 10**3, 10**10]:
        verify(k)
    theta = F(16, 83)
    assert theta * F(29, 34) == F(232, 1411)
    assert 1 - theta * F(23, 34) == F(1227, 1411)
    print("All signed balances and queue coefficients passed.")
