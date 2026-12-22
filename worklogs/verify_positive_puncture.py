"""Three shifted copies, face entries, primitive powers and arrow transports."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_common_insertion import eliminate_edges, pair
from verify_three_forests import det
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def inverse(w):
    return tuple(-i for i in w[::-1])


def word(*args):
    out = []
    for w in args:
        for i in w:
            if out and i == -out[-1]:
                out.pop()
            else:
                out.append(i)
    return tuple(out)


def conjugate(x, a):
    return word(inverse(a), x, a)


def arrow(a, v, w, x):
    return word(inverse(a), v, inverse(x), a, w)


def symbolic():
    # All identities below are in a free group without additional relations.
    u, v, w, _z, a, b, x, r, t = [(j,) for j in range(1, 10)]
    d, g = word(u, inverse(v)), word(w, inverse(v))
    D, G = conjugate(d, a), conjugate(g, a)
    # Target W=r; solve for Z,V to impose transport of d,g.
    Z = word(inverse(D), r)
    V = word(inverse(G), r)
    assert [arrow(a, v, r, h) for h in (u, v, w)] == [Z, r, V]
    out = arrow(a, v, r, x)
    assert word(out, inverse(V)) == word(conjugate(word(v, inverse(x)), a), G)
    l = word(w, inverse(u))
    L = word(Z, inverse(V))
    assert L == conjugate(l, word(d, a))
    assert word(out, inverse(V)) == word(conjugate(word(u, inverse(x)), word(d, a)), L)
    # y forward then p backward, with W=r at the common target.
    Z = word(inverse(conjugate(d, b)), r)
    out = arrow(b, u, Z, x)
    back = word(a, r, inverse(out), inverse(a), t)
    eta = word(b, inverse(a))
    assert word(back, inverse(t)) == conjugate(
        word(x, inverse(v)), word(inverse(d), eta)
    )
    assert arrow(a, t, r, back) == out
    for n in range(2, 14, 2):
        for mixed in (False, True):
            # Choose all but the last arrow freely and impose the appropriate slope.
            ls = (1,)
            letters = [(j,) for j in range(2, n + 1)]
            letters.append(word(inverse(word(*letters)), (-1,) * (n // 2)))
            xx = x
            raw = ()
            for a in letters:
                raw = word(raw, a) if mixed else word(raw, ls, a)
                ls = conjugate(ls, a)
                xx = word(conjugate(inverse(xx), a), ls)
            assert ls == (1,) and xx == x
            assert raw == (1 if not mixed else -1,) * (n // 2)


def forest(p, y):
    m = len(p)
    D = mul(inv(p), y)
    root = {i: j for j, C in enumerate(orbs(p)) for i in C}
    sig = tuple(range(m))
    for C in orbs(inv(D)):
        for i in C[:0:-1]:
            a, b = root[C[0]], root[i]
            if a != b:
                root = {j: (a if h == b else h) for j, h in root.items()}
                sig = mul(sig, cyc(m, (C[0], i)))
    tau = mul(sig, D)
    S = mul(p, inv(sig))
    assert c(S) == 1 and mul(S, tau) == y
    assert c(sig) + c(tau) == m + c(D)
    assert o(sig, tau) == c(D)
    # Explicit sigma- and tau-arrows after arbitrary gauge changes.
    base = {i: (j + 1,) for j, C in enumerate(orbs(D)) for i in C}
    z = [(m + 1 + i,) for i in range(m)]
    ds = [conjugate(base[i], z[i]) for i in range(m)]
    exp = {i: (-len(C) if i == C[0] else 0) for C in orbs(sig) for i in C}
    a = [word(inverse(z[i]), inverse(base[i]) * (-exp[i]), z[sig[i]]) for i in range(m)]
    b = [word(inverse(z[i]), z[tau[i]]) for i in range(m)]
    for C in orbs(D):
        i = C[0]
        eta = {j: word(b[j], inverse(a[D[j]])) for j in C}
        assert word(*(eta[j] for j in C)) == word(ds[i] * len(C))
        assert not word(*(word(inverse(ds[j]), eta[j]) for j in C))
    return sig, tau, S


def setup(p, y, s):
    m = len(p)
    sig, tau, S = forest(p, y)
    t = inv(S)[s]
    d = 2 * m + 2
    h, j = 2 * m, 2 * m + 1
    B = cyc(d, (h, j), *((i, i + m) for i in range(m)))
    A = list(S) + [m + i for i in S] + [s + m, s]
    A[t], A[t + m] = h, j
    A = tuple(A)
    U = sig + tuple(i + m for i in tau) + (j, h)
    assert c(A) == 1 and B == mul(*([A] * (m + 1)))
    order = mul(A, U), U, mul(B, A, U)
    P = tuple(d * l + i for l, g in enumerate(order) for i in g)
    K = cyc(3 * d, *[(i, d + i, 2 * d + i) for i in range(d) if i != h])
    R = cyc(3 * d, *[(A[i], d + i, 2 * d + B[A[i]]) for i in range(d) if i != j])
    assert R == mul(P, K, inv(P)) and o(K, R) == 1
    assert c(K) == c(P) == d + 2 and c(mul(K, R)) == d - 2
    # Use independent face IDs for U_i and V_i and compare the whole partition.
    W = list(inv(S))
    Z = [i + m for i in W]
    W[s] = Z[s] = s + m
    X, Y = t, s + m
    rows = [
        W + Z + [X, t + m],
        list(range(m, 2 * m)) + list(range(m)) + [Y, X],
        list(range(2 * m)) + [X, X],
    ]
    F = [i for row in rows for i in row]
    assert len(set(F)) == c(mul(K, R))
    assert all(F[i] == F[j] for i, j in enumerate(mul(K, R)))
    assert sorted(map(len, orbs(mul(K, R)))) == [3] * (d - 4) + [6, 6]
    merged = next(C for C in orbs(order[2]) if h in C)
    assert {s, s + m, h, j} <= set(merged)
    assert c(order[2]) + 1 == c(mul(p, y))
    assert c(order[0]) == c(p) + c(y)
    return K, P


def matrix(K, P, stats):
    n = len(K)
    d = n // 3
    m = d // 2 - 1
    raw = []
    pos = []
    labels = {i: j + 1 for j, C in enumerate(orbs(K)) for i in C}
    for C in orbs(P):
        layer, site = divmod(C[0], d)
        if layer == 1:
            r = len(C) if site < m else 0
        elif any(i % d >= 2 * m for i in C):
            r = 0
        else:
            assert len(C) % 2 == 0
            r = len(C) // 2
        assert 0 <= r <= len(C)

        def b(i):
            return (K[i] + 1, -i - 1)

        for i in C[:-1]:
            raw.append(word((-i - 1,), b(i), (i + 1,), inverse(b(P[i]))))
        raw.append(word(tuple(i + 1 for i in C), b(C[0]) * r))
        pos.append(tuple(labels[i] for i in C))
    for W in (raw, pos):
        assert (
            abs(
                det(
                    [
                        [v.count(j) - v.count(-j) for j in range(1, len(W) + 1)]
                        for v in W
                    ]
                )
            )
            == 1
        )
        stats["determinants"] += 1


def main():
    symbolic()
    stats = Counter()
    rng = Random(99457)
    for d in (1, 2, 3, 4, 7):
        one = tuple(range(d))
        f = one[1:] + one[:1]
        for a, b, e, g in sorted(set(permutations((one, one, f, f)))):
            p, y = pair(a, b), pair(e, g)
            eliminate_edges(p, y)
            for s in range(2 * d):
                K, P = setup(p, y, s)
                stats["actions"] += 1
                if s == 0:
                    matrix(K, P, stats)
    for m in range(2, 26, 2):
        for _ in range(10):
            # Transport and rotation checks regardless of normal generation.
            def rand(m=m):
                return tuple(rng.sample(range(m // 2), m // 2))

            p, y = pair(rand(), rand()), pair(rand(), rand())
            if o(p, y) == 1 and c(p) + c(y) + c(mul(inv(p), y)) + c(mul(p, y)) == m + 4:
                setup(p, y, rng.randrange(m))
                stats["additional"] += 1
    print(stats)


if __name__ == "__main__":
    main()
