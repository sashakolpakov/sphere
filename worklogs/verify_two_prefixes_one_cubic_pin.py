"""Check two-prefix lifts, the pin operation and noncommuting row elimination."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane


def prefix(P, T):
    return c(P) + c(mul(inv(P), T)) == len(P) + 1


def returns(P, start):
    ans = []
    for i in start:
        j = P[i]
        while j not in start:
            j = P[j]
        ans.append(start.index(j))
    return tuple(ans)


def check(u, T, P, pin, stats, *, cubic=True):
    k = len(u)
    n = 6 * k
    I = tuple(range(k))
    w = mul(u, inv(T))
    assert u[pin] == pin and prefix(P, T)
    shift = mul(inv(T), P)
    H = mul(inv(T), u, shift, inv(u))
    rho = mul(u, H, inv(u))
    assert mul(u, shift) == mul(w, P)
    assert mul(u, H, u) == mul(w, w, P)
    Q = mul(inv(T), rho)
    assert prefix(Q, inv(T))
    if cubic:
        assert mul(u, u, u) == mul(w, w, w) == I
        assert Q == mul(inv(u), P, u)
    ap, am, bp, bm, cp, cm = [
        tuple(range(2 * k * j + s, 2 * k * (j + 1), 2))
        for j in range(3)
        for s in range(2)
    ]
    A = cyc(
        n,
        tuple(x for i in orbs(T)[0] for x in (ap[i], am[i])),
        *zip(bp, cp),
        *zip(bm, cm),
    )
    D = cyc(
        n,
        tuple(x for i in orbs(T)[0] for x in (cp[i], cm[i])),
        *zip(ap, bp),
        *zip(am, bm),
    )
    E0 = cyc(
        n,
        *((ap[i], am[i], cm[inv(T)[u[i]]], cp[u[i]]) for i in I),
        *((bp[i], bm[H[i]]) for i in I),
    )
    EA, ED = mul(E0, inv(A)), mul(E0, inv(D))
    assert mul(D, inv(A)) == cyc(
        n, *((ap[i], bm[inv(T)[i]], cp[i]) for i in I), *zip(am, bp, cm)
    )
    assert all(EA[i] == i for i in am) and all(ED[i] == i for i in cp)
    assert returns(EA, ap) == inv(P) and returns(EA, cp) == mul(T, H)
    assert returns(ED, cm) == Q and returns(ED, am) == inv(H)
    temp = mul(cyc(n, (bp[pin], bm[H[pin]])), E0)
    E = mul(cyc(n, (bp[pin], ap[pin])), temp)
    for R in (E0, temp, E):
        for U in (A, D):
            assert o(U, R) == 1 and plane(U, R)
    assert c(A) + c(D) + c(E) == n + 2
    # Reconstruct the input from E.
    (lone,) = [t for t in orbs(E) if len(t) == 1]
    (long,) = [t for t in orbs(E) if len(t) == 5]
    (marked,) = [t for t in long if t in bp]
    assert bp.index(marked) == pin
    back = list(E)
    back[E.index(marked)] = E[marked]
    back[marked] = lone[0]
    back[lone[0]] = marked
    assert tuple(back) == E0
    recovered = tuple(cp.index(back[back[back[i]]]) for i in ap)
    mates = tuple(bm.index(back[i]) for i in bp)
    assert recovered == u and mates == H
    assert mul(T, inv(u), T, H, u) == P
    # Read actual A,D,E classes. A- and D-small values are positive
    # single letters in y. A z-cycle has word y_(u j)^{-1}.
    labA, labD, labE = ({t: h for h in orbs(R) for t in h} for R in (A, D, E))
    valuesA = {labA[ap[0]]: ()}
    valuesD = {labD[cp[0]]: ()}
    for i in I:
        for t in labE[ap[i]]:
            if t in ap + am:
                valuesD[labD[t]] = (u[i],)
            if t in cp + cm:
                valuesA[labA[t]] = (u[i],)

    def pair(t):
        return valuesA[labA[t]] + valuesD[labD[t]]

    assert all(pair(t) == (u[i],) for i in I for t in labE[ap[i]] if t != marked)
    assert pair(marked) == (pin, pin)
    for i in I:
        if i == pin:
            continue
        t = bp[u[i]]
        assert pair(t) == (u[i], u[u[i]])
        assert pair(E[t]) == (w[P[i]], w[w[P[i]]])
    stats["lifts"] += 1
    stats["moved_pin"] += int(P[pin] != pin)


def example(stats):
    k = 7
    T = cyc(k, tuple(range(k)))
    u = cyc(k, (1, 2, 4), (3, 6, 5))
    P = cyc(k, (2, 4), (5, 6))
    w = mul(u, inv(T))
    check(u, T, P, 0, stats)
    assert k - c(u) - c(w) + 1 == 2
    # In each row, the other letter agrees on both sides in the same
    # position, permitting exactly one free group cancellation.
    names = list(range(k))
    for j in (4, 5, 3, 2, 1, 6):
        left = [names[u[j]], names[u[u[j]]]]
        right = [names[w[P[j]]], names[w[w[P[j]]]]]
        ((p, q),) = [(a, b) for a, b in zip(left, right) if a != b]
        names = [p if v == q else v for v in names]
    assert len(set(names)) == 1


def main():
    stats = Counter()
    rng = Random(119)
    for k in range(1, 7):
        I = tuple(range(k))
        T = cyc(k, I)
        choices = [P for P in permutations(I) if prefix(P, T)]
        for u in permutations(I):
            w = mul(u, inv(T))
            if mul(u, u, u) != I or mul(w, w, w) != I:
                continue
            for pin in I:
                if u[pin] != pin:
                    continue
                for P in choices:
                    if prefix(mul(inv(u), P, u), inv(T)):
                        check(u, T, P, pin, stats)
    example(stats)
    # Longer compatible families with one fixed white leaf guaranteed.
    for k in (7, 9, 11):
        I = tuple(range(k))
        for _ in range(32):
            s = list(I[1:])
            rng.shuffle(s)
            u = cyc(k, *(tuple(s[j : j + 3]) for j in range(0, len(s) - 2, 3)))
            rng.shuffle(s)
            r = [0] + s
            w = cyc(k, *(tuple(r[j : j + 3]) for j in range(0, len(r) - 2, 3)))
            T = mul(inv(w), u)
            if c(T) != 1:
                continue
            for i in I[1:]:
                check(u, T, cyc(k, (0, i)), 0, stats)
    assert stats["moved_pin"]
    print(dict(stats))


if __name__ == "__main__":
    main()
