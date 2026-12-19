"""Check sheet transport lengths and minimal tuples in the four-return mother."""

from itertools import permutations, product
from math import comb, factorial
from random import Random

from verify_one_common_fixed_site import allowed
from verify_two_free_involutions import MOTHER
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive
from verify_universal_slot_lifts import defect


def lift(g, rotations):
    d = len(rotations[0])
    return tuple(g[i] * d + j for i, s in enumerate(rotations) for j in s)


def inventory(a, t, y):
    return [cycles(h) for h in (a, y, t, mul(t, a), mul(y, t), mul(y, t, a))]


def path(k):
    p = 2 * (k - 1)
    a = perm(p, *[(i, i + 1) for i in range(0, p, 2)])
    t = perm(p, *[(i, i + 1) for i in range(1, p - 1, 2)])
    free = [*range(0, p, 2), p - 1]
    return a, t, a, free


def paired_transport(a, d, rng):
    reps = [None] * len(a)
    total = 0
    for i, j in enumerate(a):
        if i < j:
            reps[i] = tuple(rng.sample(range(d), d))
            reps[j] = inv(reps[i])
            total += d - cycles(reps[i])
    return reps, total


def verify(a, t, y, rs, rng, tree):
    d = len(rs[0])
    p = len(a)
    rr, ex = paired_transport(a, d, rng)
    ss, ey = paired_transport(y, d, rng)
    if tree:
        ex = ey = 0
        rr = ss = [perm(d)] * p
    aa, tt, yy = lift(a, rr), lift(t, rs), lift(y, ss)
    deficits = [d * i - j for i, j in zip(inventory(a, t, y), inventory(aa, tt, yy))]
    length = ex + ey + sum(d - cycles(q) for q in rs)
    # Actual loss from summing the step lengths versus cycle products.
    loss = 4 * length - sum(deficits[2:])
    assert loss >= 0 and loss % 2 == 0
    if not tree:
        return
    assert transitive(aa, tt, yy)
    assert allowed(aa, tt, mul(yy, tt))
    assert deficits == [0, 0] + [d - 1] * 4
    assert loss == 0 and defect((aa, tt, yy), MOTHER) == 0
    back = inv(tt)

    # The sheet ordering above interleaves the endpoints of the a pairs.
    def label(i):
        return 1 + (i // (2 * d)) * d + (i % d)

    def grad(i):
        return [-label(back[i]), label(i)]

    rows = [[1]] + [grad(i) + grad(j) for i, j in enumerate(yy) if i < j]
    eliminate(rows, p * d // 2)


def main():
    rng = Random(201468)
    tested = 0
    for k in (2, 3, 4):
        a, t, y, free = path(k)
        for d in (2, 3, 4):
            count = 0
            one = perm(d)
            for data in product(permutations(one), repeat=k):
                if sum(d - cycles(s) for s in data) != d - 1 or not transitive(*data):
                    continue
                count += 1
                if count > 48:
                    continue
                rs = [one] * len(a)
                for i, rotation in zip(free, data):
                    rs[i] = rotation
                verify(a, t, y, rs, rng, True)
                tested += 1
            assert count == factorial(d - 1) * comb(k * d, d) // ((k - 1) * d + 1)
        for _ in range(10):
            rs = [tuple(rng.sample(range(8), 8)) for i in a]
            verify(a, t, y, rs, rng, False)
    print("Minimum lifts, rooted counts, four deficits and elimination", tested)


if __name__ == "__main__":
    main()
