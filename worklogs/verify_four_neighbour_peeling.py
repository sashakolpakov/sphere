"""Check the rational inequalities in four-neighbour-peeling-in-the-sphere-count.md."""

from fractions import Fraction as F
from itertools import product


def p(r):
    return F(1, (r + 1) * (r + 2))


def check_greedy_order():
    weights = {s: F(2, 10 * (s + 1) * (s + 2) * (s + 3)) for s in range(1, 7)}
    weights[7] = F(1, 720)
    assert min(weights.values()) > 0
    assert sum(weights.values()) == F(1, 60)
    assert weights[1] == F(1, 120)
    for r in range(1, 8):
        assert sum((9 + s - 2 * r) * weights[s] for s in range(r, 8)) == p(r) - p(8)
    assert p(8) + sum((s + 1) * weight for s, weight in weights.items()) == F(1, 15)

    # Normalize to u+v=1. Both sides are affine on either side of the breakpoint.
    for u in (F(0), F(1, 2), F(1)):
        corrected = F(1, 15) + 4 * sum(weights.values()) * u
        corrected -= 4 * weights[1] * max(F(0), u - F(1, 2))
        assert corrected <= F(7, 60) * u + F(1, 12) * (1 - u)


def check_schnyder_orders():
    single = F(13, 180)
    for multiple, price in ((F(1, 12), F(1, 18)), (F(4, 45), F(1, 20))):
        for dummy_count in range(4):
            # Higher degrees only strengthen the required sum. Capping each
            # coordinate at seven preserves the degree-four lower bound on it.
            minimum = 2 if dummy_count == 0 else 1
            mean = max(
                sum(map(p, ranks)) / 3
                for ranks in product(range(minimum, 8), repeat=3)
                if sum(ranks) >= 7 - dummy_count
            )
            assert mean <= single + price * dummy_count
        # In the last case any additional dummy only increases the allowance.
        multiple_means = (p(2), (2 * p(1) + p(2)) / 3, p(1))
        assert all(cost <= multiple + j * price for j, cost in enumerate(multiple_means))

        second = max((2 * p(1) + p(4)) / 3 - single, p(1) - multiple)
        third = max(
            (p(2) + p(1) + p(4)) / 3 - single,
            (2 * p(1) + p(2)) / 3 - multiple,
            p(1) - multiple - price,
        )
        assert second <= 2 * price                         # Outer dummy at a3.
        assert second + third <= 3 * price                 # Both outside spots real.


def check_total():
    a, c = F(97, 672), F(5, 112)
    b0 = 3 * c / 2
    w_grow, w_18, w_20 = F(13, 112), F(9, 112), F(90, 112)
    assert w_grow + w_18 + w_20 == 1
    assert a - 3 * c == F(1, 96)
    assert w_grow * F(7, 60) + (w_18 + w_20) * F(13, 180) == a - 3 * c + b0
    assert (w_grow + w_18) / 12 + w_20 * F(4, 45) == 2 * (a - 3 * c) + b0
    assert w_18 / 18 + w_20 / 20 == c
    for degree in (1, 2, 3):
        assert p(degree) <= a + b0 - c * degree
        assert 0 <= a - c * degree

    # Insert K >= W, L >= 3(e-b), U <= 2g and W <= 2b in that order.
    assert 2 * b0 - 3 * c == 0
    root_coefficient = p(0) - a - b0
    assert root_coefficient >= 0
    assert 2 * a == F(97, 336)
    assert 2 * root_coefficient + 3 * c == F(239, 336)
    assert F(13, 45) - 2 * a == F(1, 5040)


if __name__ == "__main__":
    check_greedy_order()
    check_schnyder_orders()
    check_total()
    print("Verified the greedy, Schnyder, boundary and global estimates for 97/336.")
