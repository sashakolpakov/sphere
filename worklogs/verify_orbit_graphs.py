"""Check propagation and the characteristic obstruction on six packets."""

from itertools import combinations, permutations

from verify_higher_roots import det
from verify_quarter_returns import ranks
from verify_ternary_cubic import cycles, inv, mul


def bind(n, pairs):
    out = list(range(n))
    for i, j in pairs:
        x, y = out[i], out[j]
        if x != y:
            out = [x if a == y else a for a in out]
    return out


def fixture():
    roles = [
        r
        for r in permutations(range(4))
        if sum(i > j for i, j in combinations(r, 2)) % 2 == 0
    ]
    flags = [(p, s, *r) for p in range(2) for s in range(3) for r in roles]
    loc = {f: i for i, f in enumerate(flags)}
    a = tuple(loc[p, s, j, k, i, l] for p, s, i, j, k, l in flags)
    u = tuple(loc[p, s, j, i, l, k] for p, s, i, j, k, l in flags)
    t, r = (1, 0, 2, 3), (1, 2, 3, 0)
    c = (0, 0, 1, 2)
    psi = tuple(loc[p, (s + c[i]) % 3, i, j, k, l] for p, s, i, j, k, l in flags)
    rows = [(0, 0, 0, r, 0), (0, 2, 1, t, 0), (0, 3, 1, t, 2), (1, 0, 1, r, 2)]

    def matching(offset):
        v = [-1] * len(flags)
        for p, l, q, phi, d in rows:
            for x, (b, s, i, j, k, h) in enumerate(flags):
                if (p, l) != (b, h):
                    continue
                z = (s + d + offset * (p == q)) % 3
                y = loc[q, z, phi[j], phi[i], phi[k], phi[l]]
                assert v[x] == v[y] == -1
                v[x], v[y] = y, x
        assert min(v) >= 0
        return tuple(v)

    v = matching(0)
    vp = mul(inv(psi), matching(1), psi)
    mu = mul(vp, v)
    ap, up = mul(a, v, vp), mul(u, v, vp)
    assert mul(psi, ap) == mul(a, psi) and mul(psi, up) == mul(u, psi)
    for x, (p, s, i, j, k, l) in enumerate(flags):
        assert flags[mu[x]] == (p, (s + c[j] - c[i]) % 3, i, j, k, l)
    return a, u, v, ap, up, vp


def index(a, u, v):
    n = len(a)
    sigma, kappa = mul(u, v), mul(a, v)
    assert len(set(bind(n, [(x, g[x]) for g in (sigma, kappa) for x in range(n)]))) == 1
    poles = list(cycles(sigma))
    signs = {}
    for pole in poles:
        if pole[0] not in signs:
            i = 1 + len(set(signs.values())) // 2
            for x in pole:
                signs[x], signs[v[x]] = i, -i
    assert len(signs) == n and len(poles) == 14
    pp = bind(n, [(x, g[x]) for g in (a, u) for x in range(n)])
    assert len(set(pp)) == 6
    tree = list(range(n))
    words = []
    minor = []
    for row in cycles(a):
        i = row[0]
        if i > min(v[x] for x in row):
            continue
        w = [signs[x] for x in row]
        words.append(w)
        x, y = tree[pp[i]], tree[pp[v[i]]]
        if x == y:
            minor.append([w.count(j) - w.count(-j) for j in range(1, 8)])
        else:
            tree = [x if z == y else z for z in tree]
    assert len(words) == 12 and len(minor) == 7
    assert det(minor) == 27
    return [ranks(words, p) for p in (0, 2, 3, 5)]


def propagation(a, u, v, ap, up, vp):
    mu = mul(vp, v)
    n = len(a)

    # A row of coefficients for requiring an increment to agree
    # at x and mu[x], on flags or packets.
    def rank_change(packet, p):
        def name(x):
            return 1 + (x // 12 if packet else x)

        eq = [
            (name(g[x]), -name(x), -name(g[y]), name(y))
            for g in (u, v, a)
            for x, y in enumerate(mu)
        ]
        forced = [(name(x), -name(y)) for x, y in enumerate(mu)]
        return ranks(eq + forced, p) - ranks(eq, p)

    assert [rank_change(True, p) for p in (0, 2, 3, 5)] == [0, 0, 1, 0]
    assert rank_change(False, 0) == 0
    # The sheet value is the explicit failure of propagation mod 3.
    s = [i // 12 % 3 for i in range(n)]
    assert any(s[i] != s[y] for i, y in enumerate(mu))
    assert all((s[v[x]] - s[x] - s[v[y]] + s[y]) % 3 == 0 for x, y in enumerate(mu))
    w = [(s[y] - s[x]) % 3 for x, y in enumerate(inv(mu))]
    assert all((w[x] + w[g[x]]) % 3 == 0 for g in (up, vp) for x in range(n))
    assert all(sum(w[x] for x in row) % 3 == 0 for row in cycles(ap))
    # Orthogonal propagation from a potentially nonconstant mean.
    maps = [tuple(range(n)), a, mul(a, a)]
    eq0 = [(x + 1, -y - 1) for x, y in enumerate(mu)]
    eq1 = [
        tuple(g[x] + 1 for g in maps) + tuple(-g[y] - 1 for g in maps)
        for x, y in enumerate(mu)
    ]
    eq2 = [(a[x] + 1, -a[y] - 1) for x, y in enumerate(mu)]
    assert ranks(eq0 + eq1, 0) == ranks(eq0 + eq2, 0) == ranks(eq0 + eq1 + eq2, 0)


if __name__ == "__main__":
    a, u, v, ap, up, vp = fixture()
    one, two = index(a, u, v), index(ap, up, vp)
    print("Ranks over Q, F2, F3, F5", one, two)
    assert one == two and one[:2] == [7, 7] and one[2] < 7 and one[3] == 7
    propagation(a, u, v, ap, up, vp)
    print("Integral index 27 on both sides, ternary sheet obstruction verified")
