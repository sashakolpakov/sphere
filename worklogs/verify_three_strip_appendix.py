"""Check the two directions before imposing inversion by g."""

from itertools import permutations, product

from verify_flag_three_strips import cycles, inv, mul


def reduced(*words):
    out = []
    for word in words:
        for token in word:
            if out and out[-1] == -token:
                out.pop()
            else:
                out.append(token)
    return tuple(out)


def reverse(word):
    return tuple(-i for i in reversed(word))


def cyclic(word):
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    if not word:
        return ()
    return min(word[i:] + word[:i] for i in range(len(word)))


def pairings(n):
    r = n // 2
    for p in permutations(range(r)):
        for flip in product((0, 1), repeat=r):
            yield (0,) + tuple(
                1 + 2 * p[i] + (b ^ flip[i]) for i in range(r) for b in (0, 1)
            )


def integrate(p, f, L, a, op, neg, one):
    n = len(p)
    x = [None] * n
    i = next(i for i in range(n) if i == f[i])
    x[i] = one
    for step in range(n - 1):
        if step % 2:
            x[f[i]] = neg(x[i])
            i = f[i]
        else:
            x[L[i]] = op(neg(a[p[i]]), x[i], a[i])
            i = L[i]
    z = [None] * n
    pred = inv(p)
    for i in range(n):
        j = L[i]
        z[pred[i]] = op(a[i], neg(x[j]), neg(x[p[j]]), neg(x[p[p[j]]]))
    return x, z


def identities(p, f, L, E3, S, g):
    n = len(p)
    h = n // 2
    a = [()] + [(i, -i)[j : j + 1] for i in range(1, h + 1) for j in range(2)]
    x, z = integrate(p, f, L, a, reduced, reverse, ())
    prev = inv(p)
    for i in range(n):
        assert x[f[i]] == reverse(x[i])
        assert x[L[i]] == reduced(reverse(a[p[i]]), x[i], a[i])
        assert z[i] == reduced(x[i], z[prev[i]], reverse(x[E3[i]]))
        assert a[p[p[p[i]]]] == reduced(x[p[p[i]]], x[p[i]], x[i], z[prev[i]])
    from verify_flag_path import det, parts, plane

    T = mul(E3, S, inv(E3))
    if not plane(S, T):
        return None
    left = list(cycles(S))
    right = list(parts(f, g))
    nodes = len(left) + len(right)
    assert nodes == h + 2
    ends = [
        (
            next(j for j, v in enumerate(left) if i in v),
            len(left) + next(j for j, v in enumerate(right) if E3[i] in v),
        )
        for i in range(n)
    ]
    B = []
    for i in range(n):
        word = reduced(z[S[i]], reverse(z[i]))
        B.append([word.count(j) - word.count(-j) for j in range(1, h + 1)])
    for v in range(nodes):
        for j in range(h):
            assert sum(B[i][j] for i in range(n) if v in ends[i]) == 0

    def complement(edges):
        comp = list(range(nodes))
        keep = []
        for i in edges:
            r, s = ends[i]
            u, v = comp[r], comp[s]
            if u == v:
                keep.append(i)
            else:
                comp = [u if w == v else w for w in comp]
        assert len(keep) == h
        return keep

    keep = complement(range(n))
    if h:
        minor = abs(det([B[i] for i in keep]))
        assert minor == abs(det([B[i] for i in complement(reversed(range(n)))]))

        def gram(rows):
            return [
                [sum(u * v for u, v in zip(x, y, strict=True)) for x in rows]
                for y in rows
            ]

        inc = [[int(u == i) - int(v == i) for u, v in ends] for i in range(nodes - 1)]
        kappa = det(gram(inc))
        assert det(gram(list(zip(*B, strict=True)))) == kappa * minor**2
    return keep


def check(p, exhaustive):
    n = len(p)
    f = tuple(i if i == n - 1 else i ^ 1 for i in range(n))
    L = tuple(0 if i == 0 else 1 + ((i - 1) ^ 1) for i in range(n))
    e = mul(p, L)
    E3 = mul(e, e, e)
    g = mul(E3, f, inv(E3))
    S = mul(inv(p), f)
    keep = identities(p, f, L, E3, S, g)
    zc = list(cycles(S))
    zi = [next(j for j, c in enumerate(zc) if i in c) for i in range(n)]
    piL = mul(inv(p), L)
    piiL = mul(inv(p), piL)
    bar = tuple((p[i] - 1) // 2 for i in range(1, n, 2))
    seeds = [1 + 2 * c[0] for c in cycles(bar)]

    def make(x, z, op, neg):
        v = [op(x[p[p[i]]], x[p[i]], x[i], z[f[i]]) for i in range(n)]
        ti = [op(x[piL[i]], z[piiL[i]], x[p[i]], x[i]) for i in range(n)]
        k = [x[E3[i]] for i in range(n)]
        h = [op(neg(z[i]), x[i], z[f[i]]) for i in range(n)]
        return v, ti, k, h

    x = [(i + 1,) for i in range(n)]
    z = [(n + 1 + j,) for j in zi]
    v, ti, k, h = make(x, z, reduced, reverse)
    assert cyclic(ti[0]) == cyclic(v[0])
    for i in range(n):
        assert cyclic(reduced(ti[p[L[i]]], ti[p[i]])) == cyclic(reduced(v[L[i]], v[i]))
        assert v[p[i]] == reduced(k[L[i]], v[i], reverse(h[i]))
        assert reduced(x[i], z[inv(p)[i]], reverse(k[i])) == reduced(
            z[i], h[i], reverse(k[i])
        )
    if not exhaustive:
        return 0, 0
    C = tuple(permutations(range(3)))
    one = C[0]
    op_table = {(a, b): mul(a, b) for a in C for b in C}
    neg_table = {a: inv(a) for a in C}

    def op(*words):
        out = one
        for w in words:
            out = op_table[out, w]
        return out

    def anti(w, match):
        return all(
            w[i] == (one if i == j else neg_table[w[j]]) for i, j in enumerate(match)
        )

    tried = passed = 0
    for vals in product(C, repeat=n // 2 + len(zc)):
        x = [one] * n
        for i in range(n // 2):
            x[2 * i], x[2 * i + 1] = vals[i], neg_table[vals[i]]
        z = [vals[n // 2 + j] for j in zi]
        v, ti, k, h = make(x, z, op, neg_table.__getitem__)
        old = anti(x, g) and anti(ti, L)
        new = k == h and v[0] == one and all(v[L[i]] == neg_table[v[i]] for i in seeds)
        assert old == new
        if k == h:
            assert anti(x, g)
            for c in cycles(p):
                a = op(*(x[i] for i in c[::-1]))
                b = op(*(k[i] for i in c[::-1]))
                assert a == op(z[c[-1]], b, neg_table[z[c[-1]]])
        tried += 1
        passed += old
    count_new = 0
    for vals in product(C, repeat=n // 2):
        a = [one] + [x for u in vals for x in (u, neg_table[u])]
        x, z = integrate(p, f, L, a, op, neg_table.__getitem__, one)
        good = all(z[i] == z[S[i]] for i in range(n))
        if keep is not None:
            assert good == all(z[i] == z[S[i]] for i in keep)
        if good:
            v, ti, k, h = make(x, z, op, neg_table.__getitem__)
            assert anti(x, g) and anti(ti, L)
            assert all(a[p[p[p[i]]]] == v[i] for i in range(n))
            count_new += 1
    assert count_new == passed
    return tried, passed


if __name__ == "__main__":
    loops = total = solutions = 0
    for n in (1, 3, 5, 7, 9, 11):
        for p in pairings(n):
            a, b = check(p, n <= 5)
            loops += 1
            total += a
            solutions += b
    print(loops, "symbolic programs,", total, "S3 assignments,", solutions, "solutions")
