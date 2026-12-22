"""Exact block counts for the cubic-involution mother."""

from fractions import Fraction as F
from itertools import permutations
from math import factorial, prod

from verify_cubic_involution_tree import defect
from verify_free_cubic_trees import labels
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def system(x, r, l, S):
    d = labels(l)
    n = c(l)
    a = []
    for g in (x, r):
        for row in cycles(g):
            v = [F(0)] * (n + 1)
            for j in row:
                v[d[j]] += 1 if j not in S else -1
            v[-1] = F(int(len(row) == 1))
            a.append(v)
    piv = {}
    for row in a:
        for j, t in enumerate(row):
            t = row[j]
            if not t:
                continue
            if j not in piv:
                piv[j] = [v / t for v in row]
                break
            row = [v - t * w for v, w in zip(row, piv[j])]
    if set(piv) != set(range(n)):
        return
    u = [F(0)] * n
    for j in reversed(range(n)):
        u[j] = piv[j][-1] - sum(t * z for t, z in zip(piv[j], u))
    return [u[d[i]] for i in range(len(x))]


def check(x, r, l, S):
    n = len(S)
    assert len(x) == 3 * n + 1 and c(l) == 2 * n + 1
    assert mul(l, l) == tuple(range(len(l)))
    assert not S.intersection(l[i] for i in S)
    d = labels(l)
    words = []
    for g in (x, r):
        assert c(g) == n + 1
        for row in cycles(g):
            assert len(row) in (1, 3)
            assert len(S.intersection(row)) == len(row) // 3
            words.append([d[j] for j in row])
    assert defect(c(l), words) == 0
    for v in [r, mul(l, r, l)]:
        assert len(orbits(x, v)) == 1 and c(mul(v, inv(x))) == n + 1
    return system(x, r, l, S)


def denominator():
    x = tuple((i + 4) % 12 for i in range(12)) + (12,)
    p = from_cycles(
        [(12, 4), (8, 5), (9, 10, 7), (6,), (11,)] + [(i,) for i in range(4)]
    )
    r = mul(p, x, inv(p))
    l = from_cycles(
        [(0, 12), (1, 11), (2, 4), (3, 6)] + [(i,) for i in (5, 7, 8, 9, 10)]
    )
    v = check(x, r, l, set(range(4)))
    assert v[12] == 1 and v[8] == 0 and v[9] == v[11] == F(1, 3) and v[6] == F(2, 3)
    assert max(x.denominator for x in v) == 3


def quotient(g):
    out = []
    for j in range(4):
        (b,) = {g[4 * j + i] // 4 for i in range(4)}
        out.append(b)
    return tuple(out)


def lifted():
    d = 4
    rho = (0, 2, 3, 1)
    tau = (2, 1, 3, 0)
    u = (0, 2, 1, 3)
    pi = mul(u, inv(tau), u)
    x = tuple(range(d, 3 * d)) + tuple(range(d)) + tuple(3 * d + i for i in rho)
    r = (
        tuple(range(3 * d, 4 * d))
        + tuple(d + i for i in tau)
        + tuple(range(d))
        + tuple(range(2 * d, 3 * d))
    )
    l = (
        tuple(3 * d + i for i in pi)
        + tuple(d + i for i in u)
        + tuple(range(2 * d, 3 * d))
        + inv(pi)
    )
    S = {0, 1, 3, 6, 14}
    # Triple comparisons identify the second and fourth blocks indexwise.
    # Their singletons kill 0 and 1, u kills 2 and the rho product kills 3.
    assert rho[0] == 0 and tau[1] == 1 and u[1] == 2 and (1, 2, 3) in cycles(rho)
    assert min(check(x, r, l, S)) == -1
    a, b, w = map(quotient, (x, r, l))
    v = check(a, b, w, {0})
    counts = [sum(i // d == j for i in S) for j in range(4)]
    assert counts == [3, 1, 0, 1] and v == [1, 1, 0, 1]
    assert all(min(d - j, j) == z for j, z in zip(counts, v))
    for y in (r, mul(l, r, l)):
        h = mul(y, inv(x))
        assert d * c(quotient(h)) - c(h) == 2
    targets = {l[i] for i in S}
    possible = 0
    for perm in permutations(targets):
        t = list(range(len(x)))
        for i, j in zip(sorted(S), perm):
            t[i], t[j] = j, i
        if all(len({t[4 * j + i] // d for i in range(d)}) == 1 for j in range(4)):
            assert quotient(t) == w
            possible += 1
    assert possible == factorial(3) * prod(factorial(counts[i]) for i in (1, 2, 3))
    print("Four blocks, six initial bijections, signed obstruction to a further lift")


if __name__ == "__main__":
    denominator()
    print("Verified denominator 3")
    lifted()
