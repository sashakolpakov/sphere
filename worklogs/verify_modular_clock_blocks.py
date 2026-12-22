"""Check the modular block restrictions and both regular steps."""

from random import Random

from verify_cross_cycle_label_exchanges import reduced_group
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, cyc, inv, mul, o


def check_action(b):
    n = len(b)
    identity = tuple(range(n))
    t = cyc(n, identity)
    z = mul(b, t)
    y = mul(t, b, inv(t))
    w = mul(t, t, t, z)
    assert mul(b, b) == mul(z, z, z) == identity
    assert mul(t, t) == mul(y, t, z)
    assert o(y, z) == 1
    assert c(b) + c(z) + c(w) == n + 2
    assert sorted(map(len, cycles(w))) == sorted(map(len, cycles(mul(y, z))))
    f, g = [sum(i == j for i, j in enumerate(p)) for p in (b, z)]
    assert (f, g) == {6: (0, 0), 9: (1, 0), 10: (0, 1), 1: (1, 1)}[n % 12]
    rows = [(i + 1, t[i] + 1, -z[i] - 1) for i in range(n)]
    assert reduced_group(n, rows) == ([], [])
    return b, z, w


def test_step(b, B):
    m, n = len(b), len(B)
    p = n // m
    assert p in (2, 3) and p * m == n
    cost = []
    for small, big in zip(check_action(b), check_action(B)):
        assert all(big[i] % m == small[i % m] for i in range(n))
        assert all(big[(i + m) % n] == (big[i] + m) % n for i in range(n))
        cost.append(p * c(small) - c(big))
    assert cost == ([1, 0, 1] if p == 2 else [0, 2, 2])
    assert sum(cost) == 2 * p - 2
    assert [
        s for s in range(n) if all((B[i] + s) % n == B[(i + s) % n] for i in range(n))
    ] == list(range(0, n, m))
    print("Parent, child, defects", m, n, cost)


def affine_checks():
    rng = Random(187)
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        for _ in range(40):
            a = rng.randrange(1, p)
            b = rng.randrange(p)
            poly = [rng.randrange(p) for _ in range(p - 1)]
            vals = [
                sum(x * pow(a * t + b, i, p) for i, x in enumerate(poly)) % p
                for t in range(p)
            ]
            # Extract coefficient of degree p-2 by summing t times the function.
            assert (
                -sum(i * v for i, v in enumerate(vals)) % p
                == pow(a, -1, p) * poly[-1] % p
            )
        costs = set()
        for a in range(1, p):
            for b in range(p):
                u = tuple((a * t + b) % p for t in range(p))
                if a == 1:
                    assert p - c(u) == (p - 1 if b else 0)
                else:
                    e = next(i for i in range(2, p) if pow(a, i, p) == 1)
                    assert (p - c(u)) * e == (e - 1) * (p - 1)
                costs.add(p - c(u))
        assert min(costs - {0}) * 2 >= p - 1
    for p in range(2, 25):
        for k in range(2, 11):
            assert (p ** (k - 1) < k + 1) == (p == k == 2)


if __name__ == "__main__":
    affine_checks()
    test_step(
        (0, 4, 6, 7, 1, 8, 2, 3, 5),
        (9, 4, 6, 7, 1, 8, 2, 3, 5, 0, 13, 15, 16, 10, 17, 11, 12, 14),
    )
    test_step(
        (1, 0, 5, 7, 8, 2, 9, 3, 4, 6),
        (
            21,
            10,
            5,
            7,
            8,
            2,
            9,
            3,
            4,
            6,
            1,
            20,
            15,
            17,
            18,
            12,
            19,
            13,
            14,
            16,
            11,
            0,
            25,
            27,
            28,
            22,
            29,
            23,
            24,
            26,
        ),
    )
