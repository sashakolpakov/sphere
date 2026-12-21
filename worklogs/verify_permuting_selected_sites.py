"""Check switch characters in the four-block action."""

from itertools import permutations, product

from verify_cubic_sequence import rank5
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_signed_dual_pair import count, cycle_names
from verify_simultaneous_forest import orbits


def first(p, marked):
    def step(i):
        j = p[i]
        while j not in marked:
            j = p[j]
        return marked.index(j)

    return tuple(map(step, marked))


def check(blocks, seen, repeated=False):
    a = []
    p = []
    d = []
    t = []
    marked = []
    for r, s, v, sites in blocks:
        n = len(a)
        for row, z in zip(
            [a, p, d, t, marked], [r, s, v, clock(len(r)), sites], strict=True
        ):
            row.extend(n + i for i in z)
    n = len(a)
    b = len(marked)
    m = len(blocks)
    c = mul(d, a)
    l = mul(inv(d), t)
    assert prefix(p, d) and prefix(d, t) and mul(p, a, a) == mul(c, c, t)
    names = cycle_names(l)
    assert all(names[i] == names[a[i]] for i in marked) and (
        repeated or len({names[i] for i in marked}) == b
    )
    mu = first(p, [a[i] for i in marked])
    lam = first(l, marked)
    if repeated:
        assert count(mu) == b
    for s in permutations(range(b)):
        sigma = list(range(n))
        for i, j in enumerate(s):
            sigma[marked[i]] = marked[j]
        tau = mul(a, sigma, inv(a))
        aa, dd, pp, tt = (
            mul(a, sigma),
            mul(d, inv(tau)),
            mul(p, inv(tau)),
            mul(t, sigma),
        )
        ll = mul(inv(dd), tt)
        assert mul(pp, aa, aa) == mul(c, c, tt) and mul(dd, aa) == c
        assert first(ll, marked) == mul(s, lam, s)
        assert count(l) - count(ll) == count(lam) - count(mul(lam, s, s))
        legal = count(tt) == 1 and prefix(dd, tt) and prefix(pp, dd)
        even = [v for v in cycles(s) if not len(v) % 2]
        e = len(even)
        if repeated:
            assert count(pp) - count(p) == count(s) - b
            if legal:
                sq = mul(s, s)
                v = len(set(orbits(lam, sq)))
                w = len(set(orbits(lam, s)))
                assert e == m - 1 == v - w == count(lam) - w
                assert count(lam) + count(sq) + count(mul(lam, sq)) == b + 2 * v
                if m > 1 and count(lam) < b:
                    seen.add("repeated")
                if any(len(row) > 2 for row in cycles(s)):
                    seen.add("long")
            continue
        o = len(set(orbits(mu, s)))
        if legal:
            assert m - 1 <= count(mu) - o
            assert 2 * (count(mu) - o) + 1 - m <= e
        rows = []
        for i in range(n):
            row = [0] * n
            row[i] += 1
            row[aa[i]] += 1
            row[tt[i]] -= 1
            row[c[tt[i]]] -= 1
            rows.append(row)
        if legal and rank5(rows) == n - 1:
            assert e == count(mu) - o == m - 1
            assert count(mu) + count(s) + count(mul(mu, inv(s))) == b + 2 * o
            if m > 1:
                seen.add("tree")
        for values in product((-1, 0, 1), repeat=e):
            if not any(values):
                continue
            r = [0] * n
            for v, y in zip(even, values, strict=True):
                for j, i in enumerate(v):
                    r[marked[i]] = y * (-1) ** j
            u = [r[i] for i in inv(a)]
            if any(sum(u[j] for j in v) for v in cycles(p)):
                continue
            f = [0] * n
            for row in cycles(t):
                for j in row[1:]:
                    i = inv(t)[j]
                    f[j] = f[i] + r[i]
            assert all(
                f[d[i]] - f[i] == f[p[i]] - f[i] == u[i] and f[t[i]] - f[i] == r[i]
                for i in range(n)
            )
            assert all(f[a[i]] == f[i] for i in marked)
            x = [f[i] - f[c[i]] for i in range(n)]
            assert len(set(x)) > 1
            assert all(x[i] + x[aa[i]] == x[tt[i]] + x[c[tt[i]]] for i in range(n))
            seen.add("character")


def main():
    s = ((0, 2, 5, 1, 4, 3), (0, 4, 2, 3, 1, 5), (5, 3, 2, 4, 1, 0), (0, 1))
    v = ((0, 1), (1, 0), (1, 0), (0, 1))
    r = ((0, 5, 4, 1, 2, 3), (1, 0, 5, 4, 3, 2), clock(6), (0,))
    seen = set()
    for blocks in [(s, r), (v, v, v), (s, v, r), (v, s, v)]:
        check(blocks, seen)
    large = (*s[:3], (0, 1, 4))
    for blocks in [(large,), (large, r), (large, large), (large, large, r)]:
        check(blocks, seen, True)
    assert {"tree", "character", "repeated", "long"} == seen
    print("Verified the first returns, alternating characters and tree equality.")


if __name__ == "__main__":
    main()
