"""Compare mixed circuits, parity compression and the interlacement formula."""

from itertools import permutations, product

from verify_two_registered_cycle_doubles import compose, cycles, inverse


def successor(order):
    p = list(range(len(order)))
    for a, b in zip(order, order[1:] + order[:1]):
        p[a] = b
    return tuple(p)


def expanded(order, lengths):
    offsets = [0]
    for size in lengths:
        offsets.append(offsets[-1] + size)
    new_order = [v for i in order for v in range(offsets[i], offsets[i + 1])]
    return successor(list(range(offsets[-1]))), successor(new_order)


def subset_cycle(order, subset):
    rank = {x: i for i, x in enumerate(sorted(subset))}
    return successor([rank[x] for x in order if x in rank])


def alternating_circle(a, b):
    nxt = tuple(
        2 * a[i] + 1 if c == 0 else 2 * b[i] for i in range(len(a)) for c in (0, 1)
    )
    orbits = cycles(nxt)
    return list(orbits[0]) if len(orbits) == 1 else None


def chord_nullity(circle, even):
    pairs = [sorted((circle.index(2 * i), circle.index(2 * i + 1))) for i in even]
    basis = {}
    for a, b in pairs:
        row = 0
        for j, (c, d) in enumerate(pairs):
            if (a < c < b) != (a < d < b):
                row |= 1 << j
        while row:
            pivot = row.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    return len(even) - len(basis)


def main():
    total = one_face = 0
    for k in range(1, 8):
        red = list(range(k))
        a = successor(red)
        for tail in permutations(range(1, k)):
            green = [0, *tail]
            b = successor(green)
            minus = len(cycles(compose(a, inverse(b))))
            circle = alternating_circle(a, b)
            for bits in product(range(2), repeat=k):
                odd = [i for i, x in enumerate(bits) if x]
                if len(odd) % 2 != 1:
                    continue
                lengths = [2 + 2 * ((k + i) % 3) - x for i, x in enumerate(bits)]
                extended_a, extended_b = expanded(green, lengths)
                expected = len(
                    cycles(compose(subset_cycle(red, odd), subset_cycle(green, odd)))
                )
                assert len(cycles(compose(extended_a, extended_b))) == expected
                assert (
                    len(cycles(compose(extended_a, inverse(extended_b))))
                    == sum(lengths) - k + minus
                )
                if circle is not None:
                    assert (
                        1 + chord_nullity(circle, [i for i in red if i not in odd])
                        == expected
                    )
                    one_face += 1
                total += 1
    print(
        f"{total} inflation tests; {one_face} single-positive-face interlacement checks"
    )


if __name__ == "__main__":
    main()
