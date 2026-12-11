"""Exact certificate for postponing-low-count-classes-in-the-sphere-bound.md."""

from fractions import Fraction as F


def p(r):
    return F(1, (r + 1) * (r + 2))


def postponed_count(d, r, s):
    if r <= s:
        return max(0, d - r)
    return max(0, r - s - 1)


def main():
    A, C = F(8191, 56760), F(423, 9460)
    B = 3 * C / 2
    planar = F(423, 473)
    postponed = [F(846, 101695), F(143997, 20339000),
                 F(21786249, 4840682000), F(3249373, 968136400)]
    greedy = 1 - planar - sum(postponed)
    multipliers = [F(23, 665640), F(2203, 61017000), F(184163, 1659662400), 0,
                   F(74815109, 193627280000), F(20392123, 145220460000),
                   0, F(51588857, 193627280000)]
    extra = F(13, 85140)
    assert min(greedy, planar, *postponed) > 0
    assert min(extra, *multipliers) >= 0
    assert planar / 20 == C and A > 3 * C

    for d, raw_count, planar_cost in [(4, 1, F(13, 180)), (8, 2, F(4, 45))]:
        # At r >= 9 both greedy penalties are constant. Every order's cost
        # is then either constant or decreasing, so r=9 covers the tail.
        for r in range(1, 10):
            cost = planar * planar_cost + greedy * p(r)
            cost += sum(h * p(postponed_count(d, r, s))
                        for s, h in enumerate(postponed, 1))
            allowance = raw_count * (A - 3 * C) + B
            allowance += sum(w * ((d + s + 1 - 2 * r) * (r <= s) - (s + 1))
                             for s, w in enumerate(multipliers, 1))
            allowance += extra * (4 * (r == 1) - 2)
            assert cost <= allowance, (d, r, cost, allowance)

    for r in range(1, 4):
        assert p(r) <= A + B - C * r and 0 <= A - C * r
    assert F(1, 2) - A - B >= 0
    assert 2 * (F(1, 2) - A - B) + 3 * C == 1 - 2 * A
    assert 2 * A == F(8191, 28380)
    assert F(97, 336) - 2 * A == F(19, 264880)
    print("Verified all 18 local inequalities and the global coefficient 8191/28380.")


if __name__ == "__main__":
    main()
