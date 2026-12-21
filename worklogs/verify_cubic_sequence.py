"""Verify length-three ranks and the tree with both types of joins."""

from itertools import permutations

from verify_residue_complements import clock, cycles, inv, length, mul, prefix
from verify_signed_dual_pair import count
from verify_simultaneous_forest import orbits


def rank5(rows, modulus=5):
    pivots = {}
    for r in rows:
        for k, x in enumerate(r):
            if x % modulus:
                if k in pivots:
                    r[:] = [
                        (a - x * b) % modulus for a, b in zip(r, pivots[k], strict=True)
                    ]
                else:
                    pivots[k] = [a * pow(x, -1, modulus) % modulus for a in r]
                    break
    return len(pivots)


def verify(g, pi, u, w):
    n = len(g)
    pcube = mul(pi, pi, pi)
    v = mul(u, pcube)
    d = mul(w, inv(u))
    delta = length(d)
    assert mul(w, pi, u, pi, pi) == g
    labels = orbits(u, pcube)
    parts = set(labels)
    split = [r for r in cycles(pi) if len(r) % 3 == 0]
    e = len(split)
    o = len(parts)
    assert count(u) + count(v) == n + 1 + delta
    assert count(pi) + 2 * e == count(pcube) <= 2 * o - 1 - delta
    assert o <= 1 + 2 * e + delta
    rows = []
    for i in range(n):
        row = [0] * n
        row[i] = 1
        if i:
            row[pi[i]] += 1
            row[u[pi[pi[i]]]] += 1
            assert labels[u[pi[pi[i]]]] == labels[pi[pi[i]]]
        rows.append(row)
    nullity = n - rank5([row[:] for row in rows], 3)
    assert 2 * nullity >= 2 * (o - e - 1) >= count(pi) + delta - 1
    assert (nullity == 0) == (n == 1)
    if rank5(rows) != n:
        return 0
    assert o == count(pi) == 1 + 2 * e + delta
    for part in parts:
        group = [i for i, j in enumerate(labels) if j == part]
        assert (
            sum(
                sum(r[0] in group for r in cycles(rotation))
                for rotation in (u, pcube, v)
            )
            == len(group) + 2
        )
    for row in split:
        assert len({labels[i] for i in row}) == 3
        for i, j in enumerate(row):
            assert pcube[j] == row[(i + 3) % len(row)]
    for row in cycles(d):
        assert len({labels[i] for i in row}) == len(row)
    return bool(split) + 2 * (delta > 0)


def check():
    active = 0
    for n in range(1, 7):
        g = clock(n)
        prefixes = [u for u in permutations(range(n)) if prefix(u, g)]
        for p in permutations(range(1, n)):
            pi = (0,) + p
            for u in prefixes:
                w = mul(g, inv(mul(pi, u, pi, pi)))
                if prefix(w, g) and prefix(u, w):
                    active |= verify(g, pi, u, w)
    assert active == 3
    print("Verified the mod-three obstruction, cubic rank and both kinds of joins.")


if __name__ == "__main__":
    check()
