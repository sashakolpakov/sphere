"""Check fixed-site deletions and the incidence bound on the partial action."""

from itertools import permutations
from random import Random

from verify_higher_roots import (
    cycles,
    det,
    inv,
    inverse,
    mul,
    orbits,
    perm,
    size,
)
from verify_quintic_turns import bare, binary_rank, labels, product, quintic, reverse


def closure(pi, sig, E, good):
    n = len(pi)
    I = tuple(range(n))
    if len(orbits(pi, sig)) != 1:
        return
    D = set(I) - E
    al = mul(pi, sig)
    a0 = list(al)
    for row in cycles(al):
        marks = [i for i in row if i in E]
        for i, j in zip(marks, marks[1:] + marks[:1], strict=True):
            a0[j] = al[i]
    a0 = tuple(a0)
    tau = mul(inv(a0), al)
    assert all(tau[i] == i for i in D)
    sig0 = mul(inv(pi), a0)
    ga, ga0 = (mul(pi, inv(x), pi) for x in (sig, sig0))
    j = mul(pi, pi, pi)
    b = len(orbits(pi, sig0))
    assert mul(pi, a0, inv(pi)) == mul(j, inv(ga0))
    assert ga == mul(pi, inv(tau), inv(pi), ga0)
    W = tuple(n + ga0[i] for i in I) + I
    U = perm(2 * n, *[(i, n + pi[i]) for i in E])
    twice = size(W) + len(E) - size(mul(U, W))
    assert twice >= 0 and twice % 2 == 0
    joins = twice // 2
    s = len(orbits(j, ga0))
    step = [perm(n, (i, pi[i])) for i in E if i != pi[i]]
    parts = len(orbits(j, ga0, *step))
    h = len(orbits(j, *step)) - size(pi)
    assert joins >= s - parts and parts - b <= h
    if good:
        assert h <= size(j) - s

    def count(sigma):
        w = tuple(
            [2 * n + inv(sigma)[pi[i]] for i in I]
            + [n + sigma[pi[i]] for i in I]
            + list(pi)
        )
        c = perm(3 * n, *[(i, 2 * n + i, n + sigma[i]) for i in E])
        return size(w), mul(c, w)

    c0, q0 = count(sig0)
    c, q = count(sig)
    assert q0 == q and c0 == size(a0) + size(ga0)
    assert c0 == size(q) + 2 * joins and c0 >= c + 2 * (b - 1)
    if not good or c + size(q) < 2 * n + 2:
        return
    assert c + size(q) == 2 * n + 2
    assert c0 == n + b + joins == n + 2 * s - size(j)
    assert c0 == c + 2 * (b - 1)
    assert h == size(j) - s == parts - b
    assert joins == s - parts
    assert size(ga) == size(ga0) + n - size(tau) - 2 * (b - 1)
    assert len(orbits(pi, sig0)) == len(orbits(pi, ga0))


def check(pi, sig, E):
    n = len(pi)
    I = tuple(range(n))
    D = set(I) - E
    d, e = len(D), len(E)
    N = 3 * n + e
    v = I
    u = [i + n for i in I]
    w = [i + 2 * n for i in I]
    t = [u[sig[i]] for i in I]
    p = {i: 3 * n + k for k, i in enumerate(sorted(E))}
    s = inv(sig)
    W = tuple([w[s[pi[i]]] for i in I] + [u[sig[pi[i]]] for i in I] + list(pi))
    T = perm(N, *zip(v, u, w, strict=True))
    F = perm(N, *zip(v, t, strict=True))
    G = perm(N, *[(i, p[i], t[i]) for i in E])
    Z = perm(N, *[(t[i], p.get(i, i)) for i in I])
    assert mul(Z, G) == F
    delta = perm(N, *[(w[i], p[i]) for i in E])
    WW = mul(delta, W + tuple(range(3 * n, N)))
    V = mul(F, WW, Z)
    val, words = quintic(bare(tuple(range(N))), labels(T), bare(WW), bare(Z))
    assert val == V
    for k in WW, Z, F:
        assert sorted(k) == list(range(N))
    moves = labels(T)
    M, lab = product(bare(F), reverse(moves), bare(Z), moves)
    assert M == mul(WW, T, inv(WW))
    for i in I:
        j = s[pi[i]]
        assert lab[WW[w[i]]] == (1 + pi[i], -1 - p.get(j, w[j]))
        assert lab[WW[i]] == inverse(lab[WW[w[i]]])
        assert not lab[WW[u[i]]]
    assert all(not lab[WW[i]] for i in p.values())

    def C(a):
        return perm(3 * n, *[(i, w[i], t[i]) for i in a])

    Q = mul(C(E), W)
    star = mul(C(I), W)
    assert size(Q) == size(V) and size(W) == size(WW)
    assert Q == mul(inv(C(D)), star)
    assert all(
        star[i] == u[pi[i]] and star[u[i]] == pi[i] and star[w[i]] == w[pi[i]]
        for i in I
    )
    b0 = mul(s, pi, pi)
    a, b = size(mul(pi, sig)), size(b0)
    assert a + b == size(W)
    assert mul(pi, sig, b0) == mul(pi, pi, pi)
    m = [
        [int(j == pi[i]) + int(j == pi[pi[i]]) + int(j == b0[i] and j in D) for j in I]
        for i in I
    ]
    good = binary_rank(words) == N
    assert good == (det(m) % 2 == 1)
    closure(pi, sig, E, good)
    if not good:
        return
    assert all(not set(c).isdisjoint(D) for c in cycles(pi))
    if len(orbits(WW, Z, F)) != 1 or size(Q) + size(W) != 2 * n + 2:
        return
    assert len(orbits(pi, sig)) == 1 and len(orbits(C(E), W)) == d + 1
    pp = size(pi)
    h = size(mul(pi, pi)) - pp
    o = len(orbits(pi, *(perm(n, (i, sig[i])) for i in D if i != sig[i])))
    j = len(orbits(C(D), star)) - o
    assert 0 <= j <= h
    complete = [c for c in cycles(b0) if set(c) <= D]
    s = len(complete)
    z = e - b + s - o + 1
    g2 = 3 * n + 2 * (o + j) - size(C(D)) - size(star) - size(Q)
    assert g2 % 2 == 0 and min(g2, z) >= 0
    length = n - size(mul(pi, pi, pi))
    assert g2 + 2 * z == 2 * (s - pp) + a - b - h + 2 * j
    assert g2 + 2 * z <= 3 * length + h and g2 + h + z <= 5 * length
    if not length:
        assert s == pp and not g2 and not z
        H = [[len(set(c) & set(k)) for k in cycles(pi)] for c in complete]
        assert det(m) == det(H) ** 2 * 3 ** sum(i == pi[i] for i in I)
    return (length == 0, o > 1, g2 > 0, z > 0, h > 0, det(m) == 1)


def main():
    rng = Random(472)
    seen = set()
    for n in range(1, 14):
        for _ in range(120):
            pi, sig = (tuple(rng.sample(range(n), n)) for _ in range(2))
            E = {i for i in range(n) if rng.randrange(2)}
            if a := check(pi, sig, E):
                seen.add(a)
    for n in (3, 4):
        for pi in permutations(range(n)):
            for sig in permutations(range(n)):
                E = {rng.randrange(n)}
                if a := check(pi, sig, E):
                    seen.add(a)
    for n in range(1, 9):
        pi = perm(3 * n, *[tuple(range(3 * i, 3 * i + 3)) for i in range(n)])
        sig = perm(3 * n, *[(3 * i + 1, 3 * i + 2) for i in range(n)])
        rot = perm(3 * n, tuple(range(1, 3 * n, 3)))
        a = check(pi, mul(sig, rot), set(range(1, 3 * n, 3)))
        assert a == (True, n > 1, False, False, False, True)
    assert any(a[2] for a in seen)
    print(
        "Fixed sites, full word elimination, two rotation counts and binary ranks agree."
    )


if __name__ == "__main__":
    main()
