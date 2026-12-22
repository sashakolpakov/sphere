"""Check the plane component tree and reconstruct the cubic permutations."""

from collections import Counter
from random import Random

from verify_cubic_flow_square import flow_basis
from verify_prefix_crossings import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def res(perm, keep):
    d = {x: i for i, x in enumerate(keep)}
    return cyc(len(d), *(tuple(d[x] for x in v if x in d) for v in orbs(perm)))


def verify(u, w, P, stats):
    k = len(P)
    T = mul(inv(w), u)
    Q = mul(inv(u), P, u)
    p = k - c(P)
    assert c(T) == 1 and c(mul(T, Q)) == c(mul(inv(P), T)) == p + 1
    if not p or p != k + 1 - c(u) - c(w):
        return
    V = mul(inv(P), w, P)
    S = mul(inv(V), u)
    if c(S) != p + 1:
        return
    H = flow_basis(u, w)
    D = [[v[i] - v[P[i]] for v in H] for i in range(k)]
    if rank(D, 2) != p:
        return
    H2 = flow_basis(u, V)
    assert (
        len(H2) == p and rank([[v[i] - v[P[i]] for v in H2] for i in range(k)], 2) == p
    )
    assert o(u, V) == 1 and c(u) + c(V) + c(S) == k + 2
    assert mul(P, S, inv(Q)) == T
    assert c(mul(S, P)) == c(mul(S, inv(Q))) == p + 1
    assert o(S, P) == o(S, Q) == p // 2 + 1 and o(S, P, Q) == 1
    i0 = tuple(range(k))
    i1 = tuple(range(k, 2 * k))
    F0 = tuple(k + i for i in u) + inv(V)
    J0 = i1 + i0
    A0 = P + tuple(k + i for i in inv(P))
    moved = tuple(i for i in i0 if P[i] != i)
    m = len(moved)
    assert p < m <= 2 * p
    keep = moved + tuple(k + i for i in moved)
    F = res(F0, keep)
    J = res(J0, keep)
    A = res(A0, keep)
    AL = A[:m] + tuple(range(m, 2 * m))
    AR = tuple(range(m)) + A[m:]
    assert mul(J, A, J) == inv(A)
    assert c(F) == c(mul(F, AL)) == c(mul(F, AR)) == p + 1
    assert c(mul(F, A)) == 1
    assert o(F, J) == 1 and c(mul(F, J)) == m + 1 - p
    assert c(A) == 2 * (m - p)

    # Observe the trees by contracting exactly the inactive edges.
    rotation = mul(F0, J0)
    cur = rotation
    for i in i0:
        if P[i] == i:
            old = c(cur)
            cur = mul(cur, cyc(2 * k, (i, k + i)))
            assert c(cur) == old - 1
    assert res(cur, keep) == mul(F, J)
    assert all(set(z).intersection(keep) for z in orbs(cur))
    # Reading the labels after expansion needs just the two copies and J0.
    U1 = tuple(x - k for x in rotation[k:])
    V1 = inv(rotation[:k])
    P1 = A0[:k]
    assert (U1, V1, P1) == (u, V, P)
    assert mul(P1, V1, inv(P1)) == w

    # Symbolic telescoping at all u,v cycles with arbitrary distinct vertex letters.
    d = {i: j for j, v in enumerate(orbs(S)) for i in v}
    y = [(d[inv(u)[i]], d[i]) for i in i0]
    for g in (u, V):
        assert all(y[i][1] == y[g[i]][0] for i in i0)

    stats["actions"] += 1
    stats["long block"] += int(m < 2 * p)
    if all(sorted(map(len, orbs(g))) == [1] + [3] * p for g in (u, V)):
        assert k == 3 * p + 1
        stats["cubic"] += 1


def groups(rng, sizes, direction):
    slots = list(range(len(sizes)))
    rng.shuffle(slots)
    groups = [None] * len(sizes)
    row = list(range(sum(sizes)))[::direction]
    for j in slots:
        x = rng.randrange(len(row))
        row = row[x:] + row[:x]
        groups[j], row = row[: sizes[j]], row[sizes[j] :]
    return groups


def main():
    rng = Random(3767)
    stats = Counter()
    verify(
        cyc(7, (1, 2, 4), (3, 6, 5)),
        cyc(7, (0, 5, 1), (3, 4, 6)),
        cyc(7, (2, 4), (5, 6)),
        stats,
    )
    u = (0, 2, 3, 1, 5, 6, 4, 8, 9, 7, 11, 12, 10)
    v = (4, 11, 12, 6, 8, 5, 9, 1, 0, 3, 2, 7, 10)
    P = cyc(13, (0, 12), (2, 4), (3, 11), (7, 9))
    verify(u, mul(P, v, P), P, stats)
    for k in range(4, 19):
        T = cyc(k, tuple(range(k)))
        for _ in range(1850):
            p = 2 * rng.randint(1, k // 4)
            sizes = []
            while p:
                z = rng.randint(1, min(p, 3))
                sizes.append(z + 1)
                p -= z
            sizes.extend([1] * (k - sum(sizes)))
            a = groups(rng, sizes, 1)
            b = groups(rng, sizes, -1)
            U = [0] * k
            for x, y in zip(a, b):
                j = rng.randrange(len(y))
                for i, l in zip(y[j:] + y[:j], x):
                    U[i] = l
            verify(tuple(U), mul(tuple(U), inv(T)), cyc(k, *a), stats)
    assert stats["long block"] and stats["cubic"] >= 2
    print(stats)


if __name__ == "__main__":
    main()
