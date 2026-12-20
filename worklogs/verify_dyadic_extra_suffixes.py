"""Check extra-sites-in-dyadic-rows-and-independent-suffix-products.md."""

from itertools import pairwise
from random import Random

from verify_four_positions_per_site import inserted, inverse, metric, mul
from verify_ordered_rectangle_corners import parity, rank
from verify_two_order_crossing_price import random_basis, variation


def check(d, mode, rng):
    n = 1 << d
    base = {(i, j) for i in range(n + 1) for j in range(n + 1) if i * j % n == 0}

    def v(i):
        return (i & -i).bit_length() - 1 if i else d

    fields, ends, extras = {}, {}, []
    for t in range(n):
        tau = v(t)
        raw_count = 0
        for s in range(tau + 1):
            stride = n >> s
            step = n >> tau
            for lo in range(0, n, stride):
                hi = lo + stride
                raw = list(range(lo + step, hi, step))
                raw_count += len(raw)
                selected = [
                    j
                    for j in raw
                    if mode == "all" or (mode == "some" and rng.randrange(3) == 0)
                ]
                extras.extend((t, s, j) for j in selected)
                for a, b in pairwise([lo, *selected, hi]):
                    end = (t + (1 << s), b)
                    if b == hi and not (hi // stride) % 2:
                        end = None
                    else:
                        assert end not in ends
                        ends[end] = (t, s, a, b)
                    for k in range(a, b):
                        fields[t, s, k] = end
        assert raw_count == (tau - 1) * (1 << tau) + 1
    sites = base | {(t + (1 << s), j) for t, s, j in extras}
    assert set(ends) == {(i, j) for i, j in sites if i and j}
    assert len(sites) == len(base) + len(extras)
    basis = random_basis(len(ends), rng)
    u = metric(basis)
    words = dict(zip(ends, basis, strict=True))
    words[None] = []

    def f(t, s, k):
        return words[fields.get((t, s, k))]

    def suffix(t, s, k):
        return mul(*(f(t, q, k) for q in range(s, v(t) + 1)))

    e = sum(len(suffix(t, s + 1, j - 1)) for t, s, j in extras)
    starts = sum(
        variation([suffix(t, 0, k) for k in range(-1, n + 1)]) for t in range(n)
    )
    stops = 0
    for i in range(1, n + 1):
        row = []
        for k in range(-1, n + 1):
            z = mul(*(f(i - (1 << s), s, k) for s in range(v(i) + 1)))
            row.append(z)
        stops += variation(row)
    assert starts <= 2 * u + 2 * e and stops <= 2 * u
    for i, j in sites:
        if not i:
            continue
        a = v(i)
        extra = mul(*(f(((i - 1) >> s) << s, s, j - 1) for s in range(a + 1, d + 1)))
        if (i, j) in base:
            assert extra == []
        else:
            assert extra == suffix(i - (1 << a), a + 1, j - 1)
    time = sorted(sites, key=lambda p: (p[0], -p[1]))
    space = sorted(sites, key=lambda p: (p[1], -p[0]))
    idx = {p: k for k, p in enumerate(space)}
    order = [idx[p] for p in time]
    for guards in (False, True):
        a = {}
        for i in range(n + 1):
            for j in range(n + 1):
                middle = mul(*(f((i >> s) << s, s, j) for s in range(d + 1)))
                left = [len(ends) + i + 1] if guards else []
                right = [len(ends) + n + 2 + j] if guards and j < n else []
                a[i, j] = mul(left, middle, right)

        def at(i, j, table=a):
            return table.get((i, j), [])

        w = {}
        for i, j in a:
            block = mul(
                inverse(at(i, j - 1)),
                at(i, j),
                inverse(at(i - 1, j)),
                at(i - 1, j - 1),
            )
            if (i, j) in sites:
                w[i, j] = block
            else:
                assert block == []
        factors = [w[p] for p in time]
        prefixes = [at(i - 1, j - 1) for i, j in time]
        assert inserted(order, factors)[0] == prefixes
        if guards:
            assert rank(map(parity, factors)) == len(sites)
        cost_extra = 2 * len(sites) if guards else 0
        assert metric(factors) <= 4 * u + 4 * e + cost_extra
        assert variation(prefixes) <= 2 * u + 2 * e + cost_extra


if __name__ == "__main__":
    random = Random(165319)
    for exp in range(1, 6):
        for which in ("none", "some", "all"):
            check(exp, which, random)
    print(
        "Dyadic extras, tails, all simultaneous changes, binary rank and prices passed."
    )
