"""Check the boundary data and group substitutions of the positive cube."""

from random import Random

from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def orbits(x, y):
    return {i: min(piece) for piece in parts(x, y) for i in piece}


def induced(p, marked):
    ids = {i: j for j, i in enumerate(marked)}
    out = []
    for i in marked:
        i = p[i]
        while i not in ids:
            i = p[i]
        out.append(ids[i])
    return tuple(out)


def expand(n, marked, p):
    a = list(range(n))
    for j, i in enumerate(marked):
        a[i] = marked[p[j]]
    return tuple(a)


def plane(c, d):
    return cycles(c) + cycles(d) + cycles(mul(c, d)) == len(c) + 2 * len(parts(c, d))


def join(classes, links):
    groups = dict(classes)
    for row in links:
        labels = {groups[i] for i in row}
        for i, x in groups.items():
            if x in labels:
                groups[i] = min(labels)
    return groups


def check(w, c, x, *, finite=False):
    n = len(w)
    s = len(x)
    d = mul(w, w, c, w)
    y = [inv(w)[i] for i in x]
    p = induced(c, x)
    assert {c[i] for i in x} == set(x)
    c0 = mul(c, inv(expand(n, x, p)))
    d0 = mul(w, w, c0, w)
    delta = induced(d0, y)
    ds = mul(d0, inv(expand(n, y, delta)))
    dp = mul(delta, p)
    assert ds == mul(d, inv(expand(n, y, induced(d, y))))
    assert d == mul(ds, expand(n, y, dp)) == mul(d0, expand(n, y, p))
    assert induced(d, y) == dp and induced(ds, y) == perm(s)
    assert induced(d, y) == mul(delta, p)
    face = tuple(n + i for i in c0) + ds
    sigma = induced(face, x + [n + i for i in y])
    both = p + tuple(s + i for i in dp)
    assert cycles(mul(c, d)) == cycles(face) - cycles(sigma) + cycles(mul(sigma, both))
    base = orbits(c0, ds)
    owners = x + y
    final = join(base, [[owners[i] for i in row] for row in parts(both)])
    assert final == orbits(c, d)
    degree = len(set(base.values()))
    test = (
        plane(c0, ds)
        and len(set(final.values())) == 1
        and (
            cycles(p) + cycles(dp) + cycles(mul(sigma, both))
            == 2 * s + 2 - 2 * degree + cycles(sigma)
        )
    )
    assert test == (transitive(c, d) and plane(c, d))
    # In the residual equation b_i a_{P i}^-1, the two entries of
    # a_{P i} must be inverted in the correct (noncommuting) order.
    a = {i: [-1 - w[w[i]], -1 - w[i]] for i in x}
    rows = [(1 + inv(c)[i], 1 + w[i], 1 + w[w[i]]) for i in range(n)]
    for i in range(n):
        if i in x:
            assert rows[c[i]] == tuple([i + 1] + [-t for t in reversed(a[c[i]])])
        else:
            assert rows[i] == (1 + inv(c0)[i], 1 + w[i], 1 + w[w[i]])
    # Check every coefficient of the boundary gradient.
    for group in set(base.values()):
        u = [int(base[i] == group) for i in range(n)]
        z = [u[w[i]] - u[i] for i in range(n)]
        defect = [z[i] + z[c[w[i]]] + z[w[c[w[i]]]] for i in range(n)]
        assert all(defect[i] == 0 for i in set(range(n)) - set(y))
        for i in range(s):
            assert defect[y[i]] == u[y[dp[i]]] - u[y[i]] + u[x[i]] - u[x[p[i]]]
    if finite:
        assert test
        marked = join(orbits(c0, d0), zip(x, y, strict=True))
        assert marked == orbits(c0, w)
        # Reconstruct W along the specified arrows from one seed per piece.
        for piece in parts(c0, w):
            seen = {piece[0]}
            stack = [piece[0]]
            while stack:
                i = stack.pop()
                adjacent = [c0[i], d0[i]]
                if i in x:
                    adjacent.append(y[x.index(i)])
                if i in y:
                    adjacent.append(x[y.index(i)])
                for j in adjacent:
                    if j not in seen:
                        seen.add(j)
                        stack.append(j)
            assert seen == set(piece)
    return delta


def main():
    w = perm(10, (0, 1, 2), (3, 4, 5), (6, 7, 8))
    c = perm(10, (0, 4), (1, 5, 7), (2, 6), (3, 9, 8))
    for part in [*parts(c), list(range(10)), [0, 4, 3, 9, 8]]:
        assert check(w, c, part, finite=True) == perm(len(part))
    # C=1, W full of order prime to three. Consecutive triples then
    # force z constant and z^3=1. The transfer need not have delta=1.
    w = perm(11, list(range(11)))
    x = [0, 3, 6, 9]
    assert cycles(check(w, perm(11), x, finite=True)) == 1
    rng = Random(812)
    for n in (2, 3, 5, 8, 17, 23):
        for _ in range(15):
            w = tuple(rng.sample(range(n), n))
            c = tuple(rng.sample(range(n), n))
            rows = parts(c)
            x = [i for row in rng.sample(rows, rng.randint(1, len(rows))) for i in row]
            check(w, c, x)
    for n in (3, 5, 7, 9):
        p = perm(n, list(range(n)))
        r = tuple(rng.sample(range(n), n))
        delta = mul(inv(r), inv(p), r, inv(p))
        a = mul(p, inv(r))
        assert mul(a, a) == mul(inv(delta), inv(r), inv(r))
        for row in parts(mul(inv(p), r)):
            if len(row) % 2:
                continue
            v = [0] * n
            for i, j in enumerate(row):
                v[j] = (-1) ** i
            u = [0]
            for j in range(n - 1):
                u.append(u[-1] + v[j])
            assert all(u[inv(p)[r[j]]] - u[r[j]] == u[p[j]] - u[j] for j in range(n))
    print("Exposed rotations, boundary words, gradient and registration checks passed.")


if __name__ == "__main__":
    main()
