"""Check universal square costs using the original exponent matrix."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_bank_exchange import cycles
from verify_signed_dual_pair import rank
from verify_two_cube_orbit_counts import cost
from verify_two_hub_rotations import c, inv, mul, o, orbs


def forest(A, B, D, s):
    def indices(p):
        return {i: j for j, row in enumerate(cycles(p)) for i in row}

    left = indices(D)
    right = indices(s)
    labels = list(range(c(D) + c(s)))
    for row in cycles(A):
        if any(A[i] != B[i] for i in row):
            continue
        i = row[0]
        a, b = labels[left[i]], labels[c(D) + right[i]]
        assert a != b
        labels = [a if x == b else x for x in labels]


def test(D, z, stats):
    n = len(D)
    y = mul(D, D, inv(z), inv(D))
    d = c(mul(inv(y), z))
    if c(y) + c(z) + d != n + 2 or o(y, z) != 1:
        return
    s = mul(z, D)
    A = mul(D, D, D)
    B = mul(s, s)
    assert mul(B, inv(A)) == mul(z, inv(y))
    u, e = c(D), c(s)
    parts = orbs(A, B)
    q = len(parts)
    R = u + e - q - 1
    v = c(B) - e
    t = (c(A) - u) // 2
    assert cost(D, z, D, z) == d - u
    assert cost(D, s, A, B) == n - d - R
    rows = [
        [int(j == i) + int(j == D[i]) - int(j == z[i]) for j in range(n)]
        for i in range(n)
    ]
    reduced = [[-sum(rows[D[i]][j] for i in part) for j in range(n)] for part in parts]
    bits = []
    stats["actions"] += 1
    for prime, bound in [(2, u + v), (3, e + t)]:
        dim = rank(reduced, prime)
        assert dim <= min(u + e - 1, bound)
        ok = rank(rows, prime) == n
        bits.append(ok)
        if ok:
            assert q == dim and R >= 0
            forest(A, B, D, s)
    if not all(bits):
        stats["one field"] += int(any(bits))
        return
    stats["both"] += 1
    ell = n - d
    x, y = c(A) - q, c(B) - q
    assert x + y <= ell and 2 * t <= v + x and v <= t + y
    assert q <= 1 + 2 * t + v <= 1 + 4 * ell
    if ell == 0:
        assert D == mul(z, z) and c(A) == 1
    stats["second cheaper"] += int(n - d - R < d - u)
    stats["first cheaper"] += int(n - d - R > d - u)


def main():
    rng = Random(30475)
    stats = Counter()
    for n in range(1, 6):
        for D in permutations(range(n)):
            for z in permutations(range(n)):
                test(D, z, stats)
    for n in (6, 7, 8, 9, 13, 17):
        for _ in range(1800):
            D, z = (tuple(rng.sample(range(n), n)) for j in range(2))
            test(D, z, stats)
    print(stats)
    assert all(stats[k] for k in ("one field", "second cheaper", "first cheaper"))


if __name__ == "__main__":
    main()
