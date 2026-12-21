"""Test the two-way substitutions and the exact closed positive presentation."""

from itertools import product

from verify_all_commuting_registers import invariants
from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_one_conjugator_words import count
from verify_register_first_return import S3, evaluation, hom
from verify_residue_complements import cycles, inv, mul
from verify_shifted_binary_products import group_rows, output, positive


def solutions(m, rows, perm):
    for values in product(S3, repeat=len(cycles(perm))):
        g = {i + 1: a for c, a in zip(cycles(perm), values, strict=True) for i in c}
        if all(evaluation(row, g) == S3[0] for row in rows):
            yield tuple(g[i + 1] for i in range(m))


def check(x):
    m = len(x)
    d = tuple((i + 1) % m for i in range(m))
    c = inv(d)
    y = mul(d, d, inv(x), c)
    h = mul(x, inv(y))
    a = mul(d, x, c)
    pi = mul(d, a)
    b = mul(inv(pi), d, d, d, inv(pi))
    ok, rows = group_rows(pi, -1, 3)
    assert ok and len(cycles(x)) + len(cycles(h)) == m + 1
    rows.append([pi[c[0]] + 1, pi[c[c[0]]] + 1, -1])
    alt = [[i + 1, d[i] + 1, -x[i] - 1] for i in x] + [[x[i] + 1, -y[i] - 1] for i in x]
    assert invariants(m, rows) == invariants(m, alt)
    if m <= 8:
        zsol = set(solutions(m, alt, h))
        xsol = set(solutions(m, rows, b))
        assert xsol == {tuple(inv(z[c[a[i]]]) for i in range(m)) for z in zsol}
        assert zsol == {
            tuple(mul(v[inv(a)[i]], inv(v[i])) for i in range(m)) for v in xsol
        }
        assert len(xsol) == hom(m, rows, {}) == hom(m, alt, {})
    s, v, _, _ = output(pi, -1, 3)
    assert len(s) == 24 * m + 4
    assert len(cycles(mul(inv(s), inv(v), s, v))) == 8 * m
    k, r = positive(v, v, s)
    assert invariants(k, r) == invariants(m, alt)
    if m <= 8:
        assert s3_homs(*reduced_group(k, r)) == len(xsol)
    if not reduced_group(m, alt)[0]:
        assert count(s, mul(inv(v), s, v)) == 1
        assert not reduced_group(k, r)[0]


def main():
    for m in range(3, 10):
        check(tuple(range(m)))
    for x in [
        (2, 0, 1),
        (0, 2, 3, 1),
        (0, 2, 4, 3, 1),
        (0, 1, 3, 5, 4, 2),
        (0, 2, 1, 5, 4, 6, 7, 3),
    ]:
        check(x)
    print(
        "Verified both substitutions, coset actions, cycle counts and group comparisons."
    )


if __name__ == "__main__":
    main()
