"""Compare triangular returns in the three-site mother with the tree equations."""

from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_independent_permutation_three_sites import lists, normal
from verify_klein_original_letters import plane
from verify_modular_edge_phases import count_components, rank
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_reversing_the_poles import back, times
from verify_three_active_roles import ids


def tree_basis(c, w):
    """Propagate from a_0 to recover both lists in the free z basis."""
    left, right = ids(c), ids(w)
    a, d = {left[0]: ()}, {}
    while len(a) + len(d) < len(c) + 1:
        size = len(a) + len(d)
        for i, (l, r) in enumerate(zip(left, right)):
            if l in a:
                d[r] = times((i + 1,), back(a[l]))
            elif r in d:
                a[l] = times(back(d[r]), (i + 1,))
        assert size < len(a) + len(d)
    x = [a[l] for l in left]
    y = [d[r] for r in right]
    for i, z in enumerate(zip(y, x)):
        assert times(*z) == (i + 1,)
    return x, y


def test(c, w, s, k):
    n = len(k)
    idx = tuple(range(n))
    x = mul(c, w)
    assert len(cycles(c)) + len(cycles(w)) == n + 1
    assert len(cycles(x)) == 1 and prefix(s, x)
    p, q, v = mul(s, inv(k)), mul(c, k, inv(s)), mul(inv(k), w, k)
    assert mul(q, s, v, inv(s), p) == x
    d = tuple(n + i for i in p) + q + tuple(2 * n + i for i in v)
    c0 = tuple((i + n) % (3 * n) for i in range(3 * n))
    f = inv(x) + tuple(2 * n + i for i in inv(s)) + tuple(n + i for i in s)
    coeff = (
        count_components(p, q, v) == 1
        and len(cycles(q)) + len(cycles(mul(v, p))) == n + 1
    )
    assert plane(d) == coeff
    if n >= 3:
        assert [r for r in cycles(f) if len(r) > 2] == list(cycles(inv(x)))
        assert mul(inv(p), s) == k
    df = mul(d, f)
    direct = cycles(f) + cycles(mul(inv(c0), f)) + cycles(df)
    raw = [tuple(i + 1 for i in row) for row in direct]
    defect = 3 * n - rank(raw)

    # Check the potential substitution, including the order on the V arrows.
    a = [(i,) if i else () for i in idx]
    labels = [back(a[i % n]) + a[f[i] % n] for i in range(3 * n)]
    assert not normal(lists(f, labels) + lists(mul(inv(c0), f), labels))
    rows = lists(df, labels)
    assert defect == n - 1 - rank(rows)
    ki = inv(k)
    e = [times(back(a[ki[j]]), a[p[j]]) for j in idx]
    y = [times(e[j], back(a[j])) for j in idx]
    for j in idx:
        r, t, u = x[j], n + p[j], 2 * n + v[ki[j]]
        assert (df[r], df[t], df[u]) == (t, u, r)
        assert times(labels[r], labels[t], labels[u]) == times(
            back(a[r]), back(y[j]), y[w[j]], a[w[j]]
        )
    # Check that the split equations preserve all mod-2 and small S3 solutions.
    b, h = tree_basis(c, w)
    differences = [times(back(b[i]), b[s[i]]) for i in idx]
    split = [times(back(b[k[i]]), back(h[k[i]]), differences[i]) for i in idx]
    assert defect == n - rank(split)
    if n <= 5:
        assert s3_homs(*reduced_group(n - 1, rows)) == s3_homs(*reduced_group(n, split))
    if p == idx and coeff or all(not r for r in differences):
        assert defect == 0
    if c == idx:
        b0 = mul(k, s, ki, ki)
        assert mul(k, k) == mul(inv(b0), k, s)
        assert coeff == prefix(inv(b0), x)
        assert len(cycles(q)) == len(cycles(b0))
        assert len(cycles(mul(v, p))) == len(cycles(mul(x, b0)))
        for i in idx:
            assert differences[i] == times((-i - 1, s[i] + 1))
    return coeff, defect, differences


def cut(x, rng):
    y = list(x)
    for _ in range(rng.randrange(len(x) + 1 - len(cycles(x)))):
        row = rng.choice([r for r in cycles(y) if len(r) > 1])
        i, j = rng.sample(row, 2)
        y[i], y[j] = y[j], y[i]
    assert prefix(tuple(y), x)
    return tuple(y)


def main():
    rng = Random(9285)
    total = admissible = 0
    for n in range(1, 25):
        idx = tuple(range(n))
        x = clock(n)
        for _ in range(12):
            c = cut(x, rng)
            w = mul(inv(c), x)
            s = cut(x, rng)
            k = tuple(rng.sample(idx, n))
            cp, u = cut(c, rng), cut(w, rng)
            perm = mul(u, inv(k))
            v = mul(inv(k), w, k)
            coeff, _, diff = test(c, w, mul(cp, u), k)
            total += 1
            admissible += coeff
            assert all(diff[i] == times((-i - 1, u[i] + 1)) for i in idx)
            assert coeff == (
                count_components(mul(cp, perm), c, v) == 1
                and len(cycles(mul(inv(cp), c, inv(perm))))
                + len(cycles(mul(cp, perm, v)))
                == n + 1
            )
            # Permute any independent set within W, using U=W.
            t = set()
            wi = inv(w)
            for i in k:
                if w[i] != i and w[i] not in t and wi[i] not in t:
                    t.add(i)
            a = list(idx)
            for i, j in zip(sorted(t), rng.sample(sorted(t), len(t))):
                a[i] = j
            coeff, defect, _ = test(c, w, mul(cp, w), mul(inv(a), w))
            assert defect == 0
            total += 1
            admissible += coeff
            for data in ((c, w, s, k), (c, w, s, s), (idx, x, s, k), (x, idx, s, s)):
                ok, _, _ = test(*data)
                total += 1
                admissible += ok
    print(
        f"Verified {total} substitutions including {admissible} admissible coefficient systems."
    )


if __name__ == "__main__":
    main()
