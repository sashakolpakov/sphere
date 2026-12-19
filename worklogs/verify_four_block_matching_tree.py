"""Test the double and the alternating path inverse against literal six-word ranks."""

from itertools import product
from random import Random

from verify_doubled_triangle_mother import count, inv, mul, orbits


def rank(p, r, w):
    n = len(p)
    perm = {1: p, 2: r, 3: w, -1: inv(p), -2: inv(r), -3: inv(w)}
    pivots = {}
    for word in [(1,), (2,), (3,), (1, 3), (3, 2), (-3, -1, 2, 1, -2)]:
        left = set(range(n))
        while left:
            i = start = left.pop()
            row = 0
            while True:
                left.discard(i)
                for g in word:
                    j = perm[g][i]
                    row ^= 1 << ((abs(g) - 1) * n + (i if g > 0 else j))
                    i = j
                if i == start:
                    break
            while row:
                j = row.bit_length()
                if j not in pivots:
                    pivots[j] = row
                    break
                row ^= pivots[j]
    return len(pivots)


def path(x, y):
    (start,) = [i for i, j in enumerate(x) if i == j]
    order = [start]
    for i in range(1, len(x)):
        order.append((y if i % 2 else x)[order[-1]])
    assert len(set(order)) == len(x) and y[order[-1]] == order[-1]
    return tuple(order)


def rename(x, order):
    return mul(order, x, inv(order))


def noncrossing(w, order):
    v = rename(w, order)
    return all(not (i < j < v[i] < v[j]) for i in range(len(v)) for j in range(len(v)))


def recover(r, rp, w, s):
    # Name the two inputs independently.
    L_order = path(r, rp)
    (root,) = [i for i, j in enumerate(r) if i == j]
    D_order = [root]
    seen = {root}
    for i in D_order:
        for j in s[i], r[i]:
            if j not in seen:
                seen.add(j)
                D_order.append(j)
    D_order = tuple(D_order)
    R, Rp, W = [rename(u, L_order) for u in (r, rp, w)]
    S, H = [rename(u, D_order) for u in (s, r)]
    # No common names remain.
    on_tree = path(H, mul(inv(S), H, S))
    on_path = path(R, mul(W, Rp, W))
    decoded = rename(S, mul(inv(on_path), on_tree))
    assert mul(decoded, W) == rename(mul(s, w), L_order)


def check(r, w):
    n = len(r)
    p = tuple((i + 1) % n for i in range(n))
    rp = mul(inv(p), r, p)
    Q = mul(rp, r)
    b = count(Q)
    m = n - count(r)
    ell = n - count(w)
    lam = n - 2 * m
    eta = count(r, rp) - lam
    assert b == lam + 2 * eta
    k = count(Q, w)
    j = b - k
    s = mul(p, w)
    t = mul(inv(s), r, s)
    assert t == mul(w, rp, w)
    a = count(s, r)
    u = sum(all(r[i] != i for i in orbit) for orbit in orbits(s, r))
    X = count(r, t)
    kappa = count(r, rp, w)
    A = b - lam - eta - k + kappa
    B = X - a - kappa + 1
    assert 0 <= A <= j and B >= 0
    Shat = tuple(s) + tuple(n + i for i in inv(s))
    Rhat = tuple(n + i for i in r) + r
    assert count(mul(Rhat, Shat)) == 2 * X - lam
    assert count(Rhat, Shat) <= a + u

    gh = m + lam - count(s) - X + count(Rhat, Shat)
    assert gh >= 0
    gp = (1 + ell - count(s)) // 2
    gq = (ell - b + 2 * k - count(mul(w, Q))) // 2
    good = rank(p, r, w) == 2 * n + 1
    if b == 1:
        tree = a == 1 and count(s) == m + 1
        (qorder,) = orbits(Q)
        assert good == (
            tree
            and ell == m
            and noncrossing(w, tuple(range(n)))
            and noncrossing(w, tuple(qorder))
        )
        if good:
            recover(r, rp, w, s)
    if good:
        U = ell - m + eta
        assert gp + gq + j <= U
        assert u <= kappa - lam - m + ell <= U
        assert gh + B <= 2 * gp
        assert 2 * gh + B + 2 * gq + A <= 4 * U <= 2 * b
        return (b, gp, gq, A, B, u)
    return None


def matchings(items, n):
    if not items:
        yield tuple(range(n))
        return
    i, *others = items
    yield from matchings(others, n)
    for j in others:
        for x in matchings([t for t in others if t != j], n):
            y = list(x)
            y[i], y[j] = j, i
            yield tuple(y)


def random_matching(n, rng):
    x = list(range(n))
    sites = rng.sample(x, 2 * rng.randrange(n // 2 + 1))
    for i, j in zip(sites[::2], sites[1::2]):
        x[i], x[j] = j, i
    return tuple(x)


def main():
    rng = Random(345)
    results = []
    for n in range(1, 7):
        for r, w in product(matchings(list(range(n)), n), repeat=2):
            results.append(check(r, w))
    for n in range(7, 33):
        for _ in range(20):
            results.append(check(random_matching(n, rng), random_matching(n, rng)))
        if n % 2:
            r = tuple([0] + [i + 1 if i % 2 else i - 1 for i in range(1, n)])
            p = tuple((i + 1) % n for i in range(n))
            results.append(check(r, mul(inv(p), r, p)))
            assert results[-1][0] == 1
    print(
        f"Checked {len(results)} ranks, {sum(bool(x and x[0] == 1) for x in results)} path inverses."
    )


if __name__ == "__main__":
    main()
