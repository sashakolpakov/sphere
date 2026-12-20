"""Exact block, sign and transport checks for the twelve-block modular mother."""

from random import Random

from verify_modular_edge_phases import count_components, rank, rotation
from verify_residue_complements import cycles, inv, mul

Z0 = tuple(rotation(i, 1) for i in range(12))
B0 = (3, 6, 9, 0, 7, 11, 1, 4, 10, 2, 8, 5)
Y0 = mul(B0, Z0, B0, inv(Z0), B0)
TRIPLE = (2, 6, 10)


def signed_kernel(a, negative):
    generators = ((a, negative), (Z0, ()))
    one = tuple(range(12))
    signs = {one: 0}
    queue = [one]
    rows = []
    for p in queue:
        for h, odd in generators:
            q = mul(h, p)
            bits = signs[p] ^ sum(1 << i for i, j in enumerate(p) if j in odd)
            if q not in signs:
                queue.append(q)
                signs[q] = bits
            diff = signs[q] ^ bits
            rows.append([i + 1 for i in range(12) if (diff >> i) & 1])
    assert rank(rows) == 9
    return set(queue)


def blocks():
    assert Y0 == (2, 5, 0, 8, 9, 1, 7, 6, 3, 4, 11, 10)
    t = signed_kernel(B0, (0, 3, 5, 11, 8, 10))
    assert len(t) == 324 and t == signed_kernel(Y0, (6, 7))
    assert {tuple(sorted(p[i] for i in TRIPLE)) for p in t} == {
        (0, 7, 11),
        (1, 8, 9),
        TRIPLE,
        (3, 4, 5),
    }
    stab = [p for p in t if p[2] == 2]
    assert {p[0] for p in stab} == set(range(12)) - set(TRIPLE)
    assert all(p[i] == i for i in TRIPLE for p in stab)
    c = cycles(mul(Y0, Z0))
    assert c == ((0, 5, 8, 7, 3, 9, 11, 4, 1), (2,), (6,), (10,))
    assert [[Z0[i] for i in v if Z0[i] in (6, 7, 10, 11)] for v in c] == [
        [6, 10],
        [],
        [7],
        [11],
    ]


def transports():
    letters = {}
    for k, i in enumerate(j for j in range(12) if j < B0[j]):
        letters[i] = k + 1
        letters[B0[i]] = -k - 1
    rows = []
    for i, j in enumerate(Y0):
        if i > j:
            continue
        row = []
        for turn in (None, inv(Z0), Z0):
            if turn:
                i = turn[i]
            row.append(letters[i])
            i = B0[i]
        assert i == j
        rows.append(tuple(reversed(row)))
    assert rows == [
        (-3, 5, 1),
        (-5, 6, 2),
        (-6, 3, -1),
        (3, -2, 4),
        (4, 1, -2),
        (5, -4, -6),
    ]
    # F,C are free. Check all six equations before imposing their images.
    val = {1: (-1, 2), 2: (), 3: (2,), 4: (-2,), 5: (1,), 6: (1,)}
    val.update({-i: tuple(-t for t in reversed(w)) for i, w in val.items()})

    def evaluate(row):
        q = []
        for v in row:
            for i in val[v]:
                if q and q[-1] == -i:
                    q.pop()
                else:
                    q.append(i)
        return tuple(q)

    assert list(map(evaluate, rows)) == [(), (), (), (), (-2, -1, 2), (1, 2, -1)]


def lift(f, c):
    n = len(f)
    one = tuple(range(n))
    y = mul(f, c, inv(f))
    z = mul(inv(c), f, c)
    k = mul(f, c)
    assert mul(k, k) == mul(y, k, z) and f == mul(inv(y), k)

    def build(p, values):
        assert len(values) == 6
        table = {}
        for i, v in zip([i for i, t in enumerate(p) if i < t], values, strict=True):
            table[i] = v
            table[p[i]] = inv(v)
        return tuple(n * j + s for i, j in enumerate(p) for s in table[i])

    B = build(B0, [mul(inv(f), c), one, c, inv(c), f, f])
    Y = build(Y0, [one] * 4 + [inv(z), y])
    Z = tuple(n * j + s for j in Z0 for s in one)
    assert mul(B, Z, B, inv(Z), B) == Y
    assert count_components(Y, Z) == count_components(y, z)
    w = mul(B, Z, B, Z, B, inv(Z))
    assert len(cycles(w)) == n + sum(len(cycles(g)) for g in (y, z, mul(inv(y), z)))


if __name__ == "__main__":
    blocks()
    transports()
    rng = Random(1012)
    for n in range(1, 21):
        for _ in range(8):
            lift(*(tuple(rng.sample(range(n), n)) for _ in range(2)))
    print(
        "Block group of order 324, both sign kernels of rank nine, free equations and 160 fibre actions verified."
    )
