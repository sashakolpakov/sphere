"""Check the variable-width orbit formula and positive boundary equations."""

from collections import Counter
from random import Random

from verify_five_directed_returns import parts, plane
from verify_two_block_five_returns import nullity
from verify_two_free_involutions import MOTHER
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive
from verify_universal_slot_lifts import banks, defect, family, substitute, swap


def power(p, exponent):
    if exponent < 0:
        return power(inv(p), -exponent)
    return mul(*([p] * exponent)) if exponent else perm(len(p))


def first(p, starts):
    name = {x: i for i, x in enumerate(starts)}
    out = []
    for x in starts:
        y = p[x]
        while y not in name:
            y = p[y]
        out.append(name[y])
    assert cycles(p) == cycles(out)
    return tuple(out)


def coefficient_check(d, sigma, t, a, h, s, b, slot, rows, rank_loss, stats):
    k = len(d)
    f, g = [
        tuple(sigma[i] if d[i] == width else i for i in range(k)) for width in (3, 1)
    ]
    coeff = mul(f, a, f, f, g)
    assert mul(inv(f), coeff, f) == t
    positive = [
        [1 + f[i], 1 + i, 1 + a[f[f[i]]]] if d[i] == 3 else [1 + a[i]] for i in range(k)
    ]
    assert b <= rank_loss == nullity((perm(k),), positive)
    h0 = len(parts(a, coeff))
    extra = k + h0 - cycles(a) - cycles(coeff)
    assert h <= h0 and s == k - h0 + extra
    assert h0 - h <= extra + rank_loss
    if plane(a, inv(coeff)):
        assert extra == cycles(mul(a, coeff)) - h0
        stats["plane coefficients"] += 1

    # Substitute X,Y values in every signed row of (7), in a free group.
    prev = inv(sigma)
    level1 = [[-1 - t[i], 1 + i, 1 + t[prev[i]]] if d[i] == 3 else [] for i in range(k)]
    x = [[] for _ in slot]
    y = [[] for _ in slot]
    for i in range(k):
        idx = slot[i, 0]
        y[idx] = [i + 1]
        if d[i] == 3:
            s1, s2 = slot[i, 1], slot[i, 2]
            x[s1] = [t[i] + 1]
            y[s1] = x[s1] + level1[i]
            x[s2] = y[s1]
            y[s2] = x[s2] + level1[prev[i]]
    assert substitute(rows, x + y) == family(positive)
    stats["signed substitutions"] += 1


def check(d, sigma, levels, z, stats):
    k, m = len(d), sum(d)
    delta = tuple(power(sigma, -d[i])[i] for i in range(k))
    cs = [mul(power(sigma, -j), tj, power(sigma, j)) for j, tj in enumerate(levels)]
    a = mul(*cs, delta)
    h = len(parts(sigma, *levels))
    ell = len(parts(delta, *cs))
    p = cycles(delta)
    s = sum(k - cycles(v) for v in levels + [a])
    eq = [[1 + i, 1 + j] for v in [delta] + cs for i, j in enumerate(v)]
    eq += [[1 + power(sigma, -j)[i] for j in range(d[i])] for i in range(k)]
    b = nullity((perm(k),), eq)
    e = p - ell - cycles(sigma) + h
    twice_g = s - k - p + 2 * ell
    assert twice_g >= 0 and twice_g % 2 == 0 and e >= 0 and ell <= cycles(sigma) + b
    assert s - k + h + b == twice_g + e + cycles(sigma) + b - ell

    slots = [(i, j) for i, size in enumerate(d) for j in range(size)]
    slot = {key: i for i, key in enumerate(slots)}
    zero = [slot[i, 0] for i in range(k)]
    jrot = tuple(slot[i, (j + 1) % d[i]] for i, j in slots)
    big = tuple(slot[sigma[i], j] for i, j in slots)
    t = tuple(slot[levels[j][i], j] for i, j in slots)
    w = mul(big, jrot)
    r_y = mul(t, inv(w))
    assert first(r_y, zero) == a
    base = mul(inv(jrot), w, inv(t), jrot, inv(t))
    b0 = first(base, [t[inv(jrot)[i]] for i in zero])
    assert cycles(b0) >= h
    if z is None:
        assert cycles(b0) == 1
        z = inv(b0)
    assert cycles(z) == 1
    z0 = tuple(slot[z[i] if j == 0 else i, j] for i, j in slots)
    p0, q, r = banks(mul(z0, jrot), inv(jrot)), swap(m), banks(t, r_y)
    l = mul(q, p0)
    match = mul(inv(r), q, r)
    assert match[:m] == tuple(m + i for i in w)
    assert cycles(l) == cycles(mul(p0, match)) == m - k + 1
    assert cycles(r) == m + k - s
    assert cycles(mul(l, inv(r))) == cycles(mul(b0, z))
    assert cycles(mul(b0, z)) <= k + 1 - h

    v = mul(r, inv(p0))
    invol, u = swap(2 * m), banks(p0, q)
    other = tuple(2 * m + i for i in v) + inv(v)
    du = mul(other, u)
    assert mul(other, other) == perm(4 * m)
    assert transitive(invol, u) and plane(invol, u)
    assert cycles(du) == m - k + 1
    assert cycles(mul(du, invol)) == cycles(r) + cycles(mul(l, inv(r)))
    numerical = cycles(du) + cycles(mul(du, invol)) == 2 * m + 2
    assert numerical == (cycles(mul(b0, z)) == 1 + s)

    rows = [[-i - 1, 1 + p0[i], -1 - q[r[i]], 1 + r[i]] for i in range(2 * m)] + [[1]]
    loss = nullity((perm(2 * m),), rows)
    assert b <= loss
    if numerical:
        stats["numerical"] += 1
        assert s <= k - h
        if loss == 0:
            assert s == k - h and cycles(b0) == h and twice_g == e == 0
            assert transitive(invol, du) and plane(invol, du)
            assert defect((invol, u, other), MOTHER) == 0
            stats["binary passes"] += 1
    if set(d) <= {1, 3} and all(tj == perm(k) for tj in levels[1:]):
        coefficient_check(d, sigma, levels[0], a, h, s, b, slot, rows, loss, stats)
    stats["actions"] += 1


def main():
    rng = Random(300592)
    stats = Counter()
    for k in range(1, 9):
        for step in range(80):
            d = [rng.choice([1, 3] if step % 2 else range(1, 6)) for _ in range(k)]

            def shuffle(names, k=k):
                result = list(range(k))
                for i, j in zip(names, rng.sample(names, len(names))):
                    result[i] = j
                return tuple(result)

            sigma = perm(k)
            for width in set(d):
                sigma = mul(sigma, shuffle([i for i in range(k) if d[i] == width]))
            levels = [
                shuffle([i for i in range(k) if d[i] > j])
                if j == 0 or step % 2 == 0
                else perm(k)
                for j in range(max(d))
            ]
            check(d, sigma, levels, perm(k, rng.sample(range(k), k)), stats)
        # Positive cyclic systems with binary rank and all levels present.
        if k % 3:
            sigma = perm(k, tuple(range(k)))
            check([3] * k, sigma, [power(sigma, 3), perm(k), perm(k)], None, stats)
    assert all(stats[x] > 0 for x in ("binary passes", "signed substitutions"))
    print(dict(stats))


if __name__ == "__main__":
    main()
