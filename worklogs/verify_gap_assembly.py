"""Verify the two-copy returns, component tree and gap readback."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def restrict(x, names):
    pos = {j: i for i, j in enumerate(names)}
    y = []
    for i in names:
        j = x[i]
        while j not in pos:
            j = x[j]
        y.append(pos[j])
    return tuple(y)


def on(x, names):
    z = list(range(len(x)))
    for i, j in zip(names, restrict(x, names)):
        z[i] = names[j]
    return tuple(z)


def check_markers(m, U, J, Q, k, stats):
    # New A,B pairs are interspersed as B_d,A_d in the cyclic words.
    A = tuple(range(2 * m))
    B = tuple(j + 2 * m for j in A)
    Jstar = cyc(4 * m, *zip(A, B))
    old = tuple(range(m)) + B[:m] + A[m:]
    W = cyc(
        4 * m,
        *(
            tuple(
                t
                for i in orb
                for t in ((Jstar[old[i]], old[i]) if i >= 2 * m else (old[i],))
            )
            for orb in orbs(U)
        ),
    )
    assert c(W) == c(U)
    assert o(W, Jstar) == o(U, J)
    assert all(W[j] == Jstar[j] for j in B[m:])
    assert restrict(W, old) == U
    alpha, beta = restrict(W, A), restrict(W, B)
    act = mul(Jstar, W)
    a = restrict(act, A)
    assert a == restrict(mul(J, U), tuple(range(m)) + tuple(range(2 * m, 3 * m)))
    assert mul(inv(a), alpha, beta) == Q
    assert c(act) - c(a) == k + m
    assert (
        rank(
            (1 << i) ^ (1 << W[i]) ^ ((1 << (i - 2 * m)) if i >= 2 * m else 0)
            for i in range(4 * m)
        )
        == 4 * m
    )
    if any(U[i] == i for i in range(2 * m, 3 * m)):
        stats["empty markers"] += 1


def verify(m, r, h, stats):
    ids = tuple(range(m))
    A, B, C, S = [tuple(i + j * m for i in ids) for j in range(4)]
    L = cyc(3 * m, *zip(A, B, C))
    J = cyc(3 * m, *zip(A, B))
    t = B + C + tuple(S[i] for i in h) + A
    H = mul(L, r)
    H4 = H + S
    stats["inputs"] += 1
    if rank((1 << i) ^ (1 << H4[i]) ^ (1 << t[i]) for i in range(4 * m)) < 4 * m:
        return
    stats["rank"] += 1
    rho = restrict(r, C)
    g = c(r) - c(rho)
    rhoC = on(r, C)
    R = mul(inv(h), rho)
    U = mul(inv(rhoC), r)
    UA, UB = on(U, A + C), on(U, B + C)
    V = mul(UA, UB)
    assert c(U) == m + g and c(V) == m + 2 * g
    Z = tuple(inv(UB)[j] for j in C)
    RZ = list(range(3 * m))
    for i in ids:
        RZ[Z[i]] = Z[R[i]]
    RZ = tuple(RZ)
    G = mul(inv(L), rhoC, V, RZ)
    assert c(G) == c(mul(t, H4, inv(t), inv(t), H4))
    assert c(mul(inv(t), H4)) == g + c(R)
    P = restrict(H, A + C)
    k = c(H) - c(P)
    Q2 = mul(inv(U), J, UA, J, UB, J)
    Q = restrict(Q2, A + C)
    F = restrict(mul(J, RZ, J), A + C)
    assert c(F) == m + c(R)
    assert c(Q2) == c(Q) + k
    check_markers(m, U, J, Q, k, stats)
    assert mul(P, Q, F) == restrict(mul(J, G, J), A + C)
    assert c(mul(P, Q, F)) == c(G)

    gaps = orbs(U, J)
    K = len(gaps)
    u = o(P, Q, F)
    for block in gaps:
        vertices = sum(a[0] in block for a in orbs(U))
        edges = sum(i < m for i in block)
        faces = sum(a[0] in block for a in orbs(Q2))
        assert faces <= edges - vertices + 2
    assert c(Q2) <= 2 * K - g
    index = {i: j for j, block in enumerate(gaps) for i in block}
    # Connect the A,C members of each gap component, without packet names.
    names = A + C
    glue = cyc(
        2 * m,
        *(tuple(j for j, i in enumerate(names) if index[i] == n) for n in range(K)),
    )
    assert o(P, Q, F, glue) == 1
    assert u + K <= c(Q) + 1
    assert c(P) + c(Q) + c(F) + c(mul(P, Q, F)) <= 4 * m + 2 * u

    # Reconstruct after independently renaming the edges and the markers.
    rng = Random(17 * m + sum((i + 1) * j for i, j in enumerate(r)))
    e, z = [tuple(rng.sample(ids, m)) for _ in range(2)]
    a = e + tuple(B[i] for i in e) + tuple(C[i] for i in z)
    w = e + tuple(m + i for i in z)
    U0, P0, F0 = (mul(b, p, inv(b)) for p, b in ((U, a), (P, w), (F, w)))
    mark = {}
    end = {}
    for j, i in enumerate(names):
        target = U0[i]
        while target < m:
            target = U0[B[target]]
        out = P0[j]
        if target < 2 * m:
            assert out >= m
            mark[target - m] = out - m
        else:
            assert out < m
            end[target - 2 * m] = out
    assert len(mark) == len(end) == m
    rho0 = tuple(mark[end[i]] for i in ids)
    assert rho0 == mul(z, rho, inv(z))
    UB0 = on(U0, B + C)
    JZ = tuple(names.index(J[inv(UB0)[i]]) for i in C)
    R0 = tuple(JZ.index(F0[i]) for i in JZ)
    assert mul(rho0, inv(R0)) == mul(z, h, inv(z))
    if c(H) + c(G) + c(R) + g != 3 * m + 2:
        return
    assert u + K == c(Q) + 1
    assert c(Q2) == 2 * K - g
    assert c(P) + c(Q) + c(F) + c(mul(P, Q, F)) == 4 * m + 2 * u
    stats["equality"] += 1
    stats["internal gaps"] += int(g > 0)
    stats["hidden cycles"] += int(k > 0)
    stats["several components"] += int(K > 1)
    stats["several triple orbits"] += int(u > 1)


def main():
    rng = Random(711)
    stats = Counter()
    for m in (1, 2):
        for r in permutations(range(3 * m)):
            verify(m, r, cyc(m, tuple(range(m))), stats)
    for m in range(3, 14):
        for _ in range(380):
            h = cyc(m, tuple(rng.sample(range(m), m)))
            verify(m, tuple(rng.sample(range(3 * m), 3 * m)), h, stats)
    assert all(
        stats[key]
        for key in (
            "internal gaps",
            "hidden cycles",
            "empty markers",
            "several components",
            "several triple orbits",
        )
    )
    print(stats)


if __name__ == "__main__":
    main()
