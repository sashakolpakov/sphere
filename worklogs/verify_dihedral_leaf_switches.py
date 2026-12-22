"""Check the signed-doubling surplus and switches via explicit permutations."""

from itertools import product
from random import Random

from verify_dihedral_conjugator import cover, nullity
from verify_switch_obstruction import data
from verify_switching_cubic_clock import check_record, dual
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def budget(S, M):
    m = len(M)
    N = mul(S, M, inv(S))
    t = o(M, N)
    b = o(S, M)
    b0 = sum(all(i != M[i] for i in orb) for orb in orbs(S, M))
    fix = [i for i, j in enumerate(M) if i == j]
    n = m + len(fix)
    R = S + tuple(range(m, n))
    P = list(M) + fix
    for j, i in enumerate(fix, m):
        P[i] = j
    P = tuple(P)
    Q = mul(R, P, inv(R))
    q = o(P, Q) - t + len(fix)
    assert q >= b - b0 and o(R, P) == b and c(P) == c(M)
    T = R + tuple(i + n for i in inv(R))
    E = tuple(i + n for i in P) + P
    J = tuple(range(n, 2 * n)) + tuple(range(n))
    assert c(mul(T, E)) == 2 * o(P, Q)
    if b == 1:
        assert check_record(T, E, J) == c(R)
        assert check_record(*dual(T, E, J)) == o(P, Q)
    gamma = 2 * b - c(R) + c(P) - o(P, Q)
    k, g = cover(S, M, N)
    assert 0 <= gamma == k + b - t - (q - b + b0)
    assert gamma <= g + b0
    return gamma, k, b, t


def part(P, rng):
    return cyc(len(P), *(t for t in orbs(P) if len(t) == 2 and rng.randrange(2)))


def switch(S, V, B, rng):
    m = len(S)
    M = mul(B, V, B)
    assert mul(S, M, inv(S)) == B and o(S, V) == 1
    H, G = part(M, rng), part(V, rng)
    R = mul(S, H, G)
    P = mul(G, M, G)
    assert mul(R, P, inv(R)) == B
    gamma, k, b, t = budget(R, P)
    a = o(B, V)
    assert 0 <= t - a - b + 1
    assert gamma + t - a - b + 1 <= k + 1 - a
    same = (
        nullity(
            [(i, B[i]) for i in range(m)] + [(i, V[B[i]], S[i]) for i in range(m)], m
        )
        == 0
    )
    if same:
        assert o(R, V) == 1
        assert k + 1 - a <= m + 1 - c(V) - c(R)
    labels = {i: t for t, w in enumerate(orbs(V)) for i in w}
    for state in (
        product((0, 1), repeat=c(V)) if c(V) <= 6 else [rng.choices([0, 1], k=c(V))]
    ):
        f = [state[labels[i]] for i in range(m)]

        def ok(Q, A, f=f):
            g = [f[i] ^ f[Q[i]] for i in range(m)]
            return all(g[i] == g[j] for i, j in enumerate(A))

        assert ok(S, M) == ok(R, P)
        x = [f[i] ^ f[B[i]] for i in range(m)]
        assert ok(S, M) == all(x[i] ^ x[V[B[i]]] == x[S[i]] for i in range(m))
        if same and ok(S, M):
            assert not any(x)


def main():
    rng = Random(2891)
    for m in range(1, 30):
        for _ in range(18):
            U = tuple(rng.sample(range(m), m))
            Q = tuple(rng.sample(range(m), m))
            M = cyc(m, *zip(U[::2], U[1::2]))
            budget(Q, part(M, rng))
    for d in range(1, 15):
        blocks = data(d)
        n = len(blocks[0])
        S = tuple((i + n) % (3 * n) for i in range(3 * n))
        B = tuple(j * n + i for j, P in enumerate(blocks) for i in P)
        V = mul(B, inv(S), B, S, B)
        for _ in range(8):
            switch(S, V, B, rng)
    for n in range(2, 13, 2):
        L = tuple(range(1, n)) + (0,)
        for _ in range(50):
            sites = rng.sample(range(n), n)
            B = cyc(n, *zip(sites[::2], sites[1::2], strict=True))
            S = inv(mul(B, L))
            V = mul(L, B, inv(L))
            if o(S, V) == 1:
                switch(S, V, B, rng)
    print("Verified leaf counts, partial switches, gradients and paired labels.")


if __name__ == "__main__":
    main()
