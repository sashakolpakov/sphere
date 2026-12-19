"""Two independent choices per site with a common coefficient epimorphism."""

from itertools import product

from verify_four_return_descent import verify
from verify_two_block_return_endomorphism import (
    cycles,
    eliminate,
    inv,
    mul,
    perm,
    two_blocks,
)


def check(bits):
    m = len(bits)
    assert m % 2 == 1
    r = 3 * m + 2
    q = 8 * m + 2
    d_edges, y_edges, b_edges = [], [], []
    for i, bit in enumerate(bits):
        u, w, h = range(3 * i, 3 * i + 3)
        p, b, x, y, z = range(r + 5 * i, r + 5 * i + 5)
        d_edges.extend(((p, b), (x, y, z)))
        y_edges.extend(((h, b), (p, y)))
        b_edges.extend(((u, x), (w, p)) if bit else ((w, z), (b, x)))
    c = perm(q, tuple(range(r)))
    d = perm(q, *d_edges)
    z = mul(c, d)
    y = perm(q, *y_edges)
    b = perm(q, *b_edges)
    ident = perm(q)
    assert mul(*([z] * 6)) == mul(*([c] * 6))
    assert cycles(z) == 1 + 2 * m and cycles(mul(y, z)) == 1
    assert cycles(y) + cycles(z) + 1 == q + 2 and (q - cycles(z)) % 2 == 1
    e = mul(y, d, d, d, y)
    g = mul(c, c, c, c, c, d)
    f = mul(g, e, inv(g))
    comm = mul(e, f, e, f)
    assert sum(i != j for i, j in enumerate(comm)) == 3
    assert sum(comm[i] != i for i in range(r)) == 1
    k = mul(b, z)
    assert mul(k, b, inv(k)) == y
    s = two_blocks(ident, inv(z), True)
    target = two_blocks(ident, y)
    v = two_blocks(ident, b)
    a = mul(v, inv(s))
    assert mul(a, a, v, inv(a), inv(a)) == target
    if m <= 3:
        assert verify(target, s, a) == (0, 0, 0)
    # Verify the two successive local eliminations using only the directed
    # rows g[j] g[ZBj] = g[Zj], without reading the initial bit choices.
    killed = {i for i in range(q) if b[i] == i}
    for _ in range(2):
        kill = {i for i in range(q) if z[b[i]] in killed and z[i] in killed}
        killed |= kill | {b[i] for i in kill}
    assert len(killed) == q
    if m <= 5:
        eliminate([[i + 1, k[i] + 1, -z[i] - 1] for i in range(q)], q)
    return (s, target), v


if __name__ == "__main__":
    for m in (1, 3, 5, 7):
        fixed = set()
        images = set()
        for bits in product((0, 1), repeat=m):
            coeff, v = check(bits)
            fixed.add(coeff)
            images.add(v)
        assert len(fixed) == 1 and len(images) == 2**m
        print(
            f"{m} bits on {16 * m + 4} names give {len(images)} distinct involutions"
        )
    check(tuple(i % 2 for i in range(101)))
