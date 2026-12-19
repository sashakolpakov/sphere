"""Check eligible cuts and rational flow survival on central lifts."""

from verify_cofacial_square_splice import cycle_on, rational_rank
from verify_full_masked_square import prefix, size
from verify_masked_successor_inverse import mul
from verify_permuted_square_rows import (
    count,
    cycles,
    first_return,
    inverse,
    orbit_count,
)


def central_lift(p, degree, shift):
    return tuple(degree * j + (h + shift) % degree for j in p for h in range(degree))


def check(degree):
    coarse_a = (11, 6, 13, 10, 8, 9, 1, 14, 4, 5, 3, 0, 17, 2, 7, 16, 15, 12)
    coarse_b = tuple(i - i % 3 + (i + 1) % 3 for i in range(18))
    coarse_s = mul(coarse_a, inverse(coarse_b))
    genus_deficit = 20 - count(coarse_a) - count(coarse_b) - count(coarse_s)
    assert genus_deficit == 2
    a = central_lift(coarse_a, degree, 3)
    b = central_lift(coarse_b, degree, 2)
    s = mul(a, inverse(b))
    assert orbit_count(a, b) == 1 and mul(a, a) == mul(b, b, b)
    assert count(mul(a, a)) == 18 and mul(b, b) == mul(s, b, s)
    n = len(a)
    s_cycles = cycles(s)
    labels = {i: j for j, seq in enumerate(s_cycles) for i in seq}
    i = next(i for i in range(n) if labels[i] != labels[b[i]])
    others = [
        seq[0] for j, seq in enumerate(s_cycles) if j not in (labels[i], labels[b[i]])
    ]
    assert others
    # The pin can have zero or nonzero deletion cost.
    for order in ([i, b[i], *others], [i, *others, b[i]]):
        w = cycle_on(n, order)
        clock = mul(inverse(w), s)
        assert count(clock) == 1 and prefix(s, clock)
        t = mul(inverse(b), w)
        marked = {i}
        q, omitted = first_return(t, set(range(n)) - marked)
        h = mul(b, t, inverse(q), inverse(b))
        assert prefix(h, w) and h[b[i]] == w[i]
        assert size(mul(b, inverse(s))) + size(mul(b, q)) == n - 2 + omitted
        rows = []
        for j in range(n):
            row = [0] * n
            row[b[j]] = 1
            if b[j] not in marked:
                row[j] += 1
                row[s[j]] -= 1
            rows.append(row)
        gauge = count(s) - 2  # The pin joins two different s cycles.
        assert n - rational_rank(rows) >= gauge + genus_deficit


if __name__ == "__main__":
    for degree in (1, 5):
        check(degree)
    print(
        "Verified both pin costs and positive rational nullity on cyclic central lifts."
    )
