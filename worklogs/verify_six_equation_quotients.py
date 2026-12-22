"""Verify both noncrossing prefixes and the subgroup orbit substitution."""

from itertools import permutations
from random import Random

from verify_residue_complements import clock, inv, mul
from verify_six_equation_lift import charts
from verify_three_letter_square_root import c, orbits


def check_charts(n):
    tau = clock(n)
    for q in permutations(range(n)):
        for ell in permutations(range(n)):
            h = mul(inv(q), ell)
            a, b = charts(q, ell, ell)
            assert a == (
                c(q) + c(ell) == n + c(h) and c(h) + c(mul(inv(h), tau)) == n + 1
            )
            assert b == (c(ell) + c(mul(inv(ell), tau)) == n + 1)
            if a:
                assert {frozenset(row) for row in orbits(q, ell)} == {
                    frozenset(row) for row in orbits(h, h)
                }
                assert c(inv(q)) + c(mul(q, tau)) == n + 1


def main():
    for n in range(1, 6):
        check_charts(n)
    rng = Random(1728)
    nontrivial = 0
    for _ in range(500):
        n = rng.randrange(2, 12)
        t, q, e = (tuple(rng.sample(range(n), n)) for _ in range(3))
        if n >= 5 and rng.randrange(4) == 0:
            q = tuple(range(n))
            t = clock(n)
            f = list(q)
            f[-4], f[-3] = f[-3], f[-4]
            e = tuple(f)
        back = inv(t)
        d = mul(back, back, back)
        ell = mul(inv(d), inv(q), t, inv(e), d)
        l_inv = inv(ell)
        assert mul(back, q, d) == mul(inv(e), d, l_inv)
        assert mul(q, d, ell, inv(d), e) == t
        vals = {}
        for component in orbits(q, ell, e):
            value = tuple(rng.sample(range(4), 4))
            vals.update(dict.fromkeys(component, value))
        z = [mul(vals[i], inv(vals[back[i]])) for i in range(n)]
        D = [mul(z[i], z[back[i]], z[back[back[i]]]) for i in range(n)]
        assert all(mul(D[i], z[q[d[i]]]) == D[l_inv[i]] for i in range(n))
        nontrivial += any(v != (0, 1, 2, 3) for v in z)
    assert nontrivial
    print(
        "Prefix tests through five names, with",
        nontrivial,
        "nonconstant orbit witnesses",
    )


if __name__ == "__main__":
    main()
