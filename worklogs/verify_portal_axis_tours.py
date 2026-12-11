"""Price independent active powers by a shortest tour of free-group axes."""

from itertools import permutations, product

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_stable_portal_word_shuffles import make_words, price
from verify_two_face_portal_word_certificates import compile_certificate


def power(word, exponent):
    step = word if exponent >= 0 else inverse(word)
    return multiply(*(step for _ in range(abs(exponent))))


def cyclic_parts(word):
    cut = 0
    while 2 * cut < len(word) and word[cut] == -word[-1 - cut]:
        cut += 1
    return word[:cut], word[cut : len(word) - cut]


def distance(a, b):
    return len(multiply(a, inverse(b)))


def gate(point, factor):
    tail, _ = cyclic_parts(multiply(point, factor, inverse(point)))
    return multiply(inverse(tail), point)


def signed_word(start, factors, exponents):
    return multiply(
        start, *(power(c, k) for c, k in zip(factors, exponents, strict=True))
    )


def axis_tour(active, suffix, total):
    start = inverse(total)
    factors = [multiply(inverse(q), a, q) for a, q in zip(active, suffix, strict=True)]
    assert multiply(*factors) == total
    entries = []
    near = start
    tour = 0
    for c in factors:
        following = gate(near, c)
        tour += distance(near, following)
        entries.append(following)
        near = following
    tour += len(near)
    parts = [cyclic_parts(a) for a in active]
    periods = [len(u) for _, u in parts]
    unit = all(len(a) == 1 for a in active)
    signs = []
    rounded = []
    for i, (a, c, q, p) in enumerate(
        zip(active, factors, suffix, entries, strict=True)
    ):
        t, _ = parts[i]
        period = periods[i]
        last = entries[i + 1] if i + 1 < len(entries) else ()
        leave = gate(last, c)
        adjacent = []
        if i:
            adjacent.append(periods[i - 1] + period)
        if i + 1 < len(entries):
            adjacent.append(period + periods[i + 1])
        k = 1 if unit else 1 + sum(adjacent) // period
        signs.append(
            max((k, -k), key=lambda s: len(multiply(p, power(c, s), inverse(leave))))
        )
        # The orbit's axis points with the original cyclic phase are
        # t^-1 q c^j. Their distances along the axis are multiples of period.
        axis_base = multiply(inverse(t), q)
        offset = distance(p, axis_base) // period
        nearby = {offset, -offset, offset + 1, -offset - 1}
        j = min(nearby, key=lambda n: distance(p, multiply(axis_base, power(c, n))))
        candidate = multiply(power(a, j), q)
        assert multiply(candidate, c, inverse(candidate)) == a
        assert 2 * distance(candidate, p) <= len(a)
        rounded.append(candidate)
    witness = len(signed_word(start, factors, signs))
    assert witness >= tour
    assert sum(abs(k) * l for k, l in zip(signs, periods, strict=True)) <= 5 * sum(
        periods
    )
    if unit:
        assert witness == tour + len(active)
    words = make_words(active, rounded)
    words[0] = multiply(start, inverse(rounded[0]))
    assert price(words) <= tour + 3 * sum(map(len, active))
    return tour, witness, words, factors


def check(order):
    active = [(i,) for i in range(1, len(order) + 1)]
    remaining = list(order)
    suffix = []
    for (i,) in active:
        pos = remaining.index(i)
        suffix.append(multiply((i, i), inverse(remaining[:pos])))
        remaining.pop(pos)
    total = multiply(*(active[i - 1] for i in order))
    original = make_words(active, suffix)
    original[0] = multiply(inverse(total), inverse(suffix[0]))
    travel, witness, words, factors = axis_tour(active, suffix, total)
    assert price(words) <= price(original)
    assert price(words) == 2 * len(order) + travel
    assert (
        max(
            len(signed_word(inverse(total), factors, bits))
            for bits in product((-1, 1), repeat=len(order))
        )
        == witness
    )
    compile_certificate(order, words)

    # This triangular change gives unequal cyclic lengths and nontrivial
    # conjugating tails. All active words still form a free basis.
    images = {1: (1,)}
    for i in range(2, len(order) + 1):
        images[i] = multiply((1,), (i,), (i - 1,) * i, (-1,))
    other_active = [evaluate(a, images) for a in active]
    other_suffix = [evaluate(q, images) for q in suffix]
    _, _, changed, _ = axis_tour(other_active, other_suffix, evaluate(total, images))
    compile_certificate(order, changed)


if __name__ == "__main__":
    count = 0
    for rank in range(1, 6):
        for order in permutations(range(1, rank + 1)):
            check(order)
            count += 1
    print(
        f"{count} orders, all unit-basis signs, and {2 * count} compiled sphere certificates checked"
    )
