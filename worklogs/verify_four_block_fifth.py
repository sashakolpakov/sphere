"""The two involutions in the four-block square and the fifth-power test."""

from collections import Counter
from random import Random

from verify_commutator_cube import involutions, test
from verify_two_hub_rotations import c, cyc, mul, o, orbs


def components(R, D):
    paths, cycles = [], []
    for z in orbs(R, D):
        target = paths if any(i in (R[i], D[i]) for i in z) else cycles
        target.append(frozenset(z))
    return paths, cycles


def quotient(R, H, K, V, k, stats):
    colour = {0: 0}
    todo = [0]
    while todo:
        i = todo.pop()
        for g, parity in ((R, 1), (H, 1), (K, k)):
            j = g[i]
            if j not in colour:
                colour[j] = colour[i] ^ parity
                todo.append(j)
            assert colour[i] ^ colour[j] == parity
    labels = [1 ^ colour[i] ^ colour[V[i]] for i in V]
    prime = 2
    if not any(labels):
        prime = 7 if k else 3
        labels = [(-1) ** colour[i] for i in V]
    assert any(labels)
    for i in V:
        assert (labels[i] + labels[V[i]]) % prime == 0
        u = i
        z = 0
        for g in "vhvkvkvkvkvhv":
            if g == "v":
                z += labels[u]
            u = {"v": V, "h": H, "k": K}[g][u]
        assert u == R[i] and z % prime == 0
    stats[f"quotient C{prime}"] += 1


def inspect(R, H, K, vs, stats):
    if o(R, H, K) > 1 or sum(map(c, (mul(H, K), R, K, mul(H, R)))) != 2 * len(K) + 2:
        return
    stats["triples"] += 1
    D = mul(H, K, H)
    m = len(K)
    assert o(R, H) + o(D, H) == c(H) + 1
    paths, cycles = components(R, D)
    perfect = all(i != g[i] for g in (R, H, K) for i in K)
    assert len(cycles) == int(perfect)
    if perfect:
        assert not paths
    stats["all perfect"] += int(perfect)
    zero = 0
    for V in vs:
        F = mul(V, K)
        W = mul(F, F, F, F, F)
        A = mul(H, W, K, H)
        assert test(R, K, H, V) == (A == mul(V, R, V))
        if A != mul(V, R, V):
            continue
        stats["solutions"] += 1
        if perfect:
            quotient(R, H, K, V, 1, stats)
        if all(i != R[i] and i != H[i] for i in K) and all(
            len(y) % 4 == 0 for y in components(H, K)[1]
        ):
            quotient(R, H, K, V, 0, stats)
        S = {H[i] for i in K if W[i] != i}
        d = len(S)
        assert S == {i for i in K if A[i] != D[i]}
        assert {D[i] for i in S} == {A[i] for i in S} == S
        X, Y = components(R, A)
        b, z = len(X), len(Y)
        assert b == sum(i == V[i] for i in K)

        def paired(L, maximum, V=V):
            p = 0
            for U in L:
                T = frozenset(V[i] for i in U)
                assert T in L
                assert sum(i == V[i] for i in U) <= maximum
                if T != U:
                    p += 1
                elif maximum == 1:
                    assert sum(i == V[i] for i in U) == 1
            assert not p % 2
            return p // 2

        p = paired(X, 1)
        q = paired(Y, 2)
        assert p + 2 * q <= z
        if d:
            assert z <= d // 2 and all(len(U & S) >= 2 for U in Y)
            stats["changed"] += 1
            stats["exchanges"] += p + q
        else:
            zero += 1
            assert not p and not q
            stats["zero"] += 1
            stats["fifth order"] += int(any(i != F[i] for i in K))
    assert zero <= (m if perfect else 1)


def main():
    stats = Counter()
    rng = Random(493)
    for n in range(1, 11):
        invs = list(involutions(n))
        for t in range(n // 2 + 1):
            H = cyc(n, *[(2 * j, 2 * j + 1) for j in range(t)])
            if n <= 6:
                for R in invs:
                    for K in invs:
                        inspect(R, H, K, invs, stats)
            else:
                for _ in range(450):
                    V, K = rng.choice(invs), rng.choice(invs)
                    F = mul(V, K)
                    R = mul(V, H, F, F, F, F, F, K, H, V)
                    inspect(R, H, K, [V], stats)
    assert stats["fifth order"] and stats["exchanges"] and stats["all perfect"]
    print(stats)


if __name__ == "__main__":
    main()
