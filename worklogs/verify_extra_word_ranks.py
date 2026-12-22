"""Test the exact loss of additive rank for the additional twisted-square words."""

from collections import Counter
from itertools import permutations

from verify_padded_positive_cycle_words import clock, prefix
from verify_signed_dual_pair import rank
from verify_three_letter_square_root import c, inv, mul, orbits


def indicator(n, groups):
    return [[int(i in g) for i in range(n)] for g in groups]


def check(L, Y, Z, S, stats):
    n = len(L)
    j = len(orbits(Y, Z, S))
    h = len(orbits(Y, Z))
    m = c(Y)
    W = mul(inv(Z), L, inv(Y), S)
    D = mul(inv(Z), S)
    E = mul(inv(Z), L, inv(Y), Z)
    b = len(orbits(D, E))
    assert mul(E, D) == W and mul(S, S, D, inv(S), inv(S)) == Y
    assert c(D) + c(E) == n + 1
    rows = [
        [int(a == i) + int(a == S[i]) - int(a == Z[i]) for a in range(n)]
        for i in range(n)
    ]
    # All displayed matrices have at most five columns, so their full
    # integer minors are smaller than this prime by the row-norm bound.
    prime = 1000003
    r = rank(rows, prime)
    assert rank(rows + indicator(n, orbits(D)), prime) == r
    potentials = indicator(n, orbits(Y, Z))
    gradients = [[v[S[i]] - v[i] for i in range(n)] for v in potentials]
    assert rank(gradients, prime) == h - j
    assert all(
        sum(i * k for i, k in zip(row, w, strict=True)) == 0
        for row in rows
        for w in gradients
    )
    if rank(rows + indicator(n, orbits(W)), prime) < n:
        return
    stats["passes"] += 1
    beta = n - r - h + j
    rho = m + 1 - j - b
    twice_g = n + 2 * b - c(D) - c(E) - c(W)
    spare = c(W) - b - n + r
    assert min(beta, rho, twice_g, spare) >= 0
    assert beta + rho + twice_g + spare == m - h
    stats["positive defect"] += int(m > h)
    stats["extra nongradients"] += int(beta > 0)
    if Y != Z:
        return
    stats["equal"] += 1
    J = mul(S, Y)
    power = mul(J, J)
    assert power == mul(S, S, S)
    for part in orbits(S, J):
        central = [o for o in orbits(power) if o[0] in part]
        where = {v: i for i, o in enumerate(central) for v in o}
        assert len({len(o) for o in central}) == 1
        if len(central) < len(part):
            stats["nontrivial central"] += 1
        a, u, w = [tuple(where[p[o[0]]] for o in central) for p in (S, J, Y)]
        assert mul(inv(a), u) == w and c(a) + c(u) + c(w) == len(a) + 2


def main():
    stats = Counter()
    for n in range(1, 6):
        L = clock(n)
        perms = list(permutations(range(n)))
        for Y in perms:
            if not prefix(Y, L):
                continue
            for S in perms:
                Z = mul(inv(S), inv(Y), S, S)
                if prefix(Z, L):
                    check(L, Y, Z, S, stats)
    print(dict(stats))
    assert stats["nontrivial central"] and stats["extra nongradients"]


if __name__ == "__main__":
    main()
