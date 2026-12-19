"""Verify the local rank witness and the incidence transfer in the cubic mother."""

from itertools import product
from random import Random

from verify_complementary_clock_factorials import rank
from verify_four_copy_cubic_clock import binary_inverse
from verify_perfect_cubic_clock import (
    combine,
    construct,
    cycles,
    flag_matchings,
    inverse,
    join,
    regina,
    replace,
)


def complete_bipartite():
    # Four fundamental circuits using the last row and column as reference.
    flows = [
        (1 << (3 * i + j)) | (1 << (3 * i + 2)) | (1 << (6 + j)) | (1 << 8)
        for i, j in product(range(2), repeat=2)
    ]
    stars = [[3 * i + j for j in range(3)] for i in range(3)]
    stars += [[3 * i + j for i in range(3)] for j in range(3)]
    for bits in product(range(2), repeat=6):
        orders = [list(reversed(s)) if flag else s for s, flag in zip(stars, bits)]

        def phi(x, y, orders=orders):
            total = (x & y).bit_count()
            for row in orders:
                for j, b in enumerate(row):
                    for a in row[:j]:
                        total += (x >> a) & (y >> b) & 1
            return total % 2

        rows = [sum(phi(x, y) << j for j, y in enumerate(flows)) for x in flows]
        assert rank(rows) in (2, 4)
        a, b, c, d = flows
        assert phi(a, d) ^ phi(b, c) == 1


def check(m, l, passing=False):
    f = combine(l, m)
    z = combine(m, l)
    w = combine(l, m, inverse(l), z)
    il = inverse(l)
    ff = combine(l, f, il)
    assert combine(ff, m) == combine(l, w, il)
    faces = cycles(f)
    owner = {i: d for d, c in enumerate(faces) for i in c}
    pairs = [(i, j) for i, j in enumerate(m) if i < j]
    slot = {s: r for r, pair in enumerate(pairs) for s in pair}
    first = [(1 << owner[i]) ^ (1 << owner[j]) for i, j in pairs]
    second = [(1 << owner[il[i]]) ^ (1 << owner[il[j]]) for i, j in pairs]

    def boundary(i):
        # Coordinates of the integral incidence vector, packed in base seven.
        return 7 ** owner[i] - 7 ** owner[m[i]]

    cols = []
    for r, (i, j) in enumerate(pairs):
        a, b = slot[il[i]], slot[il[j]]
        assert first[r] ^ first[a] ^ first[b] == second[r]
        assert (
            boundary(i) + boundary(il[i]) - boundary(il[j])
            == 7 ** owner[il[i]] - 7 ** owner[il[j]]
        )
        cols.append((1 << r) ^ (1 << a) ^ (1 << b))
    if passing:
        assert len(faces) + len(cycles(w)) == len(pairs) + 2
        assert rank(second) == len(faces) - 1
        inv = binary_inverse(cols)
        for i, bits in enumerate(inv):
            incidence = 0
            while bits:
                bit = bits & -bits
                incidence ^= second[bit.bit_length() - 1]
                bits ^= bit
            assert incidence == first[i]


def main():
    complete_bipartite()
    rng = Random(9576)
    for n in range(2, 64, 2):
        order = rng.sample(range(n), n)
        m = [0] * n
        for i, j in zip(order[::2], order[1::2]):
            m[i], m[j] = j, i
        check(tuple(m), tuple(range(1, n)) + (0,))
    rows = flag_matchings(regina.Example3.threeSphere())
    rows = (tuple(range(len(rows[0]))), *rows)
    m, y, z, _, _ = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
    check(*replace(*join(m, y, z)), passing=True)
    print("Verified the six-vertex obstruction and both incidence transfers.")


if __name__ == "__main__":
    main()
