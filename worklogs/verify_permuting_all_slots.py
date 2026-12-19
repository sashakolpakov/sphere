"""Check the all-slot commuting reduction in the free involution action."""

from collections import Counter
from random import Random

from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive
from verify_universal_slot_lifts import banks, family, substitute, swap


def check(d, sigma, t, z, stats):
    k = len(d)
    slots = [(i, j) for i, size in enumerate(d) for j in range(size)]
    m = len(slots)
    slot = {x: i for i, x in enumerate(slots)}
    zero = [slot[i, 0] for i in range(k)]
    j = tuple(slot[i, (a + 1) % d[i]] for i, a in slots)
    sig = tuple(slot[sigma[i], a] for i, a in slots)
    z0 = tuple(slot[z[i] if a == 0 else i, a] for i, a in slots)
    w = mul(sig, j)
    r_y = mul(t, inv(w))
    p, match, r = banks(mul(z0, j), inv(j)), swap(m), banks(t, r_y)
    l = mul(match, p, inv(r))
    s = mul(l, l)[:m]
    assert cycles(s) == cycles(l)
    base = mul(inv(j), w, inv(t), j, inv(t))
    assert s == mul(base, t, inv(j), z0, j, inv(t))
    marked = [t[inv(j)[i]] for i in zero]
    missing = sum(not set(c).intersection(marked) for c in parts(base))
    names = {i: a for a, i in enumerate(marked)}
    b0 = []
    for i in marked:
        x = base[i]
        while x not in names:
            x = base[x]
        b0.append(names[x])
    assert cycles(s) == missing + cycles(mul(b0, z))
    h = len(parts(j, sig, t))
    ell = len(parts(t, w))
    e = cycles(w) - ell - cycles(sigma) + h
    genus = m - cycles(t) - cycles(r_y) - cycles(w) + 2 * ell
    order_genus = k + 1 - cycles(b0) - cycles(mul(b0, z))
    assert min(e, genus, order_genus, cycles(b0) - h) >= 0
    assert genus % 2 == order_genus % 2 == 0

    u = mul(inv(sig), r_y, sig)
    v = mul(inv(sig), s, sig)
    assert mul(t, v, u) == z0 and mul(sig, u, j) == t
    assert mul(inv(u), inv(sig), t) == j and mul(sig, j) == mul(j, sig)
    rows = [[-i - 1, p[i] + 1, -1 - match[r[i]], 1 + r[i]] for i in range(2 * m)] + [
        [1]
    ]
    loss = nullity((perm(2 * m),), rows)
    assert loss >= ell - cycles(sigma)
    assert loss >= len(parts(t, u, z0)) - 1

    # Free substitution with X values pinned at the whole distinguished set.
    x = [[] if i in zero else [i + 1] for i in range(m)]
    c = []
    y = [[] for _ in range(m)]
    ub, tb = inv(u), inv(t)
    for i in range(m):
        val = x[i] + inverse(x[ub[i]]) + x[tb[sig[i]]] + inverse(x[sig[i]])
        c.append(val)
        y[sig[i]] = inverse(val) + x[i]
    small = [c[i] + inverse(c[j[i]]) for i in range(m)]
    assert substitute(rows, x + y) == family(small)
    assert loss == nullity((perm(m),), small + [[i + 1] for i in zero])
    if cycles(t) + cycles(r_y) + cycles(s) == m + k + 1:
        assert cycles(t) + cycles(v) + cycles(u) + cycles(z0) == 2 * m + 2
        assert missing == genus + e + cycles(sigma) - ell + cycles(b0) - h + order_genus
        if loss == 0:
            assert transitive(t, u, z0)
            assert missing >= genus + e
            stats["binary passes"] += 1
            stats["with missed cycles"] += missing > 0
    stats["actions"] += 1


def main():
    rng = Random(2439)
    for_test = ([1], [2, 1], [3, 3], [1, 1, 2], [2, 2, 3], [1, 1, 3, 3, 3])
    stats = Counter()
    for d in for_test:
        k = len(d)
        for _ in range(100):
            sigma = list(range(k))
            for size in set(d):
                names = [i for i, x in enumerate(d) if x == size]
                for i, j in zip(names, rng.sample(names, len(names))):
                    sigma[i] = j
            t = tuple(rng.sample(range(sum(d)), sum(d)))
            z = perm(k, rng.sample(range(k), k))
            check(d, tuple(sigma), t, z, stats)
    assert stats["with missed cycles"] > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
