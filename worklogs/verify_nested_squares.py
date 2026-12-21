"""Test the four-block lift and compare the reduced relators as free words."""

from itertools import permutations

from verify_paired_orbits import free, reverse
from verify_positive_sequence import check
from verify_residue_complements import clock, inv, mul, prefix


def verify(a, p, d):
    size = len(a)
    t = clock(size)
    c = mul(d, a)
    b = inv(mul(c, c, c))
    assert not a[0] and prefix(p, d) and prefix(d, t)
    assert mul(p, a, a) == mul(c, c, t)
    pi = (0, 3, 1, 2)
    base = (pi, mul((1, 0, 2, 3), pi), mul(clock(4), pi), mul(clock(4), pi))
    first = (a, mul(p, a), c, c)

    def name(i, j):
        return (4 * (j - (i > 0)) + i) % (4 * size)

    raw = [None] * (4 * size)
    for i in range(4):
        for j in range(size):
            raw[name(i, j)] = (i, j)
    seq = tuple(
        tuple(name(rot[i], (v, b, c, c)[i][j]) for i, j in raw)
        for rot, v in zip(base, first, strict=True)
    )
    paths = check(seq)
    assert [tuple(raw[q[name(0, j)]][1] for j in range(size)) for q in seq] == list(
        first
    )

    def letter(i):
        return (i + 1,)

    def subst(i, j):
        if i != 1:
            return letter(j)
        k = b[j]
        return reverse(letter(k) + letter(c[k]) + letter(c[c[k]]))

    for row, slots in paths.items():
        i, j = raw[row]
        word = free(*(subst(*raw[q]) for q in slots))
        if not row:
            assert word == letter(0)
        elif i:
            assert not word
        else:
            expected = free(
                letter(j), letter(a[j]), reverse(letter(t[j]) + letter(c[t[j]]))
            )
            assert word == expected
    return p != d and d != t and p != tuple(range(size))


def main():
    mixed = False
    for size in range(1, 6):
        t = clock(size)
        prefs = [p for p in permutations(range(size)) if prefix(p, t)]
        for rest in permutations(range(1, size)):
            a = (0,) + rest
            for d in prefs:
                c = mul(d, a)
                p = mul(c, c, t, inv(mul(a, a)))
                if prefix(p, d):
                    mixed |= verify(a, p, d)
    assert mixed
    for size in (7, 16, 35):
        t = clock(size)
        verify(tuple(-j % size for j in range(size)), t, t)
    print(
        "Verified the two nested prefixes, four sections, missing row and free words."
    )


if __name__ == "__main__":
    main()
