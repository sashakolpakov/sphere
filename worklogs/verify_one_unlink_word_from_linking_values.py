"""Check the cyclic rank-two word reading for signed linking data."""

from itertools import permutations, product


def invert(word):
    return [-letter for letter in reversed(word)]


def reduced_cycle(word):
    reduced = []
    for letter in word:
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    lo, hi = 0, len(reduced)
    while lo < hi - 1 and reduced[lo] == -reduced[hi - 1]:
        lo += 1
        hi -= 1
    return reduced[lo:hi]


def write_word(values):
    word = []
    for value in values:
        word.append(2)
        x = 1 if value >= 0 else -1
        word.extend([x] * abs(value))
    return word


def read_multiset(word):
    cycle = reduced_cycle(word)
    if -2 in cycle:
        cycle = invert(cycle)
    assert 2 in cycle and -2 not in cycle
    start = cycle.index(2)
    values = []
    total = 0
    for letter in cycle[start + 1:] + cycle[:start + 1]:
        if letter == 2:
            values.append(abs(total))
            total = 0
        else:
            assert abs(letter) == 1
            total += letter
    return sorted(values)


def signed_checks():
    checked = 0
    for slots in range(1, 6):
        for values in product(range(-2, 3), repeat=slots):
            word = write_word(values)
            shift = len(word) // 2
            word = word[shift:] + word[:shift]
            for x_sign, z_sign in product((-1, 1), repeat=2):
                renamed = [letter * (x_sign if abs(letter) == 1 else z_sign)
                           for letter in word]
                conjugator = [1, 2, -1]
                conjugate = conjugator + renamed + invert(conjugator)
                expected = sorted(abs(value) for value in values)
                assert read_multiset(conjugate) == expected
                assert read_multiset(invert(conjugate)) == expected
                checked += 2
    return checked


def modular_runs(values):
    # Append R^value and L on the right, updating columns.
    a, b, c, d = 1, 0, 0, 1
    for value in values:
        b += value * a
        d += value * c
        a += b
        c += d
    assert a * d - b * c == 1
    reverse_runs = []
    run = 0
    while (a, b, c, d) != (1, 0, 0, 1):
        if a >= b and c >= d:
            if run:
                reverse_runs.append(run)
            run = 0
            a -= b
            c -= d
        else:
            assert b >= a and d >= c
            run += 1
            b -= a
            d -= c
    reverse_runs.append(run)
    return reverse_runs[::-1]


def partner_checks():
    count = 0
    for size in range(1, 8):
        for partners in permutations(range(1, size + 1)):
            values = [i + size * p for i, p in enumerate(partners, 1)]
            arbitrary_order = values[1::2] + values[::2]
            assert modular_runs(arbitrary_order) == arbitrary_order
            restored = [0] * size
            for value in read_multiset(write_word(arbitrary_order)):
                i = (value - 1) % size + 1
                restored[i - 1] = (value - i) // size
            assert tuple(restored) == partners
            count += 1
    return count


if __name__ == "__main__":
    print(f"{signed_checks():,} signed, reoriented cyclic word checks.")
    print(f"{partner_checks():,} full partner tuples through seven pairs.")
