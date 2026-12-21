"""Check reading-arbitrary-factor-assignments-on-one-block-of-the-cubic-mother.md."""

from itertools import product
from random import Random

from verify_complete_fold_lifts import complete, lift2
from verify_transport_folds import inverse as inv
from verify_transport_folds import multiply as mul
from verify_transport_folds import (
    permutation,
    plane,
    reduce_word,
    rows,
)


def network(h, order):
    def u(i):
        return i

    def v(i):
        return h + 1 + 2 * (h - i)

    def m(i):
        return v(i) + 1

    def p(i):
        return 3 * h + 3 + 2 * (i - 1)

    def r(i):
        return p(i) + 1

    end = 6 * h + 3

    def s(i):
        return end - 1 - order.index(i)

    ids = list(range(1, h + 1))
    t = permutation(
        (0, end) + tuple(t for i in order for t in (p(i), m(i))),
        *((u(i), s(i), v(i), r(i)) for i in ids),
        (3 * h + 1, 3 * h + 2),
    )
    k = permutation(
        *[(i,) for i in range(h + 1)],
        tuple(range(h + 1, 3 * h + 2)),
        tuple(range(3 * h + 2, end + 1)),
    )
    return mul(k, inv(t)), t


def order(h):
    return [*range(h - 1, 0, -2), *range(1 + (h + 1) % 2, h + 1, 2)]


def data(h, f):
    d = len(f)
    n = 2 * d
    a = tuple((j + 1) % d for j in range(d)) + tuple(range(d, n))
    factors = tuple(
        tuple((j + d) % n if f[j % d] == i else j for j in range(n))
        for i in range(1, h + 1)
    )
    x = tuple(range(n))
    for p in factors:
        x = mul(p, mul(a, x))
    centres = x
    for _ in range(h):
        centres = mul(inv(a), centres)
    read = [None] * d
    for orbit in rows(centres):
        (r,) = [i for i in orbit if i < d]
        for j in orbit:
            if j >= d:
                read[j - d] = (j - r - 1) % d + 1
    assert tuple(read) == f
    ell = tuple(d + i for i in range(d)) + tuple((i - 1) % d for i in range(d))
    assert len(rows(ell)) == 1
    return (a, *factors, x), ell


def check(h, f, s, t):
    ps, ell = data(h, f)
    x = ps[-1]
    n = len(x)
    y = 3 * h + 2
    z = y - 1
    sh, th = lift2(s, t, ps, {t[-1]: inv(ell)})
    assert plane(sh, mul(th, th))
    assert complete(sh, th)
    assert len(rows(th)) == n * (h + 2)
    assert tuple(th[z * n + j] - y * n for j in range(n)) == x
    k = mul(sh, th)
    assert len(rows(k)) == n * (h + 2) + 1

    for j, l in enumerate(x):
        for start, want in (
            (z * n + j, (n + j + 1, -l - 1, j + 1)),
            (y * n + l, (-n - j - 1, -j - 1, ell[l] + 1)),
        ):
            a = start
            w = []
            while True:
                role, r = divmod(a, n)
                b = th[a] % n
                if role == z:
                    w.append(n + r + 1)
                elif role == y:
                    w.append(-n - b - 1)
                else:
                    w.extend((-r - 1, b + 1))
                a = k[a]
                if a == start:
                    break
            assert reduce_word(w) == reduce_word(want)


def main():
    rng = Random(12)
    for h in (4, 6, 8, 10, 20, 50, 100):
        s, t = network(h, order(h))
        sd = mul(s, mul(t, t))
        assert len(rows(sd)) == len(rows(s)) == 2 * h + 1
        assert plane(s, mul(t, t)) and complete(s, t)
        assert len(rows(mul(s, t))) == len(rows(t)) + 1 == h + 3
        if h == 4:
            distinct = set()
            for f in product(range(1, h + 1), repeat=h):
                ps, _ = data(h, f)
                distinct.add(ps[-1])
                check(h, f, s, t)
            assert len(distinct) == h**h
        if h <= 10:
            check(h, tuple(range(1, h + 1)), s, t)
            check(h, (1,) * h, s, t)
            check(h, tuple(rng.randint(1, h) for _ in range(h + 3)), s, t)
        data(h, tuple(rng.randint(1, h) for _ in range(2 * h + 1)))
    print(
        "Base folds, lift cycle counts, assignment recovery and potential words passed"
    )


if __name__ == "__main__":
    main()
