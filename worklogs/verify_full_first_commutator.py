"""Check both sizes of the full-generator two-turn construction."""

from itertools import pairwise
from random import Random

from verify_positive_three_letter_return import (
    cycles,
    inv,
    mul,
    orbits,
    perm,
    transitive,
)
from verify_sheet_tree_splits import trace
from verify_two_turn_positive_systems import WORDS, cotree, decode, emit
from verify_uniform_eight_cycle import reduce_word


def power_tree(g, k, rng):
    # A positive system presenting a cyclic group of order k.
    rows = [[0] * k] + [[rng.randrange(i), i] for i in range(1, g)]
    occ = [i for z in rows for i in z]
    n = len(occ)
    x = perm(n, list(range(k)), *((i, i + 1) for i in range(k, n, 2)))
    v = perm(n, *([j for j, o in enumerate(occ) if o == i] for i in range(g)))
    return x, v


def incidence(x, v):
    assert cycles(x) == cycles(v)
    c = mul(x, v, inv(x))
    f = mul(inv(v), c)
    assert transitive(v, c) and 2 * cycles(v) + cycles(f) == len(v) + 2
    assert transitive(x, f)
    return c, f


def choose(x, f, rng):
    n = len(x)
    parent = list(range(2 * n))
    p, q = [{i: z[0] for z in orbits(h) for i in z} for h in (x, f)]
    chosen = set()
    for i in rng.sample(range(n), n):
        a, b = parent[p[i]], parent[n + q[i]]
        if a != b:
            chosen.add(i)
            parent = [a if j == b else j for j in parent]
    lists = []
    for z in orbits(f):
        w = [i for i in z if i in chosen]
        start = rng.randrange(len(w))
        lists.append(w[start:] + w[:start])
    assert sum(len(w) - 1 for w in lists) == cycles(x) - 1
    return lists


def expand(x, v, sites):
    n = len(x)
    u, k, l, w = [
        {s: n + 4 * j + offset for j, s in enumerate(sorted(sites))}
        for offset in range(4)
    ]
    n1 = n + 4 * len(sites)
    xx = perm(
        n1,
        *[
            [j for i in z for j in ([i, u[i], k[i]] if i in sites else [i])]
            for z in orbits(x)
        ],
        *((l[i], w[i]) for i in sites),
    )
    vv = perm(
        n1,
        *[
            [j for i in z for j in ([i, l[i], k[i]] if i in sites else [i])]
            for z in orbits(v)
        ],
        *((u[i], w[i]) for i in sites),
    )
    return xx, vv, u, k, l, w


def restriction(p, old):
    q = []
    for i in range(old):
        j = p[i]
        while j >= old:
            j = p[j]
        q.append(j)
    return tuple(q)


def verify_ordinary(u, v):
    # Solve one v per cycle using the pure product and check free cancellation.
    q = len(u)
    _, words, labels = trace(WORDS, (u, v), {})
    assert len(words) == 2 + cycles(v)
    last = [labels[i] for i in words[-1]]
    assert len(last) == 4 * q
    images = {i + 1: [] for i in range(q)}
    for z in orbits(v):
        for i in z[:-1]:
            images[q + i + 1] = [i + 1]
        images[q + z[-1] + 1] = [-i - 1 for i in reversed(z[:-1])]
    assert sum(len(z) - 1 for z in orbits(v)) == (q - 1) // 2
    interior = []
    for a in last:
        word = images[abs(a)]
        interior.extend(word if a > 0 else [-i for i in reversed(word)])
    assert not reduce_word(interior)


def verify(x, v, uniform, rng):
    c, f = incidence(x, v)
    n, g = len(x), cycles(x)
    lists = choose(x, f, rng)
    sites = set(range(n)) if uniform else {i for z in lists for i in z[1:]}
    m = len(sites)
    assert m == (n if uniform else g - 1)
    xx, vv, u, k, l, w = expand(x, v, sites)
    cc, ff = incidence(xx, vv)
    n1 = len(xx)
    assert cycles(xx) == g + m
    swaps = []
    source = mul(inv(x), c)
    for t in range(n):
        i = source[t]
        z = [t]
        if i in sites:
            z.append(w[i])
            swaps.append((t, w[i]))
        if f[t] in sites:
            z.append(k[f[t]])
        z.append(f[t])
        assert all(ff[a] == b for a, b in pairwise(z))
    assert all(ff[u[i]] == u[i] and ff[l[i]] == l[i] for i in sites)
    h = perm(n1, *swaps)
    b = perm(n1, *[[k.get(i, i) for i in z] for z in lists])
    assert cycles(mul(h, xx)) == g and cycles(mul(b, h, xx)) == 1
    assert cycles(mul(ff, inv(h), inv(b))) == cycles(ff) + g + m - 1
    stars = {i: z[0] for z in orbits(cc) for i in z}
    assert all(stars[h[i]] == stars[i] for i in range(n1))
    b0 = mul(b, h, cc, inv(h), inv(b))
    assert transitive(vv, b0)
    outside = cotree(vv, b0, rng)
    q = n1 + len(outside)
    assert q == 2 * n + 1 - 2 * g + 6 * m
    e = perm(q, *((i, j) for j, i in enumerate(outside, n1)))
    extra = tuple(range(n1, q))
    a = mul(e, b + extra, h + extra)
    U, V = mul(a, xx + extra), vv + extra
    B = mul(U, V, inv(U))
    D = mul(B, inv(V))
    assert transitive(V, B) and 2 * cycles(V) == q + 1
    assert cycles(U) == cycles(D) == 1
    assert cycles(mul(inv(a), U)) == cycles(mul(inv(a), D)) == cycles(a) == (q + 1) // 2
    verify_ordinary(U, V)
    _, rotation, actual = emit(U, V, a, D)
    rx, rv = decode(rotation, rng.choice(actual))
    keys = {name: i for i, name in enumerate(actual)}
    px, pv = [tuple(keys[z[i]] for i in actual) for z in (rx, rv)]
    if q > 1:
        assert {i for i in range(q) if px[i] == pv[i] == i} == set(extra)
    if uniform:
        fresh = {i for z in orbits(vv) if len(z) == 2 for i in z}
        old = {i for z in orbits(xx) if len(z) > 2 for i in z if px[i] in fresh}
        assert old == set(range(n))
    assert restriction(px, n) == x and restriction(pv, n) == v


def main():
    rng = Random(320472)
    for g, k in ((1, 1), (1, 5), (2, 3), (4, 3), (6, 1)):
        x, v = power_tree(g, k, rng)
        for uniform in False, True:
            verify(x, v, uniform, rng)
        if g == 2:
            xx, vv, *_ = expand(x, v, {0, 3})
            for uniform in False, True:
                verify(xx, vv, uniform, rng)
    print(
        "Verified both full permutations, common prefixes, free ordinary quotient and recovery."
    )


if __name__ == "__main__":
    main()
