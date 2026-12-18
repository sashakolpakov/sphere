"""Check the seven-block lift over a group and the two independent choices."""

from verify_neutral_component_formula_at_fixed_sites import orbit_count
from verify_positive_tree_branch_extension import cycles, cyclic_word, inverse, product

Y = (1, 2, 0, 4, 3, 6, 5)
Z = (1, 0, 3, 2, 5, 6, 4)
D = (3, 5, 1, 6, 0, 4, 2)


def mul(*args):
    r = args[-1]
    for a in reversed(args[:-1]):
        r = product(a, r)
    return r


def check_square(y, z, d):
    m = len(d)
    assert mul(d, d) == mul(y, d, z)
    assert orbit_count(y, z) == 1
    assert sum(len(cycles(a)) for a in (y, z, mul(inverse(y), z))) == m + 2


def assemble(s, rows):
    n = len(rows[0])
    return tuple(n * s[i] + j for i, row in enumerate(rows) for j in row)


def cancel(row):
    w = []
    for a in row:
        if w and w[-1] == -a:
            w.pop()
        else:
            w.append(a)
    return tuple(w)


def invword(row):
    return tuple(-a for a in reversed(row))


def labelled(t):
    return (t, [() for _ in t])


def compose(*args):
    p, words = args[-1]
    for q, vals in reversed(args[:-1]):
        words = [cancel(words[i] + vals[j]) for i, j in enumerate(p)]
        p = mul(q, p)
    return (p, words)


def inv(row):
    p, vals = row
    q = inverse(p)
    return q, [invword(vals[i]) for i in q]


def check_lift(p, h, w, k, x):
    n = len(p)

    def length(g):
        return n - len(cycles(g))

    assert (
        sum(
            length(f)
            for f in (p, h, k, mul(inverse(h), w, inverse(p)), mul(inverse(w), k))
        )
        == 2 * n - 2
    )
    assert mul(x, w, inverse(x), h, x, x) == mul(p, x, k)
    identity = tuple(range(n))
    ys = [identity] * 7
    ys[2] = p
    zs = [identity] * 7
    zs[3], zs[5], zs[6] = inverse(h), mul(inverse(w), k), w
    X = x, [(i + 1,) for i in range(n)]
    A = compose(X, labelled(w), inv(X), labelled(h))
    xs = [
        inv(A),
        compose(inv(X), inv(A)),
        A,
        inv(X),
        compose(A, X),
        X,
        compose(X, labelled(w)),
    ]
    check_square(
        assemble(Y, ys), assemble(Z, zs), assemble(D, [pair[0] for pair in xs])
    )
    for i in range(7):
        l, wl = compose(xs[D[i]], xs[i])
        r, wr = compose(labelled(ys[D[Z[i]]]), xs[Z[i]], labelled(zs[i]))
        assert l == r
        if i != 5:
            assert wl == wr
        else:
            j = mul(inverse(x), h, x, x)
            for a in range(n):
                relation = (1 + a, 1 + x[a], -1 - j[a], 1 + w[j[a]], -1 - k[a])
                assert cancel(wl[a] + invword(wr[a])) == cancel(relation)


def propagate(z, d, skip):
    live = set(range(len(d)))
    for _ in d:
        for i, j in enumerate(d):
            if i in skip:
                continue
            v = cyclic_word(
                [a for a in [i + 1, j + 1, -z[i] - 1] if abs(a) - 1 in live]
            )
            if len(v) == 1:
                live.remove(abs(v[0]) - 1)
    return live


def joined(bits):
    y = (1, 3, 4, 0, 2, 6, 7, 5)
    z = (2, 1, 0, 3, 5, 4, 6, 7)
    opts = ((1, 5, 7, 0, 2, 6, 4, 3), (1, 2, 4, 7, 3, 6, 0, 5))
    for d in opts:
        check_square(y, z, d)
        assert not (propagate(z, d, {2, 4}) & {0, 5})
    old = tuple(range(len(bits)))
    p = assemble(old, [y] * len(bits))
    q = assemble(old, [z] * len(bits))
    d = assemble(old, [opts[i] for i in bits])
    sigma = list(range(len(p)))
    for i in range(len(bits) - 1):
        j = 8 * i
        sigma[j + 5], sigma[j + 8] = j + 8, j + 5
    tau = mul(d, sigma, inverse(d))
    y = mul(p, tau)
    z = mul(sigma, q)
    check_square(y, z, d)
    assert not propagate(z, d, set())
    assert len(cycles(d)) == len(bits)
    assert tuple(int(d[i + 1] % 8 == 2) for i in range(0, len(d), 8)) == tuple(bits)
    check_lift(y, tuple(range(len(d))), y, mul(y, z, inverse(y)), mul(d, inverse(y)))
    return y, z


if __name__ == "__main__":
    check_square(Y, Z, D)
    for r in (1, 2, 5, 16):
        assert joined([0] * r) == joined([1] * r) == joined([i % 2 for i in range(r)])
    print("Connected fixed-pair splices and free word identities passed")
    # Test a nonidentity h, without assuming that the quotient vanishes.
    t = (5, 2, 1, 4, 3, 0)
    b = (1, 0, 3, 2, 5, 4)
    h = (4, 5, 2, 3, 0, 1)
    w = mul(t, h)
    check_lift(mul(inverse(w), t, w), h, w, w, mul(h, b))
    print("Nontrivial h and all seven lifted words passed")
