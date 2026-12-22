"""Check the pin, contact identities and the two subspaces over F2."""

from collections import Counter
from random import Random

from verify_gap_assembly import restrict
from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs
from verify_universal_six_pair_line import reduce_word


def sites(A, P):
    n = len(P)
    xi = mul(inv(P), A, P)
    h = mul(xi, P)
    H = mul(P, xi)
    j = xi[0]
    assert h[xi[j]] == j
    m = 2 * n + 1
    e = m - 1
    alpha = (
        tuple(n + h[xi[i]] for i in range(n))
        + tuple(h[xi[inv(h)[i]]] for i in range(n))
        + (e,)
    )
    U = list(range(2 * m))
    for i in range(n):
        U[i] = m + h[xi[i]]
        U[n + i] = alpha[n + i]
        U[m + i] = m + n + h[i]
        U[m + n + h[i]] = n + i
    U = tuple(U)
    return U, alpha, xi, h, H, j


def xor(seq):
    out = 0
    for i in seq:
        out ^= 1 << i
    return out


def check(A, P, stats):
    n = len(P)
    Q = inv(P)
    mu = mul(P, P, A, Q, Q, A)
    pin = [1] + [xor((A[i], P[i], Q[i], i)) for i in range(1, n)]
    full = rank(pin) == n
    if full:
        assert o(mul(P, P), A) == 1
        F = []
        D = []
        for orbit in orbs(mul(A, P)):
            F.append(xor([*orbit, *(P[i] for i in orbit)]))
        for orbit in orbs(A, mul(P, P, A, Q, Q)):
            D.append(xor([*orbit, *(Q[Q[i]] for i in orbit)]))
        assert rank(F) == len(F) - 1 and rank(D) == len(D) - 1
        assert rank(F + D) == len(F) + len(D) - 2
        for w in F + D:
            assert all(((w >> i) ^ (w >> A[i])) % 2 == 0 for i in range(n))
            assert all((w & xor(orb)).bit_count() % 2 == 0 for orb in orbs(P))
    if 2 * c(mul(A, P)) + c(mu) == n + 2 and full:
        assert all(A[i] != i for i in range(n)) and c(P) == 2
        stats["binary and cycle"] += 1
    U, alpha, xi, h, H, j = sites(A, P)
    m = 2 * n + 1
    e = m - 1
    J = cyc(2 * m, *[(i, m + i) for i in range(m)])
    V = list(U)
    assert U[j] == m + j
    V[j], V[m + e], V[e] = m + e, e, m + j
    V = tuple(V)
    Aset = range(m)
    Bset = range(m, 2 * m)
    a = restrict(mul(J, U), Aset)
    r = mul(alpha, restrict(U, Bset), inv(a))
    assert restrict(U, Aset) == alpha
    # In U before the insertion e and m+e are dummy fixed names.
    assert c(U) == c(h) + 2
    assert c(mul(J, U)) - c(a) == c(h)
    assert c(r) == n + c(mu) + 1
    aa = restrict(mul(J, V), Aset)
    rr = mul(restrict(V, Aset), restrict(V, Bset), inv(aa))
    assert aa == mul(cyc(m, (e, j)), a)
    assert rr == mul(r, cyc(m, (e, j)))
    assert c(rr) + c(mul(J, V)) - c(aa) + c(V) == n + c(mu) + 2 * c(h) + 1
    if all(A[i] != i for i in range(n)) and c(P) == 2:
        if A[0] == 1:
            chords = [(i, a) for i, a in enumerate(A) if 0 < i < a]

            def interlace(order):
                pos = {a: i for i, a in enumerate(order)}
                arcs = [sorted((pos[a], pos[b])) for a, b in chords]
                return [
                    xor(
                        i for i, (u, v) in enumerate(arcs) if (a < u < b) != (a < v < b)
                    )
                    for a, b in arcs
                ]

            ordinary = interlace(next(w for w in orbs(P) if 1 in w))
            double = interlace(next(w for w in orbs(mul(P, P)) if 1 in w))
            twisted = [v ^ (1 << i) for i, v in enumerate(double)]
            both = [a ^ b for a, b in zip(ordinary, twisted, strict=True)]
            assert len(chords) - rank(ordinary) == c(mul(A, P)) - 1
            assert len(chords) - rank(twisted) == o(A, mul(P, P, A, Q, Q)) - 1
            assert len(chords) - rank(both) == n - rank(pin)
            if rank(ordinary) + rank(twisted) == len(chords):
                assert (rank([*ordinary, *twisted]) == len(chords)) == full
            stats["interlacement"] += 1
        assert o(J, V) == 1
        assert c(mu) == 2 * o(A, mul(P, P, A, Q, Q))

    # Free words on z_1,...,z_{n-1}. The eliminated y_Ij has its own value.
    def z(i):
        return () if not i else (i,)

    def inverse(w):
        return tuple(-v for v in w[::-1])

    vals = [()] * (2 * m)
    for i in range(n):
        vals[i] = z(xi[i])
        vals[n + i] = z(H[inv(h)[i]])
        vals[m + i] = z(inv(h)[i])
    vals[m + j] = reduce_word(vals[n + j] + inverse(vals[n + h[j]]) + inverse(vals[j]))
    vals[e] = vals[m + j]
    for i in range(n):
        vals[m + n + h[i]] = reduce_word(vals[m + i] + vals[i])
    for i in range(2 * m):
        row = reduce_word(
            vals[i] + (() if i < m else vals[i - m]) + inverse(vals[V[i]])
        )
        if m + n <= i < m + 2 * n:
            t = xi[inv(h)[i - m - n]]
            if t:
                assert row == reduce_word(z(Q[t]) + z(t) + z(P[t]) + inverse(z(A[t])))
                continue
        assert not row
    big = [xor((i, V[i]) if i < m else (i, V[i], i - m)) for i in range(2 * m)]
    assert 2 * m - rank(big) == n - rank(pin)
    stats["checks"] += 1


def main():
    stats = Counter()
    rng = Random(3199)
    for n in range(2, 31, 2):
        for _ in range(80):
            slots = [1, *rng.sample(range(2, n), n - 2)]
            A = cyc(n, (0, slots[0]), *[slots[i : i + 2] for i in range(1, n - 1, 2)])
            P = cyc(n, tuple(range(1, n)))
            check(A, P, stats)
            P = (0, *rng.sample(range(1, n), n - 1))
            t = rng.randrange(n // 2)
            A = cyc(n, *[slots[2 * i : 2 * i + 2] for i in range(t)])
            check(A, P, stats)
    assert stats["binary and cycle"]
    print(stats)


if __name__ == "__main__":
    main()
