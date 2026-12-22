"""Test the bipartite matching with a pin directly in both presentations."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_register_first_return import hom
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def bridge(S, V):
    # Remove edge zero. Can the S end still reach the V end?
    left = next(set(C) for C in orbs(S) if 0 in C)
    right = next(set(C) for C in orbs(V) if 0 in C)
    seen = left - {0}
    while True:
        old = len(seen)
        for C in orbs(S) + orbs(V):
            if seen.intersection(C):
                seen.update(i for i in C if i)
        if len(seen) == old:
            return not seen.intersection(right)


def check(S, stats):
    t = len(S)
    n = 2 * t + 2
    T = cyc(t, tuple(range(t)))
    R = mul(S, T)
    V = mul(T, S, inv(T))
    W = mul(T, R, inv(T))
    C = mul(S, inv(V))
    assert C == mul(R, inv(W))
    P = cyc(n, tuple(range(1, n)))
    A = cyc(n, (0, 1), *((2 + 2 * i, 3 + 2 * j) for i, j in enumerate(S)))
    q = o(A, mul(P, P, A, inv(P), inv(P)))
    same = any(0 in w and S[0] in w for w in orbs(C))
    assert c(mul(A, P)) == c(S) + c(R)
    assert q == c(C) - int(not same)
    stats["cycle identities"] += 1
    if not same:
        stats["mergers"] += 1
    B = inv(P)

    def witness(u, v, x, p):
        z = [0, x] + [k for pair in zip(u, v) for k in pair]
        assert any(z)
        assert all((z[A[i]] - z[i] - z[P[i]] - z[B[i]]) % p == 0 for i in range(1, n))
        stats["witness", p] += 1

    if o(S, V) > 1:
        f = [int(i not in next(C for C in orbs(S, V) if 0 in C)) for i in range(t)]
        witness(f, [-f[T[i]] for i in range(t)], 0, 2)
    if o(R, W) > 1:
        ids = next(C for C in orbs(R, W) if 0 in C)
        if t - 1 in ids:
            f = [int(i not in ids) for i in range(t)]
            witness(f, [-x for x in f], 0, 2)
        else:
            f = [1 if i in ids else -1 for i in range(t)]
            witness(f, [-x for x in f], 1, 3)
    if o(S, V) > 1 or o(R, W) > 1:
        return
    passed = c(mul(A, P)) + q == t + 2
    plane = 2 * c(S) + c(C) == t + 2 == 2 * c(R) + c(C)
    assert passed == (plane and same)
    if plane:
        assert bridge(S, V) == same
        assert t % 2 == 1
        stats["two pairs"] += 1
    if not passed or t > 7:
        return
    frozen = [(1,)] + [(B[i] + 1, i + 1, P[i] + 1, -A[i] - 1) for i in range(1, n)]
    u = [3 + 2 * i for i in range(t)]
    v = [4 + 2 * i for i in range(t)]
    bare = [(1,), (2,), (u[0],)]
    for i in range(t):
        bare.extend(
            [(v[i - 1], u[i], v[i], -v[S[i]]), (u[i], v[i], u[T[i]], -u[inv(S)[i]])]
        )
    count = hom(n, frozen, {})
    assert count == hom(n, bare, {}) == hom(n, frozen + [(2,), (u[0],), (v[-1],)], {})
    names = {j: i + 1 for i, Ci in enumerate(orbs(C)) for j in Ci}

    def label(j):
        return (-names[S[j]], names[j])

    def negative(a):
        return tuple(-x for x in reversed(a))

    def delta(j):
        return (
            label(inv(R)[j])
            + label(inv(S)[j])
            + negative(label(T[j]))
            + negative(label(j))
        )

    groups = [tuple(a for j in reversed(Ci) for a in delta(j)) for Ci in orbs(inv(C))]
    for omit in range(len(groups)):
        reduced = [(names[0],)] + [word for j, word in enumerate(groups) if j != omit]
        assert count == hom(c(C), reduced, {})
        stats["omitted returns"] += 1
    stats["nonabelian tests"] += 1
    if count > 1:
        stats["multiple maps"] += 1


def main():
    stats = Counter()
    for t in range(1, 8):
        for S in permutations(range(t)):
            check(S, stats)
    rng = Random(714)
    for t in range(8, 20):
        for _ in range(40):
            check(tuple(rng.sample(range(t), t)), stats)
    assert all(
        stats[k]
        for k in [
            "multiple maps",
            "nonabelian tests",
            "two pairs",
            "mergers",
            ("witness", 3),
            ("witness", 2),
        ]
    )
    print(stats)


if __name__ == "__main__":
    main()
