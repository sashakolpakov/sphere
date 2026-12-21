"""Check simultaneous joins, the dimension bound and the constructed nullvectors."""

from fractions import Fraction
from itertools import permutations

from verify_residue_complements import clock, cycles, inv, length, prefix
from verify_signed_dual_pair import mul
from verify_simultaneous_forest import orbits


def kernel(rows, n):
    rows = [list(map(Fraction, row)) for row in rows]
    pivot = {}
    for row in rows:
        for i in range(n):
            if not row[i]:
                continue
            if i not in pivot:
                pivot[i] = [x / row[i] for x in row]
                break
            row = [x - row[i] * y for x, y in zip(row, pivot[i])]
    for j in range(n):
        if j in pivot:
            continue
        v = [0] * n
        v[j] = 1
        for i in sorted(pivot, reverse=True):
            v[i] = -sum(x * y for x, y in zip(v, pivot[i]))
        yield v


def representatives(p):
    return {x: j for j, w in enumerate(cycles(p)) for x in w}


def check(a, p, d, t, stats):
    n = len(a)
    c = mul(d, a)
    assert prefix(p, d) and prefix(d, t) and mul(p, a, a) == mul(c, c, t)
    m = len(cycles(t))
    ell = mul(inv(d), t)
    idx = representatives(ell)
    eligible = [i for i in range(n) if idx[i] == idx[a[i]]]
    for perm in permutations(eligible):
        s = list(range(n))
        for i, j in zip(eligible, perm):
            s[i] = j
        s = tuple(s)
        tt = mul(t, s)
        if length(tt) != n - 1:
            continue
        beta = mul(a, s, inv(a))
        pp = mul(p, inv(beta))
        dd = mul(d, inv(beta))
        if not prefix(pp, dd) or not prefix(dd, tt):
            continue
        aa = mul(a, s)
        ll = mul(beta, ell, s)
        assert ll == mul(inv(dd), tt)
        assert mul(dd, aa) == c and mul(pp, aa, aa) == mul(c, c, tt)
        rp = len(cycles(p)) - len(set(orbits(p, beta)))
        rl = len(cycles(ell)) - len(set(orbits(ell, s)))
        u = length(s)
        surplus = rp + rl - u - m + 1
        defect = length(pp) - length(p) + u - 2 * rp
        assert surplus >= 0 and defect >= 0 and defect % 2 == 0
        assert surplus + defect == len(cycles(ll)) - len(set(orbits(ell, s))) - rp
        stats.add(
            (
                surplus,
                defect,
                max(map(len, cycles(s))),
                any(sum(s[i] != i for i in w) > 1 for w in cycles(ell)),
            )
        )
        names = representatives(ll)
        r = len(cycles(ll))
        rows = []
        for w in cycles(p):
            row = [0] * r
            for i in w:
                row[names[beta[i]]] += 1
                row[names[i]] -= 1
            rows.append(row)
        count = 0
        for v in kernel(rows, r):
            count += 1
            big = [v[names[i]] for i in range(n)]
            old = inv(s)
            uvec = [big[old[i]] - big[i] for i in range(n)]
            e = [big[beta[i]] - big[i] for i in range(n)]
            f = {}
            for w in cycles(t):
                f[w[0]] = 0
                for i in w:
                    f[t[i]] = f[i] + uvec[i]
                assert not f[w[0]]
            assert all(f[d[i]] - f[i] == e[i] and f[p[i]] == f[d[i]] for i in range(n))
            x = [f[i] - f[c[i]] for i in range(n)]
            assert all(x[i] + x[aa[i]] == x[tt[i]] + x[c[tt[i]]] for i in range(n))
            assert any(x) == (any(e) or any(uvec))
        assert count >= len(set(orbits(ell, s))) + surplus + defect


def joined(*sets):
    def combine(k):
        ans = []
        for data in sets:
            a, p, d = data
            u = (a, p, d, clock(len(a)))[k]
            n = len(ans)
            ans.extend(n + i for i in u)
        return tuple(ans)

    return tuple(combine(i) for i in range(4))


def main():
    u = ((0, 3, 4, 2, 1), tuple(range(5)), (1, 2, 0, 3, 4))
    v = ((0, 1, 7, 5, 6, 4, 3, 2), (0, 1, 7, 3, 4, 5, 6, 2), (1, 2, 3, 4, 7, 5, 6, 0))
    w = ((0, 3, 2, 7, 1, 4, 6, 5), (2, 1, 6, 5, 4, 3, 0, 7), (1, 2, 3, 4, 5, 6, 0, 7))
    stats = set()
    for parts in ((u, u), (u, v), (u, w), (v, w), (w, w)):
        check(*joined(*parts), stats)
    assert any(defect for _, defect, _, _ in stats)
    assert any(repeated and size > 2 for _, _, size, repeated in stats)
    print(
        "Verified joins with repeated cycles, noninvolutions and rational nullvectors."
    )


if __name__ == "__main__":
    main()
