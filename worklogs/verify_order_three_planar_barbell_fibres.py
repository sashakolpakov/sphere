"""Construct the two-bank order-three ambiguity and check the true barbell rows."""

from random import Random

from verify_four_comparisons_for_paired_doublets import compose, cycles, inverse


def planted(vertices, rng):
    n = 5 * vertices
    p = [i - i % 5 + (i + 2) % 5 for i in range(n)]
    rotation = [i - i % 5 + (i + 1) % 5 for i in range(n)]
    path = list(range(n))
    for j in range(vertices - 1):
        a, b = 5*j + 1, 5*(j + 1)
        path[a], path[b] = b, a
    (rim,) = cycles(compose(path, rotation))
    free = [a for a in rim if path[a] == a]
    k, *free = free
    t = (len(free) // 4) * 2
    left, right = free[:t], free[t:2*t]
    while True:
        rng.shuffle(right)
        b = path.copy()
        for a, c in zip(left, right):
            b[a], b[c] = c, a
        if len(cycles(compose(b, rotation))) == 1:
            return p, b, k


def rows(p, b, k):
    n = len(p)
    p2 = compose(p, p)
    p3 = compose(p, p2)
    s, v = compose(b, p3), compose(b, p2)
    assert len(cycles(s)) == len(cycles(v)) == 1
    role = [5, 6, 0, 3, 1, 2, 4, 7]
    advance = [p, p, s, s, inverse(p), inverse(p), v, v]
    x0 = [role[r]*n + advance[r][i] for r in range(8) for i in range(n)]
    y = [r*n + i for r in (4, 6, 2, 0, 3, 1, 5, 7) for i in range(n)]
    g = list(range(8*n))
    for a, c in zip((0, 4, 3, 7), (4, 3, 7, 0)):
        g[a*n + k] = c*n + k
    x = compose(g, x0)
    j = [(r ^ 1)*n + i for r in range(8) for i in range(n)]
    assert len(cycles(x)) == 1 and b[k] == k
    assert compose(compose(x, compose(j, inverse(x))), compose(y, compose(j, inverse(y)))) == j
    assert compose(y, compose(y, y)) == list(range(8*n))
    return x0, x, y, j


def barbell(x, y):
    t = compose(inverse(x), y)
    return t, compose(inverse(t), compose(y, t))


def binary_rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            k = v.bit_length()
            if k not in pivots:
                pivots[k] = v
                break
            v ^= pivots[k]
    return len(pivots)


def binary_nullspace(rows, n):
    pivots = {}
    for v in rows:
        while v:
            k = v.bit_length() - 1
            if k not in pivots:
                pivots[k] = v
                break
            v ^= pivots[k]
    for j in range(n):
        if j not in pivots:
            v = 1 << j
            for k in sorted(pivots):
                if (v & pivots[k]).bit_count() % 2:
                    v |= 1 << k
            yield v


def validate(p, b, k):
    n = len(p)
    x0, x, y, j = rows(p, b, k)
    t0, z0 = barbell(x0, y)
    t, z = barbell(x, y)
    assert len(cycles(compose(z0, x0))) == 4*n + 2
    assert len(cycles(z)) == 4*n and len(cycles(compose(z, x))) == 4*n + 1
    assert sum(a != c for a, c in zip(t, t0)) <= 4
    assert sum(a != c for a, c in zip(z, z0)) <= 8
    for partner in (y, compose(j, compose(y, j))):
        tp, zp = barbell(x, partner)
        assert zp == z
        rank = binary_rank((1 << i) ^ (1 << tp[i]) ^ (1 << zp[i]) for i in range(8*n))
        assert 8*n - rank >= len(cycles(b)) - len(cycles(p)) - 12

    # Decode p^2 and b from the two numerical lists and Y, given their starts.
    circle = [k]
    for _ in range(8*n - 1):
        circle.append(x[circle[-1]])
    red, blue = circle[:3*n:3], circle[3*n:6*n:3]
    registry = [blue.index(y[a]) for a in red]
    blue_second = circle[3*n + 1:6*n:3]
    p2 = [registry.index(blue_second.index(y[x[a]])) for a in red]
    decoded = compose(p2, compose(p2, p2))
    assert [red[c] for c in decoded] == [p[a] for a in red]

    # Impose b-invariance and one p-norm per orbit and test the displayed heights.
    pp = [list(range(n))]
    for _ in range(4):
        pp.append(compose(p, pp[-1]))
    norms = [sum(1 << j for j in c) for c in cycles(p)]
    domain = binary_nullspace(norms + [(1 << i) ^ (1 << b[i]) for i in range(n)], n)
    dimension = 0
    for vector in domain:
        dimension += 1
        h = [[0]*n for _ in range(8)]
        h[4] = [(vector >> i) & 1 for i in range(n)]
        for i in range(n):
            h[5][i] = h[4][b[pp[4][i]]] ^ h[4][p[i]]
        for i in range(n):
            h[6][i] = h[5][i] ^ h[5][pp[4][i]]
            h[1][i] = h[5][pp[4][i]]
        for i in range(n):
            h[0][i] = h[6][pp[3][b[i]]]
            h[3][i] = h[4][b[pp[3][i]]] ^ h[6][p[i]]
        flat = sum(h, [])
        assert all(flat[i] ^ flat[t0[i]] == flat[z0[i]] for i in range(8*n))
    return dimension


if __name__ == "__main__":
    rng = Random(2518)
    for vertices in (2, 3, 5, 8, 13, 21):
        p, b, k = planted(vertices, rng)
        d = validate(p, b, k)
        print(f"{8*len(p)} sites, both switched native charts plane, "
              f"{d} pre-seam binary characters verified")
