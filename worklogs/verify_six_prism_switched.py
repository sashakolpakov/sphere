"""Check three extra return lists and the noncrossing switches in the six-level family."""

from itertools import permutations, product
from random import Random

from verify_prism_windows import indices, nullity, spanning_tree
from verify_six_prism_q import data
from verify_three_letter_square_root import c, inv, mul, orbits


def prefix(a, z):
    return c(a) + c(mul(inv(a), z)) == len(a) + c(z)


def constant_on(f, p):
    labels = indices(orbits(p))
    return all(labels[i] == labels[j] for i, j in enumerate(f))


def cycles(p):
    return orbits(p)


def extensions(f, pi, rank, rng):
    # Restore P0 and build all old and new occurrences from the actual words.
    n, _, lam, _ = data(f)
    pi = (0,) + tuple(x + 1 for x in pi)
    sets = list(product("abc", range(6), range(2 * n)))
    letters = {k: i for i, k in enumerate(sets)}
    sites = {k: [3 * i + j for j in range(3)] for i, k in enumerate(sets)}
    u, v = [None] * (108 * n), [None] * (108 * n)
    words = []
    for key, seq in sites.items():
        for j, x in enumerate(seq):
            u[x] = seq[(j + (-1) ** key[1]) % 3]
    for i, j, s in product(range(6), range(2 * n), range(3)):
        a = ("a", i, j)
        y = ("b", (i + s) % 6, j)
        z = ("c", i, lam[(i + s) % 6][j])
        row = [a, y, z]
        words.append([letters[k] for k in row])
        for x, w in zip(row, row[1:] + row[:1]):
            v[sites[x][s]] = sites[w][s]

    def insert(key):
        x = sites[key][2]
        k = len(u)
        u.append(u[x])
        u[x] = k
        v.append(k)
        return k

    for i in (0, 2, 4):
        perm = mul(pi, lam[i][:n])
        extra = [insert(("b", i, j)) for j in range(n)]
        for j in range(n):
            v[extra[j]] = extra[perm[j]]
        for cycle in cycles(perm):
            words.append([letters["b", i, j] for j in cycle])
    w = mul(inv(v), u, v)
    parts = orbits(u, w)
    comp = indices(parts)
    assert len(parts) == 3 * n + 6 + 3 * c(f)
    assert 2 * c(u) + c(mul(inv(u), w)) == len(u) + 2 * len(parts)
    # In the extended lists v^(-1), rather than v^2, is needed at targets.
    vi = inv(v)
    edges = {
        i: (comp[vi[sites[k][0]]], comp[sites[k][0]]) for k, i in letters.items()
    }
    for j in spanning_tree(edges, rng):
        insert(sets[j])
        words.append([j])
    w = mul(inv(v), u, v)
    assert len(orbits(u, w)) == 1
    assert 2 * c(u) + c(mul(inv(u), w)) == len(u) + 2
    assert nullity(len(sets), words) == rank


def base(f):
    t = len(f)
    ident = tuple(range(t))
    m = tuple(x + t for x in ident) + tuple((x + 1) % t for x in ident)
    s = tuple(x + t for x in ident) + ident
    r = tuple(x + t for x in f) + inv(f)
    return m, s, r


def fulltest(f, pi, extra, rng):
    t = len(f)
    m, s, r = base(f)
    assert prefix(pi, m)
    W = mul(pi, s)
    d = mul(s, r)
    Q = mul(W, r)
    mirror = tuple(range(t)) + inv(f)
    rows = [[mirror[i] for i in w] for p in (d, Q) for w in cycles(p)]
    dim = nullity(t, rows)
    if not dim:
        part = indices(orbits(s, W))
        assert all(part[i] == part[r[i]] for i in range(2 * t))
        assert c(Q) + c(d) + c(pi) == 2 * t + 2 * len(orbits(d, pi))
        assert c(Q) + c(r) + c(W) == 2 * t + 2 * len(orbits(r, W))
    if extra:
        extensions(f, pi, dim, rng)
    return dim, Q


def nonabelian(f, p, Q):
    t = len(f)
    group = tuple(permutations(range(3)))
    ident = group[0]
    fi = inv(f)
    rows = cycles(Q)
    for xs in product(group, repeat=t):
        if not all(mul(*(xs[i] for i in w)) == ident for w in cycles(f)):
            continue
        signed = xs + tuple(inv(xs[z]) for z in fi)
        flag = all(mul(*(signed[i] for i in w)) == ident for w in rows)
        assert flag == all(xs[i] == xs[p[i]] for i in range(t))


def switched(f, delta, eta, rng):
    t = len(f)
    m, _, _ = base(f)
    tau = tuple((j + 1) % t for j in range(t))
    pi = tuple(t + x for x in eta) + inv(delta)
    ok = prefix(eta, delta) and prefix(inv(delta), tau)
    assert ok == prefix(pi, m)
    if not ok:
        return
    dim, Q = fulltest(f, pi, False, rng)
    p = mul(inv(f), eta, f)
    test = prefix(p, delta) and constant_on(f, delta)
    if not dim:
        assert test
    if test:
        idx = indices(orbits(p))
        words = [[idx[x] for x in w] for w in cycles(f)]
        assert dim == nullity(c(p), words)
        if not dim:
            blocks = indices(orbits(p, eta))
            assert all(blocks[x] == blocks[y] for x, y in enumerate(f))
        if t <= 3:
            nonabelian(f, p, Q)
    if eta == mul(f, delta, inv(f)):
        assert eta == delta
        if test:
            assert mul(f, delta) == mul(delta, f)
            # On a delta cycle one generator has uniformly repeated exponent.
            assert all(len({next(len(z) for z in cycles(f) if i in z) for i in w}) == 1
                       for w in cycles(delta))


def main():
    rng = Random(31059)
    for t in (1, 2, 3, 4):
        group = tuple(permutations(range(t)))
        for f, delta, eta in product(group, repeat=3):
            switched(f, delta, eta, rng)
        if t <= 3:
            m = base(group[0])[0]
            for pi in permutations(range(2 * t)):
                if prefix(pi, m):
                    for f in group:
                        fulltest(f, pi, t <= 2 or rng.randrange(14) == 0, rng)
    for t in (6, 12, 21):
        f = tuple(rng.sample(range(t), t))
        delta = tuple((i - 1) % t for i in range(t))
        for eta in (tuple(range(t)), delta):
            pi = tuple(t + x for x in eta) + inv(delta)
            fulltest(f, pi, True, rng)
    print("Verified extra slots, two plane equalities, bank switches and reduced words.")


if __name__ == "__main__":
    main()
