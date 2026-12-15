"""Trace every join and both shore maps in the extensive-genus construction."""

from itertools import product
from math import isqrt


R = (1, 0, 3, 2, 5, 4)
V = (0, 2, 1, 4, 3, 5)
OPTIONS = ((2, 1, 5, 4, 3, 0), (2, 3, 4, 1, 5, 0))


def unit(i, bit):
    t = OPTIONS[bit]
    rows = (R, tuple(t[j] for j in V), range(6), t)
    return [{6*i + x: 6*i + y for x, y in enumerate(row)} for row in rows]


def join(left, right, white, black):
    result = []
    for row, incoming in zip(left, right):
        removed = next(x for x, y in row.items() if y == white)
        whole = row | incoming
        whole[removed] = whole.pop(black)
        result.append(whole)
    return result


def insert_melon(rows, colour, black, new):
    for i, row in enumerate(rows):
        if i == colour:
            row[black], row[new] = new, row[black]
        else:
            row[new] = new


def reverse(row):
    return {y: x for x, y in row.items()}


def compose(a, b):
    return {x: a[y] for x, y in b.items()}


def cycle_lengths(row):
    unseen = set(row)
    lengths = []
    while unseen:
        x = next(iter(unseen))
        length = 0
        while x in unseen:
            unseen.remove(x)
            length += 1
            x = row[x]
        lengths.append(length)
    return lengths


def check(bits):
    l = len(bits)
    rows = unit(0, bits[0])
    for j in range(1, l):
        rows = join(rows, unit(j, bits[j]), 6*(j-1)+2, 6*j)
    q = len(rows[0])
    assert q == 5*l+1
    p = next(n for n in range(q+4, 2*(q+3)) if all(n % i for i in range(2, isqrt(n)+1)))
    for i in range(3):
        insert_melon(rows, 0, 4, 6*l+i)
    for i in range(p-q-3):
        insert_melon(rows, 3, 0, 6*l+3+i)
    f0, f1, f2, f3 = rows
    pairs = [(compose(reverse(f2), f0), compose(reverse(f3), f1)),
             (compose(f0, reverse(f2)), compose(f1, reverse(f3)))]
    for r, v in pairs:
        r_lengths = cycle_lengths(r)
        assert r_lengths.count(5) == 1 and set(r_lengths) <= {1, 2, 3, 5}
        assert (p-len(r_lengths)) % 2 == 1
        assert len(r_lengths)+len(cycle_lengths(v)) == p+1
        assert cycle_lengths(compose(r, reverse(v))) == [p]
    for partners in (((2, 3), (0, 1)), ((2, 1), (0, 3))):
        total = sum(len(cycle_lengths(compose(rows[b], reverse(rows[a])))) for a, b in partners)
        assert p+1-total == 2*l
    for j, bit in enumerate(bits):
        target = {f3[6*j+i]-6*j for i in (1, 2)}
        assert target == ({1, 5}, {3, 4})[bit]
    return pairs


if __name__ == "__main__":
    for length in (2, 4, 6):
        expected = check([0]*length)
        for bits in product(range(2), repeat=length):
            assert check(bits) == expected
        print(f"Verified all {2**length} sphere registrations at word length {length}.")
