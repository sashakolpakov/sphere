"""Compile coupled certificates for arbitrary stable shuffles in a free product."""

from itertools import combinations, permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_two_face_portal_word_certificates import (
    compile_certificate,
    dynamic_certificate,
)


def make_words(active, suffix):
    out = {2 * i - 1: a for i, a in enumerate(active, 1)}
    out.update(
        {
            2 * i: multiply(q, inverse(r))
            for i, (q, r) in enumerate(zip(suffix, [*suffix[1:], ()]), 1)
        }
    )
    return out


def child(order, offset, twist=False):
    words = dynamic_certificate(order)
    standard = {i: (i + offset,) for i in order}
    active = [evaluate(words[2 * i - 1], standard) for i in range(1, len(order) + 1)]
    suffix = [
        multiply(*(evaluate(words[2 * j], standard) for j in range(i, len(order) + 1)))
        for i in range(1, len(order) + 1)
    ]
    outer_product = multiply(*(active[i - 1] for i in order))
    if twist:
        suffix = [multiply(q, outer_product) for q in suffix]
    data = make_words(active, suffix)
    data[0] = multiply(inverse(outer_product), inverse(suffix[0]))
    return active, suffix, data


def price(words):
    return sum((1 + b % 2) * len(word) for b, word in words.items())


def check(low_order, high_order, order, pivot, twist):
    m = len(low_order)
    la, lq, low = child(low_order, 0, twist)
    ha, hq, high = child(high_order, m, twist)
    prefix = ()
    before = {}
    for x in order:
        if x <= m:
            before[x] = prefix
        else:
            prefix = multiply(inverse(ha[x - m - 1]), prefix)
    shifted = {i: multiply(p, inverse(pivot)) for i, p in before.items()}
    left = multiply(prefix, inverse(pivot))
    right = multiply(hq[0], inverse(pivot))
    active = [
        multiply(shifted[i], la[i - 1], inverse(shifted[i])) for i in range(1, m + 1)
    ] + ha
    suffix = [multiply(shifted[i], lq[i - 1], pivot) for i in range(1, m + 1)] + hq
    mixed = make_words(active, suffix)
    full = multiply(*(active[j - 1] for j in order))
    mixed[0] = multiply(inverse(full), inverse(suffix[0]))
    assert mixed[0] == multiply(left, low[0], inverse(shifted[1]))
    for i in range(1, m):
        assert mixed[2 * i] == multiply(shifted[i], low[2 * i], inverse(shifted[i + 1]))
    assert mixed[2 * m] == multiply(shifted[m], low[2 * m], inverse(right))
    assert all(mixed[2 * m + b] == w for b, w in high.items() if b)
    delta = len(left) + len(right) - len(high[0])
    assert delta >= 0 and delta % 2 == 0
    assert (
        price(mixed)
        <= price(low) + price(high) + 6 * sum(map(len, shifted.values())) + delta
    )
    high_prefix = low_prefix = observed = ()
    for x in order:
        if x <= m:
            low_prefix = multiply(inverse(la[x - 1]), low_prefix)
        else:
            high_prefix = multiply(inverse(ha[x - m - 1]), high_prefix)
        observed = multiply(inverse(active[x - 1]), observed)
        assert observed == multiply(high_prefix, inverse(pivot), low_prefix, pivot)
    compile_certificate(order, mixed)


def check_singleton_potential():
    outer = (3, 4, 1, 2)
    base_size = len(outer)
    words = dynamic_certificate(outer)
    initial_price, initial_length = price(words), len(words[0])
    accumulated = 0
    gaps = (3, 0, 4, 2, 8, 1, 6, 7)
    for step, gap in enumerate(gaps, 1):
        active = [words[2 * i - 1] for i in outer]
        whole = inverse(multiply(*active))
        pivot = inverse(multiply(*active[:gap]))
        base = multiply(*(words[2 * i] for i in range(1, len(outer) + 1)))
        length = len(multiply(whole, inverse(base)))
        assert length == len(words[0])
        charge = len(multiply(pivot, inverse(base)))
        if step > 1:
            previous = outer.index(1)
            assert inverse(multiply(*active[:previous])) == base
            young_crossed = sum(i < step for i in outer[min(gap, previous):max(gap, previous)])
            assert charge >= young_crossed
        symbol = (base_size + step,)
        enlarged = {b + 2: w for b, w in words.items() if b}
        enlarged[0] = multiply(whole, inverse(pivot), inverse(symbol))
        enlarged[1] = symbol
        enlarged[2] = multiply(pivot, inverse(base))
        outer = tuple(i + 1 for i in outer[:gap]) + (1,) + tuple(i + 1 for i in outer[gap:])
        new_length = len(enlarged[0])
        assert new_length == len(multiply(whole, inverse(pivot))) + 1
        assert price(enlarged) - price(words) == 2 + new_length - length + charge
        accumulated += charge
        assert price(enlarged) == initial_price + 2 * step + new_length - initial_length + accumulated
        compile_certificate(outer, enlarged)
        words = enlarged
    return len(gaps)


def main():
    tested = 0
    for n in range(2, 6):
        for m in range(1, n):
            for low in permutations(range(1, m + 1)):
                for high in permutations(range(1, n - m + 1)):
                    for low_slots in combinations(range(n), m):
                        l, r = iter(low), iter(high)
                        order = tuple(
                            next(l) if p in low_slots else m + next(r) for p in range(n)
                        )
                        for pivot, twist in (((), False), ((m + 1,), True)):
                            check(low, high, order, pivot, twist)
                            tested += 1
    steps = check_singleton_potential()
    print(f"{tested} shuffled certificates, {steps} further singleton potential and red-group checks")


if __name__ == "__main__":
    main()
