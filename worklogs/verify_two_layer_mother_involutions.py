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


def check(a, c, t, *, four_readings=True):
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
    if rank(native) != 2 * m:
        return None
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
    assert G + beta <= g - d + b + bb + s0 + j - 1 <= 4 * w
    if not w:
        assert G == beta == 0 and j == 1
    if four_readings:
        B = product(K, inverse(Z))
        Kr = product(B, inverse(Z))
        Yr = product(Kr, B, inverse(Kr))
        assert product(Yr, inverse(Z)) == product(B, inverse(product(Y, Z)), B)
        for left, right, clock in ((a, c, t), (ap, c, ti)):
            swapped = product(inverse(clock), right, clock)
            assert check(swapped, left, clock, four_readings=False) is not None
        assert check(ap, c, ti, four_readings=False) is not None
    return w, G, beta, d, ell


def main():
    checks = set()
    for m in range(1, 5):
        perms = list(permutations(range(m)))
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
    print("Two-layer roots, native ranks, common pieces and doubled Euler identities agree.")


if __name__ == "__main__":
    main()
