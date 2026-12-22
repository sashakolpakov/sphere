"""Check the two packet moves against every registration on small common orders."""

from collections import Counter
from itertools import permutations, product

from verify_residue_complements import cycles
from verify_two_hub_rotations import c, inv, mul, o, plane


def prefix(p, s):
    return c(p) + c(mul(inv(p), s)) == len(p) + c(s)


def smooth(U, V, stats):
    n = len(U)
    edges = []
    for perm in (U, V):
        e = list(range(n))
        for i, j, k, l in cycles(perm):
            e[i], e[j], e[k], e[l] = j, i, l, k
        edges.append(e)
    a, b = edges
    while o(tuple(a), tuple(b)) > 1:
        comp = {}
        for x in range(n):
            if x in comp:
                continue
            y = x
            while y not in comp:
                comp[y] = comp[a[y]] = x
                y = b[a[y]]
        before = len(set(comp.values()))
        for perm, e in ((U, a), (V, b)):
            for i, j, k, l in cycles(perm):
                if len({comp[i], comp[j], comp[k], comp[l]}) == 2:
                    # Each vertex is switched at most once since circuits only join.
                    assert e[i] == j and e[k] == l
                    e[i], e[j], e[k], e[l] = l, k, j, i
                    break
            else:
                continue
            break
        assert o(tuple(a), tuple(b)) == before - 1
        stats["switches"] += 1
    b[b[0]] = b[0]
    b[0] = 0
    order = [0]
    while len(order) < n:
        e = a if len(order) % 2 else b
        order.append(e[order[-1]])
    assert len(set(order)) == n and b[order[-1]] == order[-1]
    return tuple(order), tuple(a), tuple(b)


def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def check(U, V, phi, stats, clocks):
    n = len(U)
    X = tuple(range(1, n)) + (0,)
    order, a, b = smooth(U, V, stats)
    U, V, X, phi, a, b = [mul(inv(order), e, order) for e in (U, V, X, phi, a, b)]
    assert a == tuple(i ^ 1 for i in range(n))
    assert b == tuple(i if i in (0, n - 1) else ((i - 1) ^ 1) + 1 for i in range(n))
    assert prefix(a, U) and prefix(b, V)
    L = inv(X)
    assert prefix(U, X) and prefix(V, X)
    assert mul(phi, U, inv(phi)) == V

    t, q, p, r = [list(range(4 * n)) for _ in range(4)]
    z = inv(phi)
    for i in range(n):
        D, E, A, B = i, n + i, 2 * n + i, 3 * n + i
        t[D], t[E], t[A], t[B] = A, E, D, 3 * n + b[i]
        q[D], q[E], q[A], q[B] = E, B, 2 * n + a[i], D
        p[D], p[E], p[A], p[B] = E, L[i], 2 * n + U[i], 3 * n + V[i]
        r[D], r[E], r[A], r[B] = E, L[i], 3 * n + phi[i], 2 * n + U[z[i]]
    t, q, p, r = map(tuple, (t, q, p, r))
    S = mul(q, inv(t))
    assert c(S) == 1 and prefix(q, S) and prefix(mul(q, inv(p)), S)
    # Put S into numerical order starting at D_1 (index zero).
    (origin,) = cycles(S)
    assert origin[0] == 0
    clock = tuple(mul(inv(origin), perm, origin) for perm in (q, t, S))
    assert clocks.setdefault(n, clock) == clock
    assert clock[-1] == tuple(range(1, 4 * n)) + (0,)
    assert all(p[i] == (r[i] if i < 2 * n else r[r[i]]) for i in range(4 * n))
    assert mul(r, p) == mul(p, r)

    u = mul(inv(r), q, r)
    K = mul(inv(t), u)
    assert K[:n] == z
    assert K[n : 2 * n] == tuple(2 * n + j for j in L)
    assert K[2 * n : 3 * n] == tuple(n + X[j] for j in phi)
    W = mul(S, inv(r), q, r, inv(q))
    assert mul(q, K, inv(q)) == W

    letter = {x: j for j, row in enumerate(cycles(U), 1) for x in row}
    # Values of b after the length-one and length-two window equations.
    labels = [0] * (2 * n) + [letter[i] for i in range(n)]
    labels += [-letter[z[i]] for i in range(n)]
    for i, x in enumerate(labels):
        if i < 2 * n:
            assert x == 0
        else:
            assert x + labels[r[i]] == 0
    assert len(cycles(r)) == c(U) + 1
    for row in cycles(r):
        if row[0] >= 2 * n:
            assert len(row) % 2 == 0
            assert len({abs(labels[i]) for i in row}) == 1

    # Read the original commutator returns directly, including the signs.
    left, right = mul(r, inv(q)), mul(q, r, inv(q))
    words = []
    for row in cycles(W):
        word = []
        for i in row:
            x, y = -labels[left[i]], labels[right[i]]
            if x + y == 0:
                continue
            assert not x or not y
            word.append(x + y)
        if word:
            words.append(canon(word))
    positive = [[letter[i] for i in row] for row in cycles(phi)]
    target = [canon(w) for w in positive] + [
        canon([-x for x in w[::-1]]) for w in positive
    ]
    assert sorted(words) == sorted(target)
    stats["registrations"] += 1
    stats["literal_words"] += len(words)


def main():
    stats, clocks = Counter(), {}
    for n in (4, 8):
        # All noncrossing lists of four-cycles at these sizes are shifts
        # of the same consecutive-block partition.
        base = tuple(4 * (i // 4) + (i + 1) % 4 for i in range(n))
        X = tuple(range(1, n)) + (0,)
        orders = set()
        for _ in range(n):
            orders.add(base)
            base = mul(X, base, inv(X))
        for U, V in product(orders, repeat=2):
            if o(U, V) != 1:
                continue
            assert plane(U, V)
            for right in permutations(cycles(V)):
                for offsets in product(range(4), repeat=n // 4):
                    phi = list(range(n))
                    for row, target, delta in zip(cycles(U), right, offsets):
                        for j, i in enumerate(row):
                            phi[i] = target[(j + delta) % 4]
                    check(U, V, tuple(phi), stats, clocks)
    for m in (2, 3, 4, 8, 32):
        U = tuple(4 * (i // 4) + (i + 1) % 4 for i in range(4 * m))
        X = tuple(range(1, 4 * m)) + (0,)
        V = mul(X, U, inv(X))
        assert plane(U, V) and o(U, V) == 1
        for shift in range(m):
            phi = tuple(
                X[4 * ((j + shift) % m) + (k + j) % 4]
                for j in range(m)
                for k in range(4)
            )
            check(U, V, phi, stats, clocks)
    assert stats["switches"]
    print("Central cycle and paired leaves", stats)


if __name__ == "__main__":
    main()
