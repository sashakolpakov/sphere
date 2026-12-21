"""Check the cubic quotient on unrestricted permutations of selected cosets."""

from itertools import permutations

from verify_fixed_coset_joins import joint
from verify_paired_orbits import free, reverse
from verify_permuting_selected_sites import first
from verify_repeated_L import joined
from verify_residue_complements import cycles, inv, mul, prefix
from verify_signed_dual_pair import count, rank
from verify_simultaneous_forest import orbits


def verify(parts, selected, seen):
    a, p, d, t = joined(*parts)
    n = len(selected)
    size = len(a)
    c = mul(d, a)
    ell = mul(inv(d), t)
    assert prefix(p, d) and prefix(d, t) and mul(p, a, a) == mul(c, c, t)
    lam = first(ell, selected)
    alpha = first(a, selected)
    mu = first(mul(inv(a), p, a), selected)
    assert all(selected[alpha[j]] == a[i] for j, i in enumerate(selected))
    assert mul(lam, alpha) == mul(alpha, lam)
    assert all(mu[i] == i or lam[i] == alpha[alpha[i]] for i in range(n))
    for orbit in set(orbits(lam, mu)):
        ix = [i for i, j in enumerate(orbits(lam, mu)) if j == orbit]
        sites = [selected[i] for i in ix]
        u, v, g = first(lam, ix), first(mu, ix), first(alpha, ix)
        assert first(t, sites) == mul(g, v, inv(g), u)
        assert first(mul(a, t, inv(a)), sites) == mul(u, v)
    if count(mu) < n:
        seen.add("nontrivial-mu")
        return
    dual = mul(alpha, alpha, alpha) != lam
    star = mul(inv(lam), alpha)
    if dual:
        assert mul(star, star, star) == inv(lam)
    # Use formal letters to integrate differences around each input's T cycle.
    f = [()] * size
    potential = [(i + 1,) for i in range(n)]
    jumps = [()] * size
    for i, j in enumerate(selected):
        jumps[j] = free(potential[i], reverse(potential[lam[i]]))
    for row in cycles(t):
        for i in row:
            f[t[i]] = free(reverse(jumps[i]), f[i])
        assert not f[row[0]]
    assert all(f[i] == f[d[i]] for i in range(size))
    x = [free(f[i], reverse(f[c[i]])) for i in range(size)]
    z = [free(potential[i], reverse(potential[alpha[i]])) for i in range(n)]
    assert [x[i] for i in selected] == z
    other = [free(potential[lam[i]], reverse(potential[alpha[i]])) for i in range(n)]
    g = [potential[i] for i in lam]
    for j in range(n):
        assert free(g[j], reverse(g[star[j]])) == other[j]
        assert free(g[inv(lam)[j]], reverse(g[star[j]])) == z[j]
    for s in permutations(range(n)):
        sig = list(range(size))
        for i, j in enumerate(s):
            sig[selected[i]] = selected[j]
        tt = mul(t, sig)
        if count(tt) != 1:
            continue
        beta = mul(a, sig, inv(a))
        pp, dd = mul(p, inv(beta)), mul(d, inv(beta))
        if not prefix(pp, dd) or not prefix(dd, tt):
            continue
        aa = mul(a, sig)
        b = mul(alpha, s)
        y = mul(alpha, inv(b))
        assert first(pp, selected) == y
        clock = mul(lam, s)
        assert first(mul(inv(dd), tt), selected) == mul(inv(y), clock)
        if dual:
            b = mul(star, inv(s))
            assert mul(star, inv(b)) == mul(inv(lam), inv(y), lam)
            y = mul(star, inv(b))
            assert mul(y, b, y, b, b) == mul(inv(lam), inv(clock), lam)
        rows = []
        for i in range(size):
            row = [0] * size
            row[i] += 1
            row[aa[i]] += 1
            row[tt[i]] -= 1
            row[c[tt[i]]] -= 1
            rows.append(row)
            word = free(x[i], x[aa[i]], reverse(x[c[tt[i]]]), reverse(x[tt[i]]))
            if i in selected:
                j = selected.index(i)
                assert word == free(z[j], reverse(other[s[j]]))
                if dual:
                    k = s[j]
                    assert reverse(word) == free(
                        other[k], other[b[k]], other[star[b[k]]]
                    )
                else:
                    assert word == free(z[j], z[b[j]], z[alpha[b[j]]])
            else:
                assert not word
        m = count(t)
        b3 = mul(b, b, b)
        w = joint(y, b)
        v = joint(y, b3)
        e = sum(len(vv) % 3 == 0 for vv in cycles(b))
        assert count(y) + count(mul(y, b3)) == n + count(lam) - m + 1
        nullity = size - rank(rows, 3)
        assert nullity >= v - e - count(lam) + m
        if nullity == 1:
            assert w == count(lam) - m + 1 == count(b) and v == w + e
            seen.add("pass")
            if w > 1:
                seen.add("several")
        else:
            seen.add("defect")


def main():
    base = ((0, 5, 4, 6, 8, 7, 2, 1, 3), tuple(range(9)), (1, 2, 0, 3, 4, 6, 5, 8, 7))
    point = ((0,), (0,), (0,))
    pair = ((0, 1), (1, 0), (1, 0))
    seen = set()
    verify([pair], (0, 1), seen)
    backward = (
        (9, 1, 4, 0, 11, 12, 5, 3, 6, 2, 8, 7, 10),
        (0, 2, 1, 3, 4, 5, 6, 8, 7, 9, 10, 11, 12),
        (5, 2, 3, 4, 1, 0, 6, 8, 7, 10, 9, 12, 11),
    )
    verify([backward], (5, 6, 8, 10, 12), seen)
    verify([backward, point], (5, 6, 8, 10, 12, 13), seen)
    for parts in [[base], [base, point]]:
        for extra in [(), (0,)]:
            verify(
                parts, extra + (2, 3, 4, 6, 8) + ((9,) if len(parts) > 1 else ()), seen
            )
    assert seen == {"pass", "defect", "nontrivial-mu", "several"}, seen
    print("Verified restricted orders, the free words and the ternary orbit bound.")


if __name__ == "__main__":
    main()
