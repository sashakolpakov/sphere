"""Check the two opposite full cycles in the four-colour mother, in path order."""

from random import Random

from verify_positive_rotation_padding import pad, prefix, transversal
from verify_three_phase_planar_interpolations import (
    binary_nullity,
    cycles,
    inverse,
    product,
    schreier,
    tietze_trivial,
)


def bank_swap(s):
    n = len(s)
    return tuple(n + j for j in s) + inverse(s)


def rows(p, k, u):
    n = len(p)
    s = product(inverse(k), u)
    a = p + tuple(n + x for x in u)
    return (
        a,
        tuple(range(2 * n)),
        bank_swap(s),
        product(bank_swap(tuple(range(n))), a),
    )


def cross(a, i, j):
    return product(a[i], inverse(a[j]))


def recover(a, root):
    h = cross(a, 0, 1)
    q = cross(a, 2, 3)
    r = cross(a, 0, 3)
    d = len(r) // 2
    assert [len(c) for c in cycles(h)].count(d) == 1
    red = [root]
    for _ in range(d - 1):
        red.append(h[red[-1]])
    assert h[red[-1]] == root and len(set(red)) == d
    blue = [r[x] for x in red]
    assert not set(blue) & set(red)

    def read(f, bank):
        return tuple(bank.index(f[x]) for x in bank)

    return read(h, red), inverse(read(q, red)), read(h, blue), read(q, blue)


def examine(p, u, v, seed, passes):
    d = len(p)
    k = product(u, v, p)
    assert len(cycles(k)) == len(cycles(p)) == 1
    assert len(cycles(u)) == len(cycles(v)) > 1
    assert prefix(u, inverse(p))
    assert prefix(u, product(k, inverse(p), inverse(k)))
    assert v == product(inverse(u), k, inverse(p))
    a = rows(p, k, u)
    for i, j, k0 in [(0, 1, 2), (1, 2, 3), (2, 3, 0), (3, 0, 1)]:
        assert (
            sum(len(cycles(cross(a, l, m))) for l, m in [(i, j), (j, k0), (k0, i)])
            == 2 * d + 2
        )
    # Literal positive cyclic relators from colour 23 after setting red to 1.
    name = {i: j + 1 for j, orbit in enumerate(cycles(u)) for i in orbit}
    expected = [[name[i] for i in orbit] for orbit in cycles(v)]
    actual = []
    for orbit in cycles(cross(a, 2, 3)):
        if orbit[0] >= d:
            assert all(a[2][i] < d for i in orbit)
            actual.append([name[i - d] for i in orbit])
    assert actual == expected
    # Independently read the three Schreier generators obtained by contracting
    # the identity matching and attach all six first-return families.
    g, rels = schreier([a[0], a[2], a[3]], [[1], [2], [3], [1, -2], [2, -3], [1, -3]])
    assert binary_nullity(g, rels) == binary_nullity(len(cycles(u)), expected)
    if passes:
        tietze_trivial(len(cycles(u)), expected)
        tietze_trivial(g, rels)
    else:
        assert binary_nullity(g, rels) > 0
    # Change both shore labellings independently.
    rng = Random(seed)
    b, w = [rng.sample(range(2 * d), 2 * d) for _ in range(2)]
    renamed = [product(inverse(b), f, w) for f in a]
    base = next(c for c in cycles(p) if 0 in c)
    z = base.index(0)
    base = base[z:] + base[:z]
    assert recover(renamed, b[0]) == tuple(
        product(base, f, inverse(base)) for f in [p, k, u, v]
    )


if __name__ == "__main__":
    for i, (u, v, passed) in enumerate(
        [
            ((0, 3, 1, 2), (1, 2, 0, 3), True),
            ((0,), (0,), True),
            ((1, 0), (1, 0), False),
            ((1, 2, 3, 0), (1, 2, 3, 0), False),
        ]
    ):
        u1, v1, p = pad(u, v, transversal(u, v))
        examine(p, u1, v1, 491 + i, passed)
    print(
        "Verified common full-cycle padding, all six returns, both outcomes and unmarked decoding."
    )
