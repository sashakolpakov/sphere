"""Check the interior coefficient embedding of the three-letter twisted cube."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_three_letter_square_root import c, inv, mul, orbits, rank2, small


def build(a, b, g):
    k = len(a)
    n = 3 * k
    E = inv(a)
    P = mul(b, g)
    Q = mul(g, a)
    R = mul(E, b, a, a)
    assert mul(E, E, Q, E) == mul(inv(R), E, P)
    slots = tuple(range(n))
    u = tuple(range(k, 2 * k)) + tuple(range(k)) + tuple(range(2 * k, n))
    v = tuple(range(k)) + tuple(range(2 * k, n)) + tuple(range(k, 2 * k))
    w = mul(u, v, u)
    q = tuple(j * k + i for j, x in enumerate((a, b, g)) for i in inv(x))
    r = mul(q, u)
    s = mul(q, v)
    h = tuple(range(n, 3 * n)) + q
    Z = tuple(n + i for i in r) + s + tuple(range(2 * n, 3 * n))
    Y = mul(h, h, h, inv(Z), inv(h))

    psi = (
        tuple(range(k)) + tuple(k + j for j in mul(inv(b), a)) + tuple(range(2 * k, n))
    )
    gauge = psi + tuple(n + i for i in mul(r, psi)) + tuple(2 * n + i for i in psi)
    F = tuple(2 * k + i for i in inv(P)) + inv(R) + tuple(k + i for i in inv(Q))
    new_Z = tuple(range(n, 2 * n)) + F + tuple(range(2 * n, 3 * n))
    new_Yinv = tuple(2 * n + j for j in u) + tuple(n + j for j in w) + slots
    assert mul(inv(gauge), Z, gauge) == new_Z
    assert mul(inv(gauge), inv(Y), gauge) == new_Yinv
    new_h = mul(inv(gauge), h, gauge)
    assert new_h[2 * n : 2 * n + k] == E
    assert len(orbits(Z, Y)) == len(orbits(P, Q, R))
    assert c(Y) == 4 * k and c(Z) == 3 * k + c(mul(P, Q, R))
    assert c(mul(inv(Y), Z)) == c(P) + c(Q) + c(R)
    rows = [(i + 1, Q[E[i]] + 1, E[Q[E[i]]] + 1, -P[i] - 1) for i in range(k)]
    assert rank2(*small(h, Z)) == rank2(k, rows)
    return (P, Q, R, E), (q, r, h, Z)


def check_labels(data, t):
    (P, Q, _R, E), (q, r, h, Z) = data
    k = len(E)
    n = len(q)
    ok = all(mul(t[i], t[Q[E[i]]], t[E[Q[E[i]]]]) == t[P[i]] for i in range(k))
    b = (
        tuple(t[q[i]] for i in range(k))
        + tuple(map(inv, t))
        + tuple(t[q[i] - 2 * k] for i in range(2 * k, n))
    )
    a = tuple(b[i] for i in inv(q))
    x = a + tuple(map(inv, a)) + tuple(inv(a[i]) for i in r)
    assert all(t[i] == inv(x[q[k + i]]) for i in range(k))
    passed = all(x[j] == mul(x[i], x[h[i]], x[h[h[i]]]) for i, j in enumerate(Z))
    assert ok == passed
    return passed


def cases(k, rng):
    I = tuple(range(k))
    if k <= 3:
        yield from product(permutations(I), repeat=3)
    else:
        for _ in range(200):
            yield tuple(tuple(rng.sample(I, k)) for _ in range(3))


def run():
    rng = Random(25)
    group = list(permutations(range(3)))
    for k in range(1, 8):
        ctr = Counter()
        for a, b, g in cases(k, rng):
            data = build(a, b, g)
            ctr["tables"] += 1
            (P, Q, R, _), _ = data
            if (
                len(orbits(P, Q, R)) != 1
                or c(P) + c(Q) + c(R) + c(mul(P, Q, R)) != 2 * k + 2
            ):
                continue
            ctr["connected plane"] += 1
            if k <= 3:
                labels = product(group, repeat=k)
            else:
                labels = [rng.choices(group, k=k) for _ in range(12)]
            for t in labels:
                ctr["assignments"] += 1
                ctr["passes"] += check_labels(data, t)
        print(k, dict(ctr))


if __name__ == "__main__":
    run()
