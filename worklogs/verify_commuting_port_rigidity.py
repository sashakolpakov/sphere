"""Check the modular left dependency for commuting switches of a pure square."""

from itertools import product

from verify_long_coprime_changes import TABLE, Y0, Z0, disjoint
from verify_three_moved_letters import cycles, inverse, mul, orbit_labels, word_group


def rotate(n, items):
    r = list(range(n))
    for i, j in zip(items, items[1:] + items[:1]):
        r[i] = j
    return tuple(r)


def first(a, s):
    r = list(range(len(a)))
    for i in s:
        j = a[i]
        while j not in s:
            j = a[j]
        r[i] = j
    return tuple(r)


def switch(k, y, z, s, r):
    image = {k[i] for i in s}
    assert image.isdisjoint(s) and {z[i] for i in image} == image
    assert all(i in s or i == j for i, j in enumerate(r))
    u = mul(k, mul(r, inverse(k)))
    assert mul(u, z) == mul(z, u)
    k1, z1 = mul(k, u), mul(z, r)
    assert mul(k1, k1) == mul(y, mul(k1, z1))
    assert all(k[i] == k1[i] for i in s)
    return k1, z1


def dual(k, y, z, s):
    n = len(k)
    ik = inverse(k)
    w = mul(inverse(y), z)
    p = mul(ik, mul(ik, mul(z, k)))
    f = mul(z, p)
    assert f == mul(ik, mul(w, k))
    extra = tuple(range(n, n + len(s)))
    a = list(z + extra)
    b = list(f + extra)
    for i, j in zip(sorted(s), extra):
        a[i], a[j] = a[j], a[i]
        b[p[i]], b[j] = b[j], b[p[i]]
    assert len(cycles(mul(inverse(a), b))) == len(cycles(p)) + len(s)
    assert first(a, extra) == first(b, extra)
    return orbit_labels(z, p)


def verify(k, y, z, s, fixed):
    n = len(k)
    assert mul(k, k) == mul(y, mul(k, z))
    w = mul(inverse(y), z)
    assert orbit_labels(y, z)[1] == 1
    assert sum(len(cycles(p)) for p in (y, z, w)) == n + 2
    a = first(z, s)
    assert a == first(w, s)
    assert len(cycles(a)) == n - len(s) + 1
    dual(k, y, z, s)
    k0, z0 = switch(k, y, z, s, inverse(a))
    assert switch(k0, y, z0, s, a) == (k, z)
    assert orbit_labels(y, z0)[1] == len(s)
    if fixed:
        assert all(z[k[i]] == k[i] for i in s)
        assert orbit_labels(k0, z0)[1] == len(s)
        assert word_group(n, k, z).countGenerators() == 0
        return
    # Solve the prescribed differences directly on the cut dual orbits.
    labels, count = dual(k0, y, z0, s)
    assert count == len(s) == len({labels[i] for i in s})
    sigma = mul(inverse(k0), mul(z0, k0))
    assert all(sigma[i] != i and sigma[sigma[i]] == i for i in s)
    values = {labels[i]: int(i < sigma[i]) for i in s}
    f = [values[j] for j in labels]
    b = [(v - f[j]) % 2 for v, j in zip(f, inverse(k0))]
    assert all(b[i] == 1 for i in s)
    new = b.copy()
    for i in s:
        new[k0[i]] = b[k0[a[i]]]
    for v, x, t in [(b, k0, z0), (new, k, z)]:
        assert all(
            (v[i] + v[j] - v[h]) % 2 == 0
            for i, j, h in zip(range(n), inverse(x), inverse(t))
        )


def paired(m):
    n = 6 * m
    k = []
    y = []
    z = []
    for i in range(n):
        j, t = divmod(i, 6)
        k.append((6 * (j + int(t in (1, 5))) + (3, 2, 5, 4, 1, 0)[t]) % n)
        z.append((6 * (j + int(t in (2, 4))) + (4, 5, 2, 3, 0, 1)[t]) % n)
        y.append(6 * j + 5 - t)
    k, y, z = map(tuple, (k, y, z))
    ports = [6 * j + t for t in (2, 4) for j in range(m)]
    s = set(ports)
    r = mul(inverse(first(z, s)), rotate(n, ports))
    k, z = switch(k, y, z, s, r)
    verify(k, y, z, s, False)
    if m == 1:
        assert k == (3, 0, 5, 4, 1, 2) and z == (4, 5, 0, 3, 2, 1)
        assert word_group(n, k, z).abelianisation().isZn(2)


def main():
    for m in range(1, 5):
        for bits in product(range(2), repeat=m):
            k = disjoint(TABLE[b] for b in bits)
            y, z = disjoint([Y0] * m), disjoint([Z0] * m)
            ports = [16 * j + 5 for j in range(m)]
            s = set(ports)
            k, z = switch(k, y, z, s, rotate(len(k), ports))
            verify(k, y, z, s, True)
    for m in (1, 2, 3, 7, 20):
        paired(m)
    print(
        "Checked the cut and reverse switch, dual first returns, full group cancellations, and surviving binary dependencies."
    )


if __name__ == "__main__":
    main()
