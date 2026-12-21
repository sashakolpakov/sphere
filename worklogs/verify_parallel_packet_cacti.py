"""Check the parallel-packet group elimination, tree criterion and order bound."""

from collections import Counter
from itertools import pairwise, permutations, product
from random import Random

from verify_two_hub_rotations import c, check_general, cyc, inv, mul, o


def det(rows):
    rows = [row[:] for row in rows]
    div = sign = 1
    n = len(rows)
    for i in range(n - 1):
        j = next((j for j in range(i, n) if rows[j][i]), None)
        if j is None:
            return 0
        if i != j:
            sign = -sign
            rows[i], rows[j] = rows[j], rows[i]
        for j in range(i + 1, n):
            for h in range(i + 1, n):
                rows[j][h] = (rows[i][i] * rows[j][h] - rows[i][h] * rows[j][i]) // div
        div = rows[i][i]
    return sign * rows[-1][-1]


def tree(rows, rng):
    a, b = [[]], [[]]
    a[0].append(0)
    b[0].append(0)
    for i in range(1, len(rows)):
        left, right = (a, b) if rng.randrange(2) else (b, a)
        rng.choice(left).append(i)
        right.append([i])
    for z in a + b:
        rng.shuffle(z)
    m = sum(map(len, rows))
    p = cyc(m, *[sum((rows[i] for i in z), ()) for z in a])
    q = cyc(m, *[sum((rows[i][::-1] for i in z), ()) for z in b])
    return p, q


def reduced(rows, sigma):
    n = len(rows)
    labels = {j: i for i, row in enumerate(rows) for j in row}
    src = [labels[i] for i in range(len(sigma))]
    dst = [labels[j] for j in inv(sigma)]
    m = [[0] * n for _ in range(n)]
    for a, b in zip(src, dst):
        m[a][a] += 1
        m[a][b] += 1
    left = set(range(len(src)))
    cycles = []
    while left:
        walk = []
        positions = {}
        cur = src[min(left)]
        while cur not in positions:
            positions[cur] = len(walk)
            j = next(j for j in left if src[j] == cur)
            walk.append(j)
            cur = dst[j]
        z = walk[positions[cur] :]
        left.difference_update(z)
        cycles.append(z)
    rho = inv(cyc(len(src), *cycles))
    packet = cyc(len(src), *rows)
    passes = (
        o(rho, packet) == 1
        and c(rho) + n == len(src) + 1
        and sum(len(z) % 2 for z in cycles) == 1
    )
    assert passes == (det(m) == 2)
    return src, dst, rho if passes else None


def group(rows, p, q, sigma, src, dst, passes):
    # Enumerate the exact reduced solutions over S3, then reconstruct all columns.
    one = tuple(range(3))
    S = list(permutations(one))
    m = len(p)
    ip, iq = inv(p), inv(q)
    sols = set()
    for h in product(S, repeat=len(rows)):
        if any(
            mul(one, *(g for i in row for g in (h[src[i]], h[dst[i]]))) != one
            for row in rows
        ):
            continue
        s, t = [None] * m, [None] * m
        j = rows[0][-1]
        s[j] = one
        # Exterior traversal.
        first = {row[0] for row in rows}
        last = {row[-1] for row in rows}
        for _ in range(len(rows)):
            assert j in last
            t[iq[j]] = mul(inv(h[src[j]]), s[j])
            j = iq[j]
            assert j in first
            s[ip[j]] = mul(h[src[j]], t[j])
            j = ip[j]
        assert s[rows[0][-1]] == one
        for row in rows:
            for i in row[::-1]:
                w = mul(h[dst[i]], s[i])
                if i == row[0]:
                    assert w == t[i]
                else:
                    t[i] = w
                    s[ip[i]] = mul(h[src[i]], w)
        vals = [mul(t[i], inv(s[i])) for i in range(m)]
        assert all(
            s[ip[i]] == mul(vals[sigma[i]], t[i])
            and t[iq[i]] == mul(inv(vals[sigma[i]]), s[i])
            for i in range(m)
        )
        sols.add((tuple(s), tuple(t)))
    if passes:
        assert len(sols) == 4
    if m <= 3:
        raw = set()
        for z in product(S, repeat=2 * m - 1):
            d = list(z)
            d.insert(rows[0][-1], one)
            s, t = tuple(d[:m]), tuple(d[m:])
            vals = [mul(t[i], inv(s[i])) for i in range(m)]
            if all(
                s[ip[i]] == mul(vals[sigma[i]], t[i])
                and t[iq[i]] == mul(inv(vals[sigma[i]]), s[i])
                for i in range(m)
            ):
                raw.add((s, t))
        assert raw == sols


def verify(rows, p, q, sigma, stats):
    stats["total"] += 1
    m = len(p)
    r = len(rows)
    j = cyc(m, *rows)
    assert o(p, q) == 1 and c(p) + c(q) == r + 1 and c(mul(p, q)) == m - r + 1
    src, dst, rho = reduced(rows, sigma)
    if m <= 3 or r <= 4 and stats["total"] % 29 == 0:
        group(rows, p, q, sigma, src, dst, rho is not None)
        stats["groups"] += 1
    if rho is None:
        return
    stats["order two"] += 1
    phi = mul(inv(rho), sigma)
    b = m - c(phi)
    assert c(sigma) == m - r + 1 - b and c(mul(sigma, sigma)) == 2 * c(sigma) - 1
    assert all(src[i] == src[t] for i, t in enumerate(phi))
    a = mul(j, rho)
    k0 = mul(j, rho, inv(j), rho)
    k = mul(j, sigma, inv(j), sigma)
    assert c(k0) == 1 and k == mul(a, phi, inv(a), k0, phi)
    r1 = mul(p, inv(j))
    b1 = mul(q, j)
    t = mul(j, sigma)
    b2 = mul(t, b1, inv(t))
    z = mul(p, sigma, q, sigma)
    assert z == mul(r1, b2, k)
    assert c(z) <= c(k) + r - 1 <= 2 * b + r
    if c(z) != 2 * b + r:
        return
    assert c(mul(k0, phi)) == 1 + b
    assert c(mul(b2, k)) == c(k) + m - c(b2)
    stats["cycle equality"] += 1
    if sigma != inv(sigma):
        stats["nonsymmetric"] += 1
    if stats["cycle equality"] < 15 or stats["cycle equality"] % 100 == 0:
        g = tuple((i + m) % (2 * m) for i in range(2 * m))
        v = p + tuple(m + i for i in q)
        tau = sigma + tuple(m + i for i in sigma)
        f = mul(g, v)
        L = mul(g, tau)
        assert c(f) + c(g) + c(v) == 2 * m + 2
        assert c(L) + c(mul(L, v)) + c(v) == 2 * m + 2
        check_general(f, g, tau, g)


def main():
    rng = Random(401)
    stats = Counter()
    for m in range(1, 6):
        for cuts in product((False, True), repeat=m - 1):
            bounds = [0] + [i + 1 for i, x in enumerate(cuts) if x] + [m]
            rows = [tuple(range(i, k)) for i, k in pairwise(bounds)]
            p, q = tree(rows, rng)
            for sigma in permutations(range(m)):
                verify(rows, p, q, sigma, stats)
    # Arbitrarily joined even cycles with one odd cycle in the incidence tree.
    for _ in range(100):
        start = 1 + 2 * rng.randrange(3)
        edges = [list(range(start))]
        n = start
        packets = [[i] for i in range(start)]
        for _ in range(1 + rng.randrange(5)):
            length = 2 + 2 * rng.randrange(3)
            edges.append(list(range(n, n + length)))
            rng.choice(packets).append(n)
            packets.extend([j] for j in range(n + 1, n + length))
            n += length
        rows = [tuple(x) for x in packets]
        p, q = tree(rows, rng)
        rho = cyc(n, *edges)
        phi = cyc(n, *[rng.sample(row, len(row)) for row in rows])
        verify(rows, p, q, mul(rho, phi), stats)
    print(dict(stats))
    assert stats["nonsymmetric"]


if __name__ == "__main__":
    main()
