"""Verify the maximal-excess marker schedule in left permutation conventions."""

from verify_positive_tree_branch_extension import cycles, inverse, product


def mul(*items):
    result = items[0]
    for following in items[1:]:
        result = product(result, following)
    return result


def permutation(n, rows):
    p = list(range(n))
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1]):
            p[i] = j
    return tuple(p)


def count(p):
    return len(cycles(p))


def length(p):
    return len(p) - count(p)


def signed_prefix(candidate, signs, clock):
    inv = inverse(candidate)
    signed = tuple(candidate[i] if positive else inv[i] for i, positive in enumerate(signs))
    return length(signed) + length(mul(inverse(signed), clock)) == length(clock)


def check(p, r, signs, expect_pass=False):
    m = len(p)
    all_sites = tuple(range(3 * m))
    s, e, t = [all_sites[j*m:(j+1)*m] for j in range(3)]
    clock = tuple((i + 1) % m for i in range(m))
    q = mul(r, clock)
    x_a = p_a = permutation(3*m, list(zip(s, e)))
    u_c = p_c = permutation(3*m, list(zip(e, t)))
    x_b = permutation(3*m, [t])
    u_b = permutation(3*m, [s])
    x_c = permutation(3*m, [(e[i], t[clock[i]]) for i in range(m)])
    u_a = permutation(3*m, [(e[i], s[clock[i]]) for i in range(m)])
    p_b = permutation(3*m, [s, list(reversed(e)), t])
    assert count(mul(x_a, x_b, x_c)) == 1
    assert mul(inverse(x_a), u_a, inverse(x_b), u_b, inverse(x_c), u_c) == all_sites
    assert p_b == mul(x_b, inverse(u_a), x_a)
    assert [length(v) for v in (mul(p_a, p_c), mul(p_b, p_c), mul(p_b, p_a))] == [2*m, 2*m-1, 2*m-1]
    triangles = [(s[i], t[inverse(p)[i]], e[inverse(q)[i]]) for i in range(m)]
    b = permutation(3*m, [row if pos else row[::-1] for row, pos in zip(triangles, signs)])
    l = mul(b, p_b)
    word_labels = {site: i for i, row in enumerate(triangles) for site in row}
    d, f = mul(p_a, p_c), mul(p_b, p_c)
    for i in range(m):
        row = (s[i], d[s[i]], d[d[s[i]]])
        terms = [(word_labels[j], word_labels[f[j]]) for j in row]
        assert terms == [(i, clock[i]), (q[i], p[clock[i]]), (p[i], r[i])]

    v0 = mul(p, inverse(r))
    u0 = mul(inverse(p), r, p)
    for wheel, directed, refs in ((p_c, v0, signs), (p_a, u0, [signs[p[i]] for i in range(m)])):
        mixed = sum(len({refs[i] for i in row}) == 2 for row in cycles(directed))
        faces = count(mul(l, wheel))
        assert faces <= m+1-2*mixed
        if not mixed:
            assert (faces == m+1) == signed_prefix(directed, refs, clock)
    if expect_pass:
        assert r == p
        assert all(signs)
        assert count(l) == 1 and all(count(mul(l, v)) == m+1 for v in (p_a, p_c))
        assert all(l[l[l[s[i]]]] == s[clock[i]] for i in range(m))


if __name__ == "__main__":
    # A nontrivial nested prefix, a mixed-orientation wheel, and an arbitrary
    # registration with different cycles on the two wheels.
    p = permutation(9, [(0, 5, 7), (1, 3), (8,)])
    check(p, p, [True]*9, expect_pass=True)
    check(p, p, [True, False, True]*3)
    check((5, 2, 4, 1, 0, 3), (1, 3, 5, 0, 4, 2), [True, False]*3)
    print("Verified the tree, distances, ordered words, both signed wheel criteria, and a passing maximal-excess prefix.")
