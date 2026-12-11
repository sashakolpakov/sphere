"""Check the cap and child transfers in the inclusive donor basis."""

from functools import cache
from itertools import pairwise, permutations

from verify_donor_rectangle_contours import RectangleWords
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply


def packets(values, increasing=True):
    n = len(values)
    for mask in range(1 << (n - 1)):
        cuts = [i for i in range(1, n) if mask & (1 << (i - 1))]
        runs = [list(range(a, b)) for a, b in pairwise([0, *cuts, n])]
        if not increasing or all(
            all(values[i] < values[j] for i, j in pairwise(run)) for run in runs
        ):
            yield runs


def length(model, time, ceiling):
    q = time, ceiling
    model.build(q)
    return model.summary[q][0]


def check(left, right, lr, rr):
    q, nl = len(rr), len(left)
    level = [i for i, run in enumerate(rr) for _ in run]
    values, cuts = [], []
    for i, (lo, hi) in enumerate(zip(lr, rr, strict=True)):
        for t in lo:
            cuts.append(("L", t, len(values), i))
            values.append(left[t])
        cuts.append(("C", i, len(values), i))
        values.append(nl + i)
        for t in hi:
            cuts.append(("R", t, len(values), i))
            values.append(nl + q + right[t])
    lmodel, model = RectangleWords(left), RectangleWords(values)

    @cache
    def lifted(time, ceiling, cap):
        last = []
        for t in reversed(range(time)):
            if right[t] < ceiling and (not last or right[t] > right[last[-1]]):
                last.append(t)
        last.reverse()
        if not last:
            return 1
        extra = 2 * (level[last[-1]] < cap)
        return (
            len(last)
            + extra
            + sum(lifted(i + 1, right[j] + 1, level[i]) for i, j in pairwise(last))
        )

    for kind, t, time, cap in cuts:
        if kind == "L":
            assert length(model, time, left[t]) == length(lmodel, t, left[t])
        elif kind == "C":
            expected = (
                1 if not cap else 2 + length(lmodel, lr[cap][0], left[lr[cap][-1]] + 1)
            )
            assert length(model, time, nl + cap) == expected
        else:
            for v in range(len(right) + 1):
                assert length(model, time, nl + q + v) == lifted(t, v, cap)
                assert length(model, time + 1, nl + q + v) == lifted(t + 1, v, cap)


def donor_price(points, images):
    total = 9 * len(points)
    for i, (v, y) in enumerate(points):
        earlier = tuple(z for w, z in points[:i] if w < v)
        total += (
            4 * len(images[y])
            + len(evaluate(earlier, images))
            + len(evaluate((*earlier, y), images))
        )
    return total


def check_shared_caps(left, right, lr, rr):
    nl, nr, q = len(left), len(right), len(lr)
    lp = [(v, t + 1) for t, v in enumerate(left)]
    rp = [(nl + q + v, nl + t + 1) for t, v in enumerate(right)]
    # Two private Nielsen changes test that the coupling accepts arbitrary child charts.
    lwords = {y: (y,) if t == 0 else (y - 1, y) for t, (_, y) in enumerate(lp)}
    rwords = {y: (y,) if t == 0 else (-y + 1, y) for t, (_, y) in enumerate(rp)}
    coupled = dict(lwords)
    points = []
    prior_cap = ()
    left_total = 0
    for i, (lo, hi) in enumerate(zip(lr, rr, strict=True)):
        cap = (nl + nr + i + 1,)
        vl = multiply(*(lwords[lp[t][1]] for t in lo))
        left_total += len(vl)
        coupled[cap[0]] = multiply(inverse(vl), inverse(prior_cap), cap)
        points.extend(lp[t] for t in lo)
        assert evaluate(tuple(y for v, y in points if v < nl + i), coupled) == multiply(
            prior_cap, vl
        )
        points.append((nl + i, cap[0]))
        for t in hi:
            j, y = rp[t]
            child = evaluate(tuple(z for v, z in rp[:t] if v < j), rwords)
            assert evaluate(tuple(z for v, z in points if v < j), coupled) == multiply(
                child, cap
            )
            coupled[y] = multiply(inverse(cap), rwords[y], cap)
            points.append((j, y))
        for a in range(len(lo) + 1):
            for b in range(len(hi) + 1):
                data = [
                    *(lp[t][1] for t in lo[a:]),
                    cap[0],
                    *(rp[t][1] for t in hi[:b]),
                ]
                expected = multiply(
                    inverse(multiply(*(lwords[lp[t][1]] for t in lo[:a]))),
                    inverse(prior_cap),
                    multiply(*(rwords[rp[t][1]] for t in hi[:b])),
                    cap,
                )
                assert evaluate(data, coupled) == expected
        prior_cap = cap
    assert (
        donor_price(points, coupled)
        == donor_price(lp, lwords)
        + donor_price(rp, rwords)
        + 10 * nr
        + 5 * left_total
        + 19 * q
        - 5
    )


def main():
    cases = couplings = 0
    for n in range(1, 4):
        for m in range(1, 4):
            for left in permutations(range(n)):
                for right in permutations(range(m)):
                    for lr in packets(left):
                        for rr in packets(right):
                            if len(lr) == len(rr):
                                check(left, right, lr, rr)
                                cases += 1
                    for lr in packets(left, False):
                        for rr in packets(right, False):
                            if len(lr) == len(rr):
                                check_shared_caps(left, right, lr, rr)
                                couplings += 1
    print(
        f"Verified {cases} inclusive-basis transfers and {couplings} common-cap substitutions with interval products and exact donor prices."
    )


if __name__ == "__main__":
    main()
