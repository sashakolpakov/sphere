"""Check two factorizations, orbit counts and the short presentation."""

from itertools import permutations, product
from random import Random

from verify_eight_returns_without_full_cycles import WORDS6
from verify_five_directed_returns import orbits, parts
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def pins(r, f, j, t):
    left = orbits(r)
    right = {i: min(block) for block in parts(f, j, t) for i in block}
    n = len(r)
    z = [0] * n
    parent = list(range(2 * n))
    m = 0
    for block in parts(t):
        i = block[0]
        u = parent[left[i]]
        v = parent[n + right[i]]
        if u != v:
            parent = [u if k == v else k for k in parent]
        else:
            m += 1
            for s in block:
                z[s] = m
    assert len({parent[k] for k in left.values()}) == 1
    return m, z


def s3count(m, words):
    group = list(permutations(range(3)))
    one = group[0]
    return sum(
        all(mul(one, *(x[i] if i > 0 else inv(x[-i]) for i in w)) == one for w in words)
        for g in product(group, repeat=m)
        for x in [(one, *g)]
    )


def check(r, a, b, d):
    n = len(r)
    assert transitive(r, d)
    v = inv(d)
    h = inv(r)
    f = mul(v, a, d)
    j = mul(h, d, r)
    t = mul(h, b)
    g = mul(v, a, h, d)
    k = mul(v, r, d, h, d)
    u = mul(f, j, t)
    assert u == mul(g, k, b)
    p = mul(v, h, d)
    q = mul(v, b, d)
    e = mul(u, d)
    assert mul(e, inv(q), v, inv(p), v) == f
    moves = (f, p, q, v, e, v)
    raw = relations(moves, [*WORDS6, (4, -2, 6, -3, 5, -1)])
    beta = nullity(moves, raw)
    l = len(parts(f, j, t))
    l2 = len(parts(g, k, b))
    rr = cycles(r)
    o = len(parts(d, u))
    if (
        cycles(d) + cycles(u) != n + o
        or l + l2 != rr + o
        or cycles(a) - cycles(b) != l - l2
    ):
        assert beta > 0
        return
    assert cycles(f) + cycles(j) + cycles(t) + cycles(u) == 2 * n + 2 * l
    assert cycles(g) + cycles(k) + cycles(b) + cycles(u) == 2 * n + 2 * l2
    m, z = pins(r, f, j, t)
    assert m == n - cycles(b) + 1 - l == n - cycles(a) + 1 - l2
    y = [[z[i], -z[h[i]], z[h[d[i]]]] for i in range(n)]
    words = [[w for w in y[i] + inverse(y[f[i]]) if w] for i in range(n)]
    assert beta == nullity((perm(m),), words)
    if n <= 3 and rr == 1:
        # Count nonabelian label assignments after identifying f=d, fixing R,A,B bare.
        reduced = [
            [s for s in w if abs(s) <= n]
            for w in relations((d, a, h, b), [(1,), (4, 1, 3, 1, 2, -1)])
        ]
        assert s3count(n, reduced) == s3count(m, words)
    return m, beta, o, l, l2


def main():
    rng = Random(801)
    for n in range(1, 6):
        perms = list(permutations(range(n)))
        for r in (perm(n, tuple(range(n))), perm(n, tuple(range(n - 1))), perm(n)):
            pref = [
                p for p in perms if cycles(p) + cycles(mul(inv(r), p)) == n + cycles(r)
            ]
            if n < 4:
                selections = product(pref, pref, perms)
            else:
                selections = (
                    (rng.choice(pref), rng.choice(pref), rng.choice(perms))
                    for _ in range(500)
                )
            for a, b, d in selections:
                if transitive(r, d):
                    check(r, a, b, d)
            if cycles(r) == 1:
                c = inv(r)
                for k in perms:
                    for x in pref:
                        y = inv(x)
                        z = mul(inv(k), x, k, k)
                        b = mul(inv(r), inv(z), r)
                        if b not in pref:
                            continue
                        assert mul(k, k) == mul(y, k, z)
                        d = mul(k, r)
                        assert mul(inv(d), x, d, c, d, b) == perm(n)
                        rows = [[i + 1, k[i] + 1, -z[i] - 1] for i in range(n)]
                        if nullity((perm(n),), rows) == 0:
                            assert check(r, x, b, d)[1] == 0
    print(
        "Both factorizations, the original eight returns, short presentation, S3 labels and twisted-square transfer checked."
    )


if __name__ == "__main__":
    main()
