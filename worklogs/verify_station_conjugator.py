"""Check the station action, including arbitrary permutations and identified letters."""

from random import Random

from verify_double_coset_paths import clock, count, cycles, inv, mul, perm, rank

rng = Random(98731)


def sample(m):
    # Generate the four factors as runs of a shortest word on a path.
    s = clock(m)
    order = list(range(m - 1))
    rng.shuffle(order)
    length = rng.randrange((m - 1) // 2 + 1)
    first = [i for i in range(0, 2 * length, 2)]
    second = [i + 1 for i in first]
    rest = order.copy()
    rest = [i for i in rest if i >= 2 * length]
    cut = rng.randrange(len(rest) + 1)

    def block(row):
        t = perm(m)
        for i in row:
            t = mul(t, perm(m, (i, i + 1)))
        return t

    parts = [block(row) for row in [rest[:cut], rest[cut:], first, second]]
    tour = next(cycles(mul(*parts)))
    assert len(tour) == m
    ell, theta, rho, z = [mul(inv(tour), p, tour) for p in parts]
    gamma = inv(z)
    assert sum(map(count, [rho, gamma, theta, ell])) == 3 * m + 1
    assert mul(ell, theta, rho, z) == s
    dest = list(cycles(gamma))
    rng.shuffle(dest)
    g = [None] * m
    for a in cycles(rho):
        b = next(x for x in dest if len(x) == len(a))
        dest.remove(b)
        rng.shuffle(b)
        for i, j in zip(a, b):
            g[i] = j
    g = tuple(g)
    h = mul(rho, inv(g))
    k = mul(inv(g), inv(theta), inv(rho))
    assert mul(g, h) == gamma and mul(s, gamma, g, k) == ell
    return g, h, k


def check(g, h, k):
    m = len(g)
    f = mul(h, g)
    x, y = [], []
    blocks = []
    n = 0
    for _ in range(m):
        a, b = rng.randrange(5), rng.randrange(5)
        x.append(list(range(n, n + a)))
        n += a
        y.append(list(range(n + 2, n + 2 + b)))
        c3, b2, b3, c1, b1, c2 = n, n + 1, n + b + 2, n + b + 3, n + b + 4, n + b + 5
        blocks.extend([x[-1] + [c3], [b2] + y[-1] + [b3, c1], [b1, c2]])
        n += 6 + b
    p = perm(n, *blocks)
    H = clock(n)
    q = mul(inv(H), p)
    U = [None] * n
    c1, c2, c3 = [[blocks[3 * i + t][-1] for i in range(m)] for t in [1, 2, 0]]
    b1, b2, b3 = [
        [blocks[3 * i + t][u] for i in range(m)] for t, u in [(2, 0), (1, 0), (1, -2)]
    ]
    pending = []
    for j in range(m):
        for s, t, r in [
            (c1, b1, g),
            (b2, c2, g),
            (b3, c1, g),
            (c2, b2, h),
            (b1, c3, h),
            (c3, b3, k),
        ]:
            U[s[j]] = t[r[j]]
        pending += [(0, t) for t in x[j] + y[j]]
        pending += [(1, t) for t in x[inv(k)[j]][::-1] + y[inv(g)[j]][::-1]]
    while pending:
        j = rng.choice(
            [i for i, (b, t) in enumerate(pending) if b != pending[i - 1][0]]
        )
        (_, u), (_, v) = sorted([pending[j], pending[j - 1]])
        U[v] = u
        del pending[j]
        del pending[j - 1]
    U = tuple(U)
    R = mul(U, p, inv(U))
    for a in [p, R]:
        assert count(a) + count(mul(inv(a), H)) == n + 1

    names = {j: t + 1 for row in cycles(f) for t in [min(row)] for j in row}
    vals = {}
    for j in range(m):
        for row, w in zip(
            blocks[3 * j : 3 * j + 3], [-names[k[j]], names[j], -names[h[j]]]
        ):
            vals.update(dict.fromkeys(row, w))
    for j in range(m):
        for t in x[j] + y[j]:
            assert vals[t] == (-names[k[j]] if t in x[j] else names[j])
    beta = mul(inv(q), U)
    active = set(c1 + c2 + c3)
    rows = []
    for a in [U, beta]:
        for row in cycles(a):
            d = [t + 1 for t in row if t in active]
            if d:
                assert len(row) == 2 * len(d)
                assert all(vals[a[t - 1]] == -vals[t - 1] for t in d)
                rows.append(d)
            else:
                assert all(a[t] == U[t] for t in row)
    assert len(rows) == 3 * m + 1 and rank(rows) == 3 * m


if __name__ == "__main__":
    for m in range(1, 31):
        for _ in range(15):
            check(*sample(m))
    print("Verified the four factors, request order, centre tree and station labels.")
