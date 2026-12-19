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


def schedule(m):
    sites = tuple(range(3*m))
    s, e, t = sites[:m], sites[m:2*m], sites[2*m:]
    p_a = permutation(3*m, list(zip(s, e)))
    p_c = permutation(3*m, list(zip(e, t)))
    p_b = permutation(3*m, [s, list(reversed(e)), t])
    return s, e, t, p_a, p_b, p_c


def check_pure_outputs(v):
    k = len(v)
    h = tuple((i+1) % k for i in range(k))
    r = mul(inverse(v), h, v)
    m = 2*k
    s, e, t, p_a, p_b, p_c = schedule(m)
    chunks = [[e[2*i+1], e[2*i], s[2*i], t[2*i], s[2*v[i]+1], t[2*v[i]+1]] for i in cycles(r)[0]]
    l = permutation(3*m, [sum(chunks, [])])
    assert all(count(mul(l, w)) == m+1 for w in (p_a, p_c))
    b = mul(l, inverse(p_b))
    assert count(b) == m
    for i in range(k):
        row = [e[2*i+1], s[2*h[i]], t[2*i+1], s[2*v[i]+1], t[2*v[i]]]
        assert b[e[2*i]] == e[2*i]
        assert all(b[x] == y for x, y in zip(row, row[1:] + row[:1]))


def check_output_cycle_roots(sigma, roots):
    k = len(sigma)
    h = tuple((i + 1) % k for i in range(k))
    assert length(sigma) + length(mul(sigma, h)) == k - 1
    parts = [set(row) for row in cycles(sigma)]
    assert all(len(row & roots) == len({h[i] for i in row} & roots) == 1 for row in parts)
    q = len(parts)
    m = 2 * k
    s, e, t, p_a, p_b, p_c = schedule(m)
    a, u = s[::2], s[1::2]
    b, d = t[::2], t[1::2]
    z, c = e[::2], tuple(e[(2*j - 1) % m] for j in range(k))
    pure = [tuple(z[j] for j in row) for row in cycles(sigma)]
    base = permutation(3*m, pure + [(a[j], c[j], b[j], d[j]) for j in range(k)])
    direct, switches = list(pure), []
    for j in range(k):
        if j in roots:
            direct.append((a[j], d[j], u[j], b[j], c[j]))
            switches.extend([(c[j], d[j]), (b[j], a[j], u[j])])
        else:
            direct.extend([(a[j], c[j], b[j], d[j]), (u[j],)])
    output = permutation(3*m, direct)
    assert count(output) == m and output == mul(permutation(3*m, switches), base)
    probes = [p_b, mul(p_b, p_c), mul(p_b, p_a)]
    assert [count(mul(base, v)) for v in probes] == [1+q, k+count(mul(sigma, h)), 2*k+q+1]
    assert [count(mul(output, v)) for v in probes] == [1, 2*k+1, 2*k+1]
    label = {site: i for i, row in enumerate(cycles(output)) for site in row}
    dead = set()
    for j in range(k):
        assert label[a[j]] == label[c[j]] == label[b[j]] == label[d[j]]
        dead.add(label[a[j]])
    assert all(label[u[j]] in dead for j in roots)
    dead.update(label[z[j]] for j in roots)
    assert all(label[z[j]] in dead for j in range(k))
    dead.update(label[u[j]] for j in range(k))
    assert len(dead) == m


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
    check_pure_outputs(p)
    for degree in (2, 3, 11, 27):
        check_output_cycle_roots(tuple((j-1) % degree for j in range(degree)), {degree//2})
    check_output_cycle_roots(permutation(6, [(0, 1), (2, 5), (3, 4)]), {1, 3, 5})
    check_output_cycle_roots(permutation(6, [(0, 5, 3), (1, 2), (4,)]), {2, 4, 5})
    print("Verified both signed wheel criteria and the passing families with pure outputs of positive density or unbounded length.")
