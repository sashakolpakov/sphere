"""Check the split rotations, three first returns and the circulation test."""

from itertools import product
from random import Random

from verify_five_directed_returns import parts
from verify_switching_braid_roots import rank, read, ret
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def triple(a, b, c, sites):
    n = len(a)
    assert transitive(a, b, c)
    assert mul(a, b, c) == perm(n)
    assert cycles(a) + cycles(b) + cycles(c) == n + 2
    aa, bb, cc = (ret(p, sites) for p in (a, b, c))
    assert cycles(aa) + cycles(bb) + cycles(cc) + cycles(mul(aa, bb, cc)) == 2 * len(
        sites
    ) + 2 * len(parts(aa, bb, cc))
    return aa, bb, cc


def extend(p, sites, n):
    out = list(range(n))
    for x, y in enumerate(p):
        out[sites[x]] = sites[y]
    return tuple(out)


def square(K, T, solve):
    words = [[K[x] + 1, K[K[x]] + 1, -T[x] - 1] for x in range(len(K))]
    assert nullity((perm(len(K)),), words) == 0
    if solve:
        eliminate(words, len(K))


def check(K, T, sites, sigma, solve=False):
    n, k = len(K), len(sites)
    U, V, W, E = read(K, T)
    assert cycles(K) == 1 and all(E[i] == i for i in sites)
    square(K, T, solve)
    Y = mul(inv(W), U)
    assert E == mul(K, V) == mul(K, K, inv(U))
    assert Y == mul(E, V, inv(E)) and mul(V, W) == mul(E, U, inv(E))
    r, s, iw = triple(U, inv(Y), inv(W), sites)
    assert triple(inv(V), mul(V, W), inv(W), sites) == (s, r, iw)
    w = inv(iw)
    t = len(parts(r, s))
    omega = cycles(w)
    u = len(parts(r, s, w))
    assert cycles(r) + cycles(s) == k + t
    z = mul(inv(r), w, inv(s))
    zbar = mul(inv(s), w, inv(r))
    assert cycles(z) == cycles(zbar) == k + 2 * u - t - omega
    sig = extend(sigma, sites, n)
    a, b, c, _ = read(K, mul(sig, T))
    square(K, mul(sig, T), solve)
    assert a == mul(sig, U) and b == mul(V, inv(sig)) and c == mul(sig, W, sig)
    alpha, beta, ic = triple(a, mul(inv(a), c), inv(c), sites)
    mu, nu, _ = triple(inv(b), mul(b, c), inv(c), sites)
    assert alpha == mul(sigma, r) and beta == mul(s, sigma)
    assert mu == mul(sigma, s) and nu == mul(r, sigma)
    assert inv(ic) == mul(alpha, z, beta) == mul(mu, zbar, nu)
    assert len(parts(alpha, z, beta)) == len(parts(mu, zbar, nu)) == u
    A = mul(extend(inv(r), sites, n), U)
    B = mul(inv(Y), extend(inv(s), sites, n))
    assert A == mul(extend(inv(alpha), sites, n), a)
    assert B == mul(inv(a), c, extend(inv(beta), sites, n))
    blocks = parts(A, B)
    assert all(set(h).intersection(sites) for h in blocks)
    assert len(blocks) == cycles(z) + 1 - u
    assert ret(mul(A, B), sites) == z

    def defect(h):
        return [h[j] ^ h[inv(r)[j]] ^ h[sigma[j]] ^ h[s[sigma[j]]] for j in range(k)]

    columns = []
    for block in blocks:
        h = [int(i in block) for i in range(n)]
        x = [h[K[i]] ^ h[i] for i in range(n)]
        expected = defect([h[i] for i in sites])
        rows = [x[j] ^ x[K[j]] ^ x[a[j]] for j in range(n)]
        assert [rows[inv(U)[i]] for i in sites] == expected
        assert sum(rows) == sum(expected)
        columns.append(expected)
    assert rank(columns) == len(blocks) - 1
    q = mul(inv(sigma), s, sigma)
    b1 = len(parts(r, q)) - t
    assert b1 >= 0 and b1 <= omega - u
    assert (
        rank([defect([int(i == j) for j in range(k)]) for i in range(k)]) == k - t - b1
    )
    constraints = [
        [int(i in block) for i in range(k)] for g in (r, q) for block in parts(g)
    ]
    assert rank(constraints) == k - b1
    constraints.extend(
        [
            [int(i in block) ^ int(sigma[i] in block) for i in range(k)]
            for block in parts(w)
        ]
    )
    assert rank(constraints) == k
    if omega == u:
        assert cycles(mul(inv(alpha), beta)) == t
        assert mul(alpha, inv(r)) == sigma and mul(beta, inv(sigma)) == s
        assert mul(r, z, s) == w
    return b1


def independent_restrictions():
    rng = Random(113)
    # A bipartite tree built by attaching a new leaf to either colour.
    for n in range(1, 23):
        a, b = [list(range(n)) for _ in range(2)]
        for j in range(1, n):
            side = rng.choice([a, b])
            i = rng.randrange(j)
            side[j], side[i] = side[i], j
        c = inv(mul(a, b))
        assert cycles(c) == 1
        for shift in range(3):
            p = (a, b, c)
            sites = sorted(rng.sample(range(n), rng.randrange(1, n + 1)))
            triple(*[p[(j + shift) % 3] for j in range(3)], sites)


def main():
    independent_restrictions()
    K = perm(9, tuple(range(9)))
    T = (1, 4, 0, 5, 7, 8, 2, 3, 6)
    sites = [4, 7, 8]
    U, V, W, E = read(K, T)
    assert [i for i in range(9) if E[i] == i] == sites
    assert [ret(p, sites) for p in (U, inv(V), W)] == [(1, 0, 2), (0, 2, 1), (1, 0, 2)]
    assert check(K, T, sites, (1, 2, 0), True) == 1
    for mask in product(range(2), repeat=3):
        if sum(mask):
            selected = [i for i, b in zip(sites, mask) if b]
            check(K, T, selected, perm(len(selected)), True)
    # U=1 and V=K give E=K², so use a direct fixed-site example.
    for n in (2, 4, 6, 8, 12, 16):
        K = perm(n, tuple(range(n)))
        T = tuple((i + 1 + 2 * (i % 2)) % n for i in range(n))
        S = [i for i, j in enumerate(read(K, T)[3]) if i == j]
        if S:
            check(K, T, S, perm(len(S)))
    print(
        "Plane traces, split ranks, circulation injection and a sharp nonabelian switch checked."
    )


if __name__ == "__main__":
    main()
