"""Permutation and labelled equations, followed by the two-power decoder."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_prefix_crossings import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def involutions(n):
    def aux(xs):
        if not xs:
            yield ()
            return
        a = xs[0]
        yield from aux(xs[1:])
        for i, b in enumerate(xs[1:], 1):
            for rest in aux(xs[1:i] + xs[i + 1 :]):
                yield ((a, b),) + rest

    for pairs in aux(tuple(range(n))):
        yield cyc(n, *pairs)


def test(R, K, H, V):
    N = mul(V, K)
    L = mul(N, N, V, inv(N), inv(N))
    U = mul(inv(H), V, R, V, H)
    if H == R:
        D = mul(R, V)
        J = mul(V, K, V)
        assert (L == U) == (mul(D, D, D) == mul(J, K, inv(J), inv(K)))
    return L == U


def make(R, K, H, V):
    n = len(V)
    P = mul(inv(H), K)
    I = tuple(range(n))

    def lift(q, ts):
        return tuple(q[j] * n + i for j, t in enumerate(ts) for i in t)

    Y = lift((3, 1, 0, 2), (I, R, P, I))
    Z = lift((1, 0, 3, 2), (I, I, K, I))
    C = mul(V, K)
    A = mul(P, inv(C))
    B = mul(inv(P), A, A)
    E = mul(C, inv(P), C, C)
    D = lift((0, 2, 3, 1), (A, B, C, E))
    assert (mul(D, D) == mul(Y, D, Z)) == test(R, K, H, V)
    return Y, Z, D


def label(V, rng):
    labels = [tuple(range(3)) for _ in V]
    if rng:
        for i, j in enumerate(V):
            if j > i:
                a = list(range(3))
                rng.shuffle(a)
                labels[i] = tuple(a)
                labels[j] = inv(a)
    return tuple(3 * j + u for j, row in zip(V, labels) for u in row)


def blocks(stats):
    rng = Random(17)
    for n in range(1, 5):
        perms = list(permutations(range(n)))
        invs = list(involutions(n))
        for R in invs:
            for H in perms:
                for K in perms:
                    P = mul(inv(H), K)
                    if o(R, K, H) > 1 or sum(map(c, (P, R, K, mul(H, R)))) != 2 * n + 2:
                        continue
                    for V in invs:
                        Y, Z, D = make(R, K, H, V)
                        assert o(Y, Z) == 1
                        assert c(Y) + c(Z) + c(mul(inv(Y), Z)) == 4 * n + 2
                        stats["candidates"] += 1
                        if not test(R, K, H, V):
                            continue
                        stats["solutions"] += 1
                        stats["commutator"] += int(R == H)
                        assert (
                            tuple(D[2 * n + inv(K)[i]] - 3 * n for i in range(n)) == V
                        )
                        for _ in range(2):
                            A, B, C = make(
                                label(R, None),
                                label(K, None),
                                label(H, None),
                                label(V, rng),
                            )
                            assert tuple(i // 3 for i in C[::3]) == D
                            assert tuple(i // 3 for i in A[::3]) == Y
                            assert tuple(i // 3 for i in B[::3]) == Z


def quotient(R, K, V, stats):
    U = mul(R, V)
    W = mul(V, K)
    C = mul(U, U, U)
    assert C == mul(W, W, W, W)
    cycles = orbs(C)
    assert len(set(map(len, cycles))) == 1
    s = len(cycles[0])
    pos = {i: j for j, z in enumerate(cycles) for i in z}

    def norm(V):
        assert mul(V, C, V) == inv(C)
        ans = tuple(pos[V[z[0]]] for z in cycles)
        assert all(pos[V[i]] == ans[pos[i]] for i in V)
        return ans

    R, K, V = map(norm, (R, K, V))
    lr = []
    variables = [i for i, j in enumerate(V) if i < j]
    for k, (g, l) in enumerate(((R, 3), (K, 4))):
        perm = mul(g, V) if k == 0 else mul(V, g)
        assert all(l % len(z) == 0 for z in orbs(perm))
        for z in orbs(g, V):
            if any(g[i] == i or V[i] == i for i in z):
                continue
            j = len(z) // 2
            if l // j % 2:
                lr.append((k, j, {i for i in z if i < V[i]}))
    stats["power equations"] += 1
    stats["nontrivial quotient"] += int(s > 1)
    if rank([[int(i in sites) for i in variables] for _, _, sites in lr], 2) != len(
        variables
    ):
        return
    rem = set(variables)
    marks = {}
    while rem:
        for k, j, S in lr:
            if len(S & rem) == 1:
                i = next(iter(S & rem))
                marks[i] = k, j
                rem.remove(i)
                break
        else:
            raise AssertionError
    known = {i: i for i in V if V[i] == i}
    while marks:
        done = []
        for i, (k, j) in marks.items():
            g = (R, K)[k]
            x = g[i]
            for _ in range(j - 1):
                if x not in known:
                    break
                x = g[known[x]]
            else:
                known[i] = x
                known[x] = i
                done.append(i)
        assert done
        for i in done:
            del marks[i]
    assert tuple(known[i] for i in range(len(V))) == V
    stats["decoded"] += 1
    stats["pairs decoded"] += len(variables)


def main():
    stats = Counter()
    blocks(stats)
    for m in range(1, 11):
        rr = cyc(m, *[(i, i + 1) for i in range(0, m - 1, 2)])
        k = cyc(m, *[(i, i + 1) for i in range(1, m - 1, 2)])
        coeffs = [(rr, k), (k, rr)]
        if m % 2 == 0:
            coeffs.append((rr, mul(k, cyc(m, (0, m - 1)))))
        for R, K in coeffs:
            for V in involutions(m):
                if test(R, K, R, V):
                    quotient(R, K, V, stats)
    assert stats["nontrivial quotient"] and stats["pairs decoded"]
    print(stats)


if __name__ == "__main__":
    main()
