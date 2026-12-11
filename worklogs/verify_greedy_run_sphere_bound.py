"""Exact certificate for the meridian seed bound using runs of greedy classes."""

from fractions import Fraction as F

from verify_postponed_sphere_seed_bound import p, postponed_count


def check_original_run_bound():
    A = F(1381207, 9574650)
    C = F(214568, 4787325)
    B = 3 * C / 2
    planar18 = F(12542, 106385)
    planar20 = F(81428, 106385)
    greedy = F(11687, 106385)
    order_weights = {2: F(140504, 39894375), 4: F(132496, 39894375)}
    denominator = 67022550000
    charges = [F(k, denominator) for k in
               (3367000, 442260, 18019456, 2979626, 20346209, 7193654, 15060045)]
    run_charge = F(21749, 12766200)
    assert min(planar18, planar20, greedy, *order_weights.values(), *charges, run_charge) > 0
    assert planar18 + planar20 + greedy + sum(order_weights.values()) == 1
    assert planar18 / 18 + planar20 / 20 == C and A > 3 * C

    for d, raw in ((4, 1), (8, 2)):
        intercept18 = F(13, 180) if d == 4 else F(1, 12)
        intercept20 = F(13, 180) if d == 4 else F(4, 45)
        # For r >= 8 all constraints on the right are constant and all
        # seed costs on the left decrease as r increases.
        for r in range(1, 9):
            cost = planar18 * intercept18 + planar20 * intercept20 + greedy * p(r)
            cost += sum(w * p(postponed_count(d, r, s)) for s, w in order_weights.items())
            allowance = raw * (A - 3 * C) + B
            allowance += sum(w * ((d + s + 1 - 2 * r) * (r <= s) - (s + 1))
                             for s, w in enumerate(charges, 1))
            allowance += run_charge * (4 * (r == 1) + (r >= 5) - 2)
            assert cost <= allowance, (d, r, cost, allowance)

    for r in (1, 2, 3):
        assert p(r) <= A + B - C * r and 0 <= A - C * r
    assert F(1, 2) >= A + B
    assert F(8191, 28380) - 2 * A == F(954961, 9057618900)
    print(f"All local and global inequalities verified. Factorial exponent {2 * A}.")


def priority_charge(mode, s, b, d, r):
    single = d == 4
    if mode == "all":
        low, cap = r <= s, s + 1
    elif mode == "single":
        low, cap = single and r <= s, s + int(single)
    else:
        assert mode == "threshold"
        low, cap = r < s or (r == s and single), s + int(single)
    if b is None:
        return max(d, r) - 2 * r if low else -min(r, cap)
    if low:
        return min(max(d - r, 0), b) - r
    return int(r >= cap + b) - cap


def check_priority_bound():
    A, C = F(44167, 306315), F(13771, 306315)
    B = 3 * C / 2
    planar18, planar20, greedy = (F(x, 6807) for x in (958, 5056, 793))
    charges = {
        ("all", 1, None): F(39, 90760),
        ("all", 2, 7): F(26, 183789),
        ("all", 3, 7): F(14417, 36757800),
        ("all", 5, None): F(793, 11435760),
        ("all", 6, None): F(793, 17153640),
        ("all", 7, None): F(793, 4901040),
        ("single", 1, 3): F(364, 306315),
        ("threshold", 2, None): F(1859, 3675780),
        ("threshold", 3, 7): F(3497, 18378900),
        ("threshold", 5, None): F(793, 7147350),
    }
    assert min(planar18, planar20, greedy, *charges.values()) > 0
    assert planar18 + planar20 + greedy == 1
    assert planar18 / 18 + planar20 / 20 == C and A > 3 * C
    for d, raw in ((4, 1), (8, 2)):
        intercept18 = F(13, 180) if d == 4 else F(1, 12)
        intercept20 = F(13, 180) if d == 4 else F(4, 45)
        for r in range(1, 12):
            cost = planar18 * intercept18 + planar20 * intercept20 + greedy * p(r)
            allowance = raw * (A - 3 * C) + B
            allowance += sum(weight * priority_charge(mode, s, b, d, r)
                             for (mode, s, b), weight in charges.items())
            assert cost <= allowance, (d, r, cost, allowance)
    for r in (1, 2, 3):
        assert p(r) <= A + B - C * r and A >= C * r
    assert F(1, 2) >= A + B
    assert 2 * A == F(88334, 306315) < F(1381207, 4787325)
    print(f"Priority and run inequalities verified. Factorial exponent {2 * A}.")


def check_planar_remainder():
    A, C = F(10193298397, 70723711494), F(1593986852, 35361855747)
    B = 3 * C / 2
    planar18, planar20, greedy = (F(n, 7858190166)
                                 for n in (6 * 184444073, 5751217133, 1000308595))
    runs = {
        ("all", 1, 7): F(41070133, 104775868880),
        ("single", 1, 3): F(486581173, 353618557470),
        ("threshold", 2, 7): F(200061719, 282894845976),
        ("threshold", 3, 7): F(200061719, 471491409960),
        ("threshold", 4, 6): F(54292498, 176809278735),
    }
    planar_multipliers = [
        F(5115306703, 19802639218320), F(1178946431, 19802639218320),
        F(60205223, 2200293246480), F(8250034, 1237664951145),
        F(98956663, 565789691952), F(23345296, 176809278735),
    ]
    assert min(planar18, planar20, greedy, *runs.values(), *planar_multipliers) > 0
    assert planar18 + planar20 + greedy == 1
    assert planar18 / 18 + planar20 / 20 + sum(planar_multipliers) == C
    assert A > 3 * C
    for d, raw in ((4, 1), (8, 2)):
        intercept18 = F(13, 180) if d == 4 else F(1, 12)
        intercept20 = F(13, 180) if d == 4 else F(4, 45)
        for r in range(1, 12):
            cost = planar18 * intercept18 + planar20 * intercept20 + greedy * p(r)
            allowance = raw * (A - 3 * C) + B
            allowance += sum(w * priority_charge(mode, s, b, d, r)
                             for (mode, s, b), w in runs.items())
            allowance += sum(w * (3 * raw - r if r <= s else -(s + 1))
                             for s, w in enumerate(planar_multipliers, 4))
            assert cost <= allowance, (d, r, cost, allowance)
    for r in (1, 2, 3):
        assert p(r) <= A + B - C * r and A >= C * r
    assert F(1, 2) >= A + B
    assert 2 * A == F(10193298397, 35361855747) < F(32, 111) < F(88334, 306315)
    print(f"Planar remainder inequalities verified. Factorial exponent {2 * A}.")


def check_priority_planar_remainder():
    A = F(434670375683, 3016129795260)
    C = F(68017923527, 1508064897630)
    B = 3 * C / 2
    planar18 = F(7203828243, 50268829921)
    planar20 = F(72394672175, 100537659842)
    greedy = F(13735331181, 100537659842)
    runs = {
        ("all", 1, 7): F(10862325461, 36193557543120),
        ("threshold", 1, 3): F(14740883183, 9048389385780),
        ("threshold", 2, 7): F(16033735757, 18096778771560),
        ("threshold", 3, 7): F(2287385321, 6032259590520),
    }
    remainders = {
        ("all", 4): F(3627426309, 28150544755760),
        ("all", 5): F(1942775497, 28150544755760),
        ("all", 8): F(2375629867, 12064519181040),
        ("all", 9): F(63143782, 754032448815),
        ("threshold", 3): F(287300572, 2262097346445),
        ("threshold", 4): F(4366641383, 9048389385780),
        ("threshold", 7): F(994781489, 28150544755760),
        ("threshold", 8): F(298128337, 21112908566820),
    }
    assert min(planar18, planar20, greedy, *runs.values(), *remainders.values()) > 0
    assert planar18 + planar20 + greedy == 1
    assert planar18 / 18 + planar20 / 20 + sum(remainders.values()) == C
    assert A > 3 * C
    for d, raw in ((4, 1), (8, 2)):
        intercept18 = F(13, 180) if d == 4 else F(1, 12)
        intercept20 = F(13, 180) if d == 4 else F(4, 45)
        for r in range(1, 12):
            cost = planar18 * intercept18 + planar20 * intercept20 + greedy * p(r)
            allowance = raw * (A - 3 * C) + B
            allowance += sum(w * priority_charge(mode, s, b, d, r)
                             for (mode, s, b), w in runs.items())
            for (mode, s), w in remainders.items():
                low = r < s or (r == s and (mode == "all" or d == 4))
                cap = s + int(mode == "all" or d == 4)
                allowance += w * (3 * raw - r if low else -min(r, cap))
            assert cost <= allowance, (d, r, cost, allowance)
    for r in (1, 2, 3):
        assert p(r) <= A + B - C * r and A >= C * r
    assert F(1, 2) >= A + B
    assert 2 * A == F(434670375683, 1508064897630) < F(49, 170) < F(10193298397, 35361855747)
    print(f"Priority planar remainder inequalities verified. Factorial exponent {2 * A}.")


if __name__ == "__main__":
    check_original_run_bound()
    check_priority_bound()
    check_planar_remainder()
    check_priority_planar_remainder()
