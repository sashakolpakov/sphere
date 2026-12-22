"""Verify the half-prefix cycle test by word cancellation and free rank."""

from collections import Counter
from itertools import permutations, product

from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane
from verify_two_prefixes_one_cubic_pin import check, prefix


def verify(u, T, P, stats):
    k = len(P)
    I = tuple(range(k))
    w = mul(u, inv(T))
    h = mul(inv(P), w, P, inv(u))
    A = mul(inv(u), w, P)
    B = mul(u, inv(w), P)
    G = mul(u, B, inv(u))
    assert mul(A, inv(B)) == mul(inv(u), T, u)
    assert G == mul(A, h)
    assert c(A) == c(B) == (k + 1) // 2
    assert o(A, B) == 1
    r = o(A, G)
    assert (r == 1) == (c(h) == 1)
    check(u, T, P, 0, stats)
    rows = {i: ((u[i], u[u[i]]), (w[P[i]], w[w[P[i]]])) for i in I if i}
    names = list(I)
    active = set(rows)
    while active:
        for i in sorted(active):
            x, y = rows[i]
            diff = [
                (names[p], names[q])
                for p, q in zip(x, y, strict=True)
                if names[p] != names[q]
            ]
            if len(diff) > 1:
                continue
            if diff:
                a, b = diff[0]
                names = [a if v == b else v for v in names]
            active.remove(i)
            break
        else:
            raise AssertionError((u, P, rows))
    assert len(set(names)) == r
    for orbit in orbs(A, G):
        assert len({names[u[i]] for i in orbit}) == 1
    stats["nonzero free rank" if r > 1 else "pass"] += 1
    for x, y in ((u, w), (w, u)):
        if mul(x, P) != mul(P, x):
            continue
        assert mul(P, P) == I and r == 1
        t = mul(x, P)
        assert mul(t, t, t) == P and plane(y, t) and o(y, t) == 1
        stats["automatic"] += 1


def main():
    stats = Counter()
    for k in (1, 3, 5, 7):
        I = tuple(range(k))
        T = cyc(k, I)
        L = inv(T)
        options = [P for P in permutations(I) if 2 * c(P) == k + 1 and prefix(P, T)]
        for s in permutations(I[1:]):
            u = (0,) + s
            w = mul(u, L)
            if any(mul(p, p, p) != I for p in (u, w)):
                continue
            for P in options:
                if prefix(mul(inv(u), P, u), L):
                    verify(u, T, P, stats)
    I = tuple(range(7))
    u = tuple(2 * i % 7 for i in I)
    w = tuple((2 * i - 2) % 7 for i in I)
    for P, expected in [(tuple((t - i) % 7 for i in I), 1) for t in (0, 4)] + [
        (cyc(7, (1, 2, 3), (4, 6)), 3)
    ]:
        assert prefix(P, T) and prefix(mul(inv(u), P, u), L)
        assert c(mul(inv(P), w, P, inv(u))) == expected
        # Independently test the original presentation in a nonabelian target.
        S = list(permutations(range(3)))
        count = 0
        for tail in product(S, repeat=6):
            y = (S[0],) + tail
            count += all(
                mul(y[u[i]], y[u[u[i]]]) == mul(y[w[P[i]]], y[w[w[P[i]]]])
                for i in I[1:]
            )
        A = mul(inv(u), w, P)
        H = mul(inv(P), w, P, inv(u))
        assert count == 6 ** (o(A, H) - 1)
        stats["noncommutative assignments"] += 6**6
    print(stats)


if __name__ == "__main__":
    main()
