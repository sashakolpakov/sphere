"""Check common-run contractions and splitting of L cycles."""

from itertools import combinations
from random import Random

from verify_commutator_comparison import move
from verify_generation_folds import check
from verify_residue_complements import cycles, from_cycles, inv
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import count, cycle_names
from verify_stopping_h import linear, wheel
from verify_twin_tour import orb


def keep(a, sites):
    ids = {i: j for j, i in enumerate(sites)}
    z = []
    for i in sites:
        j = a[i]
        while j not in ids:
            j = a[j]
        z.append(ids[j])
    return tuple(z)


def reduction(p, v, d):
    n = len(d)
    mu = nu = tuple(range(n))
    check(p, v, d, n <= 5)
    ell = count(prod(inv(v), p))
    merges = len(orb(p, d)) + len(orb(v, d)) - 2
    for _ in range(merges):
        l = prod(inv(v), p)

        def pick(a, l=l):
            z = {i: t for t, row in enumerate(orb(a, d)) for i in row}
            return next(
                (
                    move(n, i, j)
                    for row in cycles(l)
                    for i, j in combinations(row, 2)
                    if z[i] != z[j]
                ),
                None,
            )

        m = pick(p)
        if m:
            p, mu = prod(p, m), prod(mu, m)
        else:
            m = pick(v)
            v, nu = prod(v, m), prod(nu, m)
        check(p, v, d, n <= 5)
    assert len(orb(p, d)) == len(orb(v, d)) == 1
    assert count(prod(inv(v), p)) == ell + merges
    assert 2 * n - count(mu) - count(nu) == merges
    if count(d) == 1:
        return
    for s in [tuple(i for i in range(n) if d[i] != i)]:
        if not s:
            return
        a, b, f = keep(p, s), keep(v, s), keep(d, s)
        assert prod(f, a) == keep(prod(d, p), s)
        assert prod(f, b) == keep(prod(d, v), s)
        check(a, b, f, len(s) <= 5)
    p, v, d = a, b, f
    n = len(d)
    l = prod(inv(v), p)
    s = tuple(i for i in range(n) if l[i] != i)
    if not s:
        return
    runs = []
    for i in s:
        z = [i]
        while p[z[-1]] not in s:
            z.append(p[z[-1]])
        runs.append(tuple(z))
    rho = from_cycles(runs)
    assert count(rho) + count(d) - len(orb(rho, d)) == n
    dr = prod(d, rho)
    assert count(dr) == len(orb(rho, d))
    a, b, f = keep(p, s), keep(v, s), keep(dr, s)
    assert prod(f, a) == keep(prod(d, p), s)
    assert prod(f, b) == keep(prod(d, v), s)
    assert prod(inv(b), a) == keep(l, s)
    assert len(orb(a, f)) == len(orb(b, f)) == 1
    check(a, b, f, len(s) <= 5)


def main():
    for p, v, d in [wheel(3), linear(1), linear(2)]:
        reduction(inv(p), inv(v), d)
    rng = Random(280)
    for n in range(2, 13):
        for _ in range(15):
            p = tuple(rng.sample(range(n), n))
            v = tuple(rng.sample(range(n), n))
            if len(orb(p, v)) != 1:
                continue
            q, w = p, v
            d = tuple(range(n))
            for _ in range(n):
                rows = [cycle_names(t) for t in (d, q, w)]
                options = []
                for i, j in combinations(range(n), 2):
                    if rows[0][i] == rows[0][j]:
                        continue
                    if sum(row[i] == row[j] for row in rows[1:]) != 1:
                        continue
                    if not all(
                        row[i] == row[j]
                        or not any(i in z and j in z for z in orb(r, d))
                        for row, r in zip(rows[1:], (p, v), strict=True)
                    ):
                        continue
                    options.append((i, j))
                if not options:
                    break
                op = move(n, *rng.choice(options))
                q, w, d = (prod(op, t) for t in (q, w, d))
            reduction(p, v, d)
    print("Splits, first returns, cycle counts and common-run forests verified.")


if __name__ == "__main__":
    main()
