"""Check the six-letter mother reduction on the actual labelled returns."""

from collections import deque
from fractions import Fraction
from math import gcd

from verify_paired_period_six import determinant, inv, mul
from verify_period_six_wiring import components, count, cycles, inverse, reduce_word


def product(*args):
    return reduce_word(tuple(x for chunk in args for x in chunk))


def integrate(u, v, x, y):
    # Left increments along u,v. The base is 0.
    values = [None] * len(u)
    values[0] = ()
    queue = deque([0])
    while queue:
        i = queue.popleft()
        for step, label in ((u, x), (v, y)):
            j = step[i]
            value = product(label[i], values[i])
            if values[j] is None:
                values[j] = value
                queue.append(j)
            assert values[j] == value
    assert None not in values
    return values


def labelled_product(*arrows):
    sites = list(range(len(arrows[0][0])))
    labels = [() for _ in sites]
    for dest, letters in reversed(arrows):
        labels = [product(w, letters[i]) for i, w in zip(sites, labels)]
        sites = [dest[i] for i in sites]
    return sites, labels


def read(steps):
    # The sites visited just before the last arrow of a two-step word.
    first, second = steps
    return {frozenset(first[i] for i in orbit) for orbit in cycles(mul(second, first))}


def sets(u):
    return {frozenset(orbit) for orbit in cycles(u)}


def rank(a):
    a = [list(map(Fraction, row)) for row in a]
    top = 0
    for i in range(len(a[0])):
        j = next((j for j in range(top, len(a)) if a[j][i]), None)
        if j is None:
            continue
        a[j], a[top] = a[top], a[j]
        for k in range(top + 1, len(a)):
            if a[k][i]:
                q = a[k][i] / a[top][i]
                a[k] = [v - q * w for v, w in zip(a[k], a[top])]
        top += 1
    return top


def check(a, c, d, f):
    n = len(a)
    one = list(range(n))
    b = mul(inv(c), inv(a))
    e = mul(inv(f), inv(d))
    w = mul(f, a)
    v = mul(c, d)
    cap = mul(inv(d), c, d)
    assert mul(e, inv(c), f, inv(b), d) == a
    assert mul(v, w) == mul(w, v)

    def orbits(p, q):
        return len(set(components(p, dict(enumerate(q))).values()))

    for first, second in ((a, c), (f, d)):
        assert count(first) + count(second) == n + 1
        assert orbits(first, second) == 1
    assert orbits(w, v) == 1

    assert read((a, b)) == sets(mul(a, c, inv(a)))
    assert read((c, b)) == sets(a)
    assert sets(mul(f, e)) == sets(d)
    assert read((d, e)) == sets(mul(d, f, inv(d)))

    z = [()] + [(i,) for i in range(1, n)]
    empty = [()] * n

    def grad(pot, p):
        return [product(inverse(pot[i]), pot[p[i]]) for i in one]

    bare_a, bare_b, bare_c = (a, empty), (b, empty), (c, empty)
    ld, le, lf = ((p, grad(z, p)) for p in (d, e, f))
    for word in [
        (bare_a,),
        (bare_c,),
        (bare_b, bare_a),
        (bare_b, bare_c),
        (ld,),
        (lf,),
        (lf, le),
        (le, ld),
    ]:
        p, labels = labelled_product(*word)
        for orbit in cycles(p):
            assert not product(*(labels[i] for i in orbit))
    lw = labelled_product(lf, bare_a)
    lv = labelled_product(bare_c, ld)
    rhs = labelled_product(le, (inv(c), empty), lf, (inv(b), empty), ld)
    assert labelled_product(lv, lf, rhs) == labelled_product(lw, lv)
    x = [product(z[a[i]], inverse(z[i])) for i in one]
    y = [product(z[v[i]], inverse(z[d[i]])) for i in one]
    assert integrate(a, c, x, [y[inv(d)[i]] for i in one]) == z
    for p, labels in ((a, x), (cap, y)):
        for orbit in cycles(p):
            assert not product(*(labels[i] for i in reversed(orbit)))
    left = labelled_product(lw, lv)[1]
    right = labelled_product(lv, lw)[1]
    matrix = []
    for i in one:
        assert left[i] == product(
            inverse(z[i]), inverse(y[i]), inverse(x[v[i]]), z[w[v[i]]]
        )
        assert right[i] == product(
            inverse(z[i]), inverse(x[i]), inverse(y[w[i]]), z[v[w[i]]]
        )
        row = product(left[i], inverse(right[i]))
        matrix.append([row.count(j) - row.count(-j) for j in range(1, n)])
    defect = orbits(a, f) + orbits(c, d) - 2
    assert n - 1 - rank(matrix) >= defect
    if defect:
        return
    assert count(w) == count(v) == 1
    assert abs(determinant(matrix[1:])) == n
    h = integrate(a, f, x, empty)
    k = integrate(cap, d, y, empty)
    g = [product(inverse(h[i]), k[i]) for i in one]
    assert g[0] == ()
    for i in one:
        assert h[f[i]] == h[i] and k[d[i]] == k[i]
        assert product(inverse(h[w[v[i]]]), x[v[i]], y[i], k[i]) == g[v[i]]
        assert product(inverse(h[w[v[i]]]), y[w[i]], x[i], k[i]) == product(
            g[w[v[i]]], inverse(g[w[i]]), g[i]
        )
    # Evaluate the relation on a generator of C_n.
    power = [None] * n
    i = 0
    for j in one:
        power[i] = j
        i = v[i]
    assert i == 0 and None not in power
    for j in one:
        assert (power[v[j]] - power[j]) % n == 1 % n


def main():
    def example(n, r, s, t):
        # Reflections give W a shift by r and V a shift by t.
        def refl(offset):
            return [(offset - i) % n for i in range(n)]

        assert gcd(s, n) == gcd(s - t - r, n) == gcd(r, t, n) == 1
        check(refl(0), refl(s), refl(s - t), refl(r))

    for n in range(1, 34, 2):
        example(n, 1, 1, 1)
        example(n, 0, 1, -1)
        if n % 3:
            example(n, 1, 2, 3)
    example(35, 5, 1, 7)
    for n in range(1, 14):
        ident = list(range(n))
        full = ident[1:] + ident[:1]
        check(ident, full, ident, inv(full))
    print("Six-letter return labels, component defect and cyclic determinant verified.")


if __name__ == "__main__":
    main()
