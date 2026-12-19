"""Check the two-layer involution identities directly, with no group packages."""

from itertools import permutations
from random import Random


def product(*factors):
    result = factors[-1]
    for p in factors[-2::-1]:
        result = tuple(p[i] for i in result)
    return result


def inverse(p):
    back = [0] * len(p)
    for i, j in enumerate(p):
        back[j] = i
    return tuple(back)


def components(*perms):
    seen = set()
    out = []
    for i in range(len(perms[0])):
        if i in seen:
            continue
        part = [i]
        seen.add(i)
        for j in part:
            for p in perms:
                if p[j] not in seen:
                    seen.add(p[j])
                    part.append(p[j])
        out.append(part)
    return out


def cycles(p):
    return len(components(p))


def polygons(p, q):
    return [part for part in components(p, q)
            if all(p[i] != i and q[i] != i for i in part)]


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            lead = row.bit_length()
            if lead not in pivots:
                pivots[lead] = row
                break
            row ^= pivots[lead]
    return len(pivots)


def check(a, c, t, *, four_readings=True, require_pass=True):
    m = len(a)
    ident = tuple(range(m))
    ti = inverse(t)
    ap = product(t, a, ti)
    p, q = product(c, ap, c), product(a, c, a)
    if len(components(p, q, t)) != 1:
        return None
    k, r, V = m - cycles(p), m - cycles(q), cycles(t)
    if V + cycles(product(q, p, t)) != k + r + 2:
        return None
    assert k == m - cycles(a) and r == m - cycles(c)

    def swap_layers(low, high):
        return tuple(m + i for i in low) + high

    Y = p + tuple(m + i for i in q)
    Z = swap_layers(ident, t)
    K = swap_layers(a, product(c, t))
    assert product(K, K) == product(Y, K, Z)
    assert cycles(Y) + cycles(Z) + cycles(product(inverse(Y), Z)) == 2 * m + 2
    assert len(components(Y, Z)) == 1
    native = [(1 << i) ^ (1 << K[i]) ^ (1 << Z[i]) for i in range(2 * m)]
    u = [1 << i for i in ident]
    v = [1 << (m + i) for i in ident]
    reduced = [u[i] ^ v[i] ^ v[c[i]] for i in ident]
    reduced.extend(v[i] ^ u[t[i]] ^ u[t[a[i]]] for i in ident)
    assert rank(native) == rank(reduced)

    d0 = len(polygons(p, q))
    b, bb = k - d0, r - d0
    w = m - cycles(product(q, p))
    assert w == b + bb and k - V <= b - 1
    E, C = components(a, t), components(a, q)
    g = sum(all(a[i] != i for i in part) for part in E)
    o = len(E) - g
    f = m - k - r
    polys = polygons(a, q)
    d = len(polys)
    assert len(C) == d + f
    d3 = sum(len(part) % 6 == 0 for part in polys)
    ell = sum(len(part) % 3 == 0 and part not in polys for part in C)
    L = 2 * d3 + ell

    H = [u[i] ^ u[a[i]] for i in ident]
    H.extend(sum(u[i] for i in part) for part in components(t))
    assert m - rank(H) == m - k - V + g
    passes = rank(native) == 2 * m
    if require_pass and not passes:
        return None
    if passes:
        assert g <= d + b

    R = product(a, q)
    app = product(c, q, c)
    assert app == product(R, R, R, R, q)
    assert len(polygons(a, app)) == d + L
    assert len(components(a, app)) == f + d + L
    P = len(polygons(a, ap))
    assert P >= d + L - bb
    common = tuple(ap[i] if ap[i] == app[i] else i for i in ident)
    parts = components(a, common)
    s0 = len(parts) - len(components(a, app))
    assert 0 <= s0 <= w

    e_index = {i: ix for ix, part in enumerate(E) for i in part}
    c_index = {i: ix + len(E) for ix, part in enumerate(C) for i in part}
    incidence = [(1 << e_index[part[0]]) ^ (1 << c_index[part[0]])
                 for part in parts]
    j = len(components(a, q, t))
    assert j <= b + 1
    beta = len(parts) - rank(incidence)
    assert beta == L + s0 - g - o + j

    hat_a = swap_layers(a, a)
    hat_t = t + tuple(m + i for i in ti)
    e = len(components(hat_a, hat_t))
    defect = 2 * m + 2 * e - cycles(hat_t) - cycles(hat_a) - cycles(product(hat_t, hat_a))
    assert defect >= 0 and defect % 2 == 0
    G = defect // 2
    assert e <= 2 * g + o and P + G == k - V + e
    if passes:
        assert G + beta <= g - d + b + bb + s0 + j - 1 <= 4 * w
        if not w:
            assert G == beta == 0 and j == 1
    if four_readings and passes:
        B = product(K, inverse(Z))
        Kr = product(B, inverse(Z))
        Yr = product(Kr, B, inverse(Kr))
        assert product(Yr, inverse(Z)) == product(B, inverse(product(Y, Z)), B)
        for left, right, clock in ((a, c, t), (ap, c, ti)):
            swapped = product(inverse(clock), right, clock)
            assert check(swapped, left, clock, four_readings=False) is not None
        assert check(ap, c, ti, four_readings=False) is not None
    return w, G, beta, d, ell


def empty_word(letters):
    stack = []
    for letter in letters:
        if letter == 0:
            continue
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return not stack


def check_embedding(y0, z0, d):
    """Read the exact signed rows in the original and lifted mother."""
    n = len(d)
    m = 3 * n
    sites = tuple(range(n))
    x0 = inverse(z0)
    assert len(components(y0, z0)) == 1
    assert cycles(y0) + cycles(z0) + cycles(product(inverse(y0), z0)) == n + 2

    def pair(source, target, perm):
        out = list(range(m))
        for i in sites:
            first, second = source * n + i, target * n + perm[i]
            out[first], out[second] = second, first
        return tuple(out)

    t = tuple(2 * n + x0[i] for i in sites) + tuple(n + y0[i] for i in sites) + sites
    ti = inverse(t)
    p, q = pair(1, 2, sites), pair(0, 2, sites)
    A, C = pair(0, 1, d), pair(2, 1, d)
    F = product(t, A, ti)
    assert product(A, C, A) == q
    assert tuple(A[i] - n for i in sites) == d
    assert len(components(p, q, t)) == 1
    assert cycles(t) + cycles(product(q, p, t)) == 2 * n + 2
    square = product(d, d) == product(y0, d, z0)
    assert (product(C, F, C) == p) == square
    if not square:
        return
    assert F == pair(2, 1, product(d, d))

    # Substitute the letters into g_s g_{Ks} g_{Zs}^{-1} in that order.
    u, v = [0] * m, [0] * m
    for i in sites:
        v[i], v[n + d[i]] = i + 1, -(i + 1)
        u[2 * n + i], u[n + d[i]] = i + 1, -(i + 1)
    Z = tuple(m + i for i in range(m)) + t
    K = tuple(m + A[i] for i in range(m)) + product(C, t)
    h = u + v
    g = [h[j] for j in Z]
    native = [(g[i], g[K[i]], -g[Z[i]]) for i in range(2 * m)]
    zi = inverse(Z)
    for j in range(m):
        assert empty_word(native[zi[j]])
        if j >= 2 * n:
            assert empty_word(native[zi[m + j]])
    for i in sites:
        left, right, result = x0[i] + 1, d[x0[i]] + 1, i + 1
        assert native[zi[m + i]] == (result, -right, -left)
        assert native[zi[m + n + d[i]]] == (-result, left, right)

    G = cycles(product(inverse(y0), z0)) - 1
    middle = n - cycles(d)
    readings = (
        (A, C, t, n),
        (product(ti, C, t), A, t, middle),
        (F, C, ti, middle),
        (product(t, C, ti), F, ti, n),
    )
    for a, c, clock, beta in readings:
        data = check(a, c, clock, four_readings=False, require_pass=False)
        assert data[:3] == (2 * n, G, beta)


def check_joined_choices():
    y = (1, 3, 4, 0, 2, 6, 7, 5)
    z = (2, 1, 0, 3, 5, 4, 6, 7)
    choices = ((1, 5, 7, 0, 2, 6, 4, 3), (1, 2, 4, 7, 3, 6, 0, 5))
    for count in range(1, 4):
        n = 8 * count
        base_y = tuple(8 * j + i for j in range(count) for i in y)
        base_z = tuple(8 * j + i for j in range(count) for i in z)
        switch = list(range(n))
        for i in range(5, n - 8, 8):
            switch[i], switch[i + 3] = switch[i + 3], switch[i]
        common = set()
        for mask in range(1 << count):
            d = tuple(8 * j + i for j in range(count) for i in choices[(mask >> j) & 1])
            y0 = product(base_y, d, switch, inverse(d))
            z0 = product(switch, base_z)
            common.add((y0, z0))
            assert cycles(d) == cycles(product(inverse(y0), z0)) == count
            assert product(d, d) == product(y0, d, z0)
            check_embedding(y0, z0, d)
        assert len(common) == 1


def main():
    checks = set()
    for m in range(1, 5):
        perms = list(permutations(range(m)))
        for y0 in perms:
            for z0 in perms:
                if len(components(y0, z0)) != 1:
                    continue
                if cycles(y0) + cycles(z0) + cycles(product(inverse(y0), z0)) != m + 2:
                    continue
                for d in perms:
                    check_embedding(y0, z0, d)
        matchings = [p for p in perms if p == inverse(p)]
        for a in matchings:
            for c in matchings:
                for t in perms:
                    checks.add(check(a, c, t))
    rng = Random(623481)

    def matching(n):
        order = rng.sample(range(n), n)
        p = list(range(n))
        for i in range(0, 2 * rng.randint(0, n // 2), 2):
            v, w = order[i:i + 2]
            p[v], p[w] = w, v
        return tuple(p)

    for m in range(5, 14):
        for _ in range(1200):
            a, c = matching(m), matching(m)
            t = tuple(rng.sample(range(m), m))
            checks.add(check(a, c, t))
    checks.discard(None)
    assert any(w == 0 for w, *_ in checks)
    assert any(w > 0 for w, *_ in checks)
    assert any(G + beta > 0 for w, G, beta, *_ in checks)
    check_joined_choices()
    print("Two-layer roots, native ranks, common pieces and doubled Euler identities agree.")
    print("Universal embedding, ordered nonabelian rows and four defect formulas agree.")


if __name__ == "__main__":
    main()
