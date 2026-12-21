"""Quotient lifts with nonnilpotent block stabilizers and the modular exception."""

from collections import Counter
from itertools import product

from verify_cubic_extension_cube import orbits
from verify_residue_complements import cycles, inv, mul
from verify_vector_twisted_roots import rank, square

counts = Counter()


def arrow(blocks, p, base, lin, off):
    return tuple(
        p * base[i] + (lin[i] * x + off[i]) % p for i in range(blocks) for x in range(p)
    )


def det(a):
    a = [list(r) for r in a]
    n = len(a)
    sign = last = 1
    for i in range(n):
        r = next((j for j in range(i, n) if a[j][i]), None)
        if r is None:
            return 0
        if i != r:
            a[i], a[r] = a[r], a[i]
            sign = -sign
        for j in range(i + 1, n):
            for l in range(i + 1, n):
                z = a[j][l] * a[i][i] - a[j][i] * a[i][l]
                assert z % last == 0
                a[j][l] = z // last
        last = a[i][i]
    return sign * last


def native(q, z):
    return [
        [int(i == j) + int(q[i] == j) - int(z[i] == j) for j in range(len(q))]
        for i in range(len(q))
    ]


def shift(g, p, vector):
    blocks = len(g) // p
    y = arrow(blocks, p, range(blocks), [1] * blocks, vector)
    conjugate = mul(inv(g), y, g)
    # The subquotient sends e_v - e_u to v-u in that block.
    w = [0] * blocks
    inverse = inv(g)
    for i, j in enumerate(vector):
        a, b = inverse[i * p], inverse[i * p + j]
        assert a // p == b // p
        w[a // p] = (b - a) % p
    assert arrow(blocks, p, range(blocks), [1] * blocks, w) == conjugate
    return w


def prime_test(b, p):
    base = tuple((i + 1) % b for i in range(b))
    unit = (1,) * b
    q = arrow(b, p, base, unit, [0] * (b - 1) + [1])
    z = arrow(b, p, range(b), [-1] + [1] * (b - 1), [0] * b)
    y = mul(q, q, inv(z), inv(q))
    assert square(q, y, z) and len(list(orbits(y, z))) == 1
    assert sum(len(cycles(g)) for g in (y, z, mul(inv(y), z))) == len(y) + 2
    assert abs(det(native(q, z))) == 1 and rank(q, z, p) == b * p
    assert mul(z, *([q] * b)) != mul(*([q] * b), z)
    # On the fixed block, z is a reflection and q^b is a translation.
    for v in product(range(p), repeat=b):
        a = shift(q, p, v)
        c = shift(z, p, v)
        assert all((a[i] + v[i] - c[i]) % p == 0 for i in range(b)) == (not any(v))
        counts["translation tests"] += 1
    seen = []
    for slopes in product(range(1, p), repeat=b):
        for offsets in product(range(p), repeat=b):
            k = arrow(b, p, base, slopes, offsets)
            if square(k, y, z):
                seen.append(k)
            counts["affine arrows tested"] += 1
    assert seen == [q]


def block_lift_test():
    # A regular nonabelian nilpotent action of order eight.
    el = list(product(range(4), range(2)))

    def left(h):
        a, s = h
        return tuple(el.index(((a + (-1) ** s * x) % 4, s ^ t)) for x, t in el)

    group = [left(h) for h in el]
    a, b = left((1, 0)), left((0, 1))
    assert mul(a, b) != mul(b, a) and mul(b, a, b) == inv(a)

    def lift(base, blocks):
        return tuple(8 * base[i] + t for i, g in enumerate(blocks) for t in g)

    q = lift((1, 2, 0), (a, b, a))
    z = lift((0, 1, 2), (b, group[0], group[0]))
    y = mul(q, q, inv(z), inv(q))
    assert abs(det(native(q, z))) == 1
    for blocks in product(group, repeat=3):
        r = lift((0, 1, 2), blocks)
        assert square(mul(q, r), y, z) == (r == tuple(range(24)))
        counts["dihedral differences tested"] += 1


def singular():
    q = (0, 1, 2)
    y = z = (1, 0, 2)
    k = (1, 2, 0)
    assert square(q, y, z) and square(k, y, z)
    assert rank(q, z, 3) == 2 and det(native(q, z)) == 3
    assert mul(z, k, z) == inv(k)


def solvable_difference():
    q = (1, 0, 3, 2)
    k = (0, 2, 3, 1)
    y = (1, 2, 3, 0)
    z = (2, 1, 0, 3)
    assert square(q, y, z) and square(k, y, z)
    assert abs(det(native(q, z))) == 1 and abs(det(native(k, z))) == 2
    assert sum(len(cycles(g)) for g in (y, z, mul(inv(y), z))) == 6
    pi = mul(inv(q), k)
    assert sorted(map(len, cycles(pi))) == [1, 3]
    group = {tuple(range(4))}
    while True:
        new = {mul(u, v) for u in group for v in (q, k, z)} - group
        if not new:
            break
        group.update(new)
    assert len(group) == 24
    assert len({mul(inv(u), pi, u) for u in group}) == 8


if __name__ == "__main__":
    solvable_difference()
    for b, p in [(3, 3), (4, 3), (2, 5), (3, 5), (2, 7)]:
        prime_test(b, p)
    block_lift_test()
    singular()
    print(dict(counts))
