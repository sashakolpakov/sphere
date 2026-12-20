"""Verify path decompositions and the shortest transitive identity product."""

from random import Random

from verify_braid_cycle_matching import W
from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def build(p, s, g):
    m = len(p)
    a, b, c, d, e, f = (tuple(j * m + i for i in range(m)) for j in range(6))
    u = b + c + s + e + f + tuple(d[j] for j in p)
    cc = tuple(c + f)
    cg = tuple(cc[j] for j in g)
    v = tuple(e[j] for j in inv(s)) + b + cg[:m] + d + tuple(a[j] for j in s) + cg[m:]
    return u, v


def forward(x):
    keys = set(x)
    todo = keys - set(x.values())
    ret = {}
    used = set()
    for i in todo:
        j = i
        while j in x:
            used.add(j)
            j = x[j]
        ret[i] = j
    cyc = 0
    left = keys - used
    while left:
        cyc += 1
        j = min(left)
        while j in left:
            left.remove(j)
            j = x[j]
    return ret, cyc


def transport(t, back):
    m = len(t)
    f = {i: t[j] for i, j in back.items()}
    _, c = forward(f)
    out = {}
    for i in set(range(m)) - set(back.values()):
        j = t[i]
        while j in f:
            j = f[j]
        out[i] = j
    return out, c


def check(p, s, g):
    m = len(p)
    u, v = build(p, s, g)
    w = W(u, v)
    k = mul(v, u)
    r = [[i + 1, k[i] + 1, -u[i] - 1] for i in range(6 * m)]
    I = set(range(m))
    delta = {i: g[m + i] for i in I if g[m + i] < m}
    phi, defect = forward(delta)
    assert nullity((perm(6 * m),), r) == defect
    if defect:
        return
    L = I - set(delta.values())
    T = I - set(delta)
    for l in L:
        phi.setdefault(l, l)
    assert set(phi.values()) == T
    gamma = {i: g[m + i] - m for i in T}
    B = set(gamma.values())
    eta = g[:m]
    back = {j: i for i, j in delta.items()}
    pp, dp = transport(p, back)
    ss, ds = transport(s, back)
    th = {j: m + j for j in I - B}
    for i in T:
        th[gamma[i]] = pp[phi[ss[i]]]
    tau = tuple(eta.index(th[i]) for i in range(m))
    assert cycles(w) == dp + ds + cycles(tau)
    pi, a = forward(gamma)
    for i in I - B:
        pi.setdefault(i, i)
    rho = {i: delta[pi[i]] for i in I - B}
    for i in T:
        rho[gamma[i]] = pp[phi[ss[i]]]
    rho = tuple(rho[i] for i in range(m))
    assert cycles(g) == a + cycles(mul(rho, inv(tau)))
    if transitive(u, v):
        if m < 5:
            eliminate([z[:] for z in r], 6 * m)
        assert transitive(u, w) and transitive(v, w)
        assert (cycles(u) + cycles(v) + cycles(w) == 6 * m + 2) == (
            cycles(tau) + cycles(mul(rho, inv(tau)))
            == m + 2 + (m - cycles(p) - dp) + (m - cycles(s) - ds) - a
        )
    deltafull = tuple((delta | {j: i for i, j in phi.items()})[i] for i in range(m))
    xi = tuple(({j: i for i, j in gamma.items()} | pi)[i] for i in range(m))
    assert cycles(xi) == m - len(L) + a
    factors = []
    hat = []
    for j, jp, dj in ((p, pp, dp), (s, ss, ds)):
        jhat = tuple(jp[phi[i]] if i in L else i for i in range(m))
        hat.append(jhat)
        assert cycles(mul(j, inv(deltafull))) == cycles(jhat) - m + len(L) + dj
        components = parts(deltafull, j)
        z = perm(
            m,
            *(
                [
                    min(block)
                    for block in parts(jhat)
                    if block[0] in part and block[0] in L
                ]
                for part in components
            ),
        )
        factors.extend([z, inv(z)])
        assert parts(deltafull, jhat, z) == components or {
            tuple(sorted(y)) for y in parts(deltafull, jhat, z)
        } == {tuple(sorted(y)) for y in components}
        genus2 = (
            m
            + 2 * len(components)
            - cycles(j)
            - cycles(deltafull)
            - cycles(mul(j, inv(deltafull)))
        )
        assert m - cycles(j) - dj == m - cycles(jhat) + 2 * (m - cycles(z)) + genus2
    assert mul(*hat, deltafull, xi) == rho
    factors += hat + [deltafull, xi, inv(tau), inv(mul(rho, inv(tau)))]
    assert mul(*factors) == perm(m)
    if transitive(u, v):
        assert transitive(*factors)
        if cycles(u) + cycles(v) + cycles(w) == 6 * m + 2:
            assert sum(m - cycles(j) for j in factors) == 2 * m - 2


def main():
    rng = Random(482)
    for m in range(1, 15):
        full = perm(m, tuple(range(m)))
        check(full, perm(m), perm(2 * m))
        for _ in range(120):
            p, s, g = (tuple(rng.sample(range(i), i)) for i in (m, m, 2 * m))
            check(p, s, g)
    print(
        "Path equations, endpoint transports, two return permutations and ten-factor identity checked."
    )


if __name__ == "__main__":
    main()
