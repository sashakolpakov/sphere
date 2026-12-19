"""Check projected determinants and lifting identities using exact integers."""

from math import gcd, prod

from verify_comparison_of_two_orders import count, inv, mul, orbits, perm


def determinant(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    assert all(len(row) == n for row in matrix)
    previous = sign = 1
    for j in range(n-1):
        i = next((i for i in range(j, n) if a[i][j]), None)
        if i is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            sign *= -1
        for i in range(j+1, n):
            for q in range(j+1, n):
                value = a[j][j]*a[i][q] - a[i][j]*a[j][q]
                assert value % previous == 0
                a[i][q] = value // previous
        previous = a[j][j]
    return sign*a[-1][-1]


def check(T, K):
    n = len(T)
    Z = mul(T, inv(K))
    mu = mul(T, T)
    assert mu == mul(K, K, K) and mul(K, K) == mul(Z, K, Z)
    assert len(orbits(T, K)) == 1
    fibres = orbits(mu)
    d, h = len(fibres), len(fibres[0])
    assert n == d*h
    coord = {x: (i, u) for i, f in enumerate(fibres) for u, x in enumerate(f)}

    def split(p):
        pairs = [coord[p[f[0]]] for f in fibres]
        for x, (i, u) in coord.items():
            j, v = pairs[i]
            assert coord[p[x]] == (j, (u+v) % h)
        return tuple(j for j, v in pairs), [v for j, v in pairs]

    t, b = split(T)
    k, a = split(K)
    z, shifts = split(Z)
    assert z == mul(t, inv(k))
    assert mul(k, k, k) == mul(t, t) == perm(d)
    assert all(shifts[i] == (b[j]-a[j]) % h for i, j in enumerate(inv(k)))

    pins = set()
    seen = {0}
    while len(seen) < d:
        i, j = next((p*d+i, gen[i]) for p, gen in enumerate((t, k))
                    for i in sorted(seen) if gen[i] not in seen)
        pins.add(i)
        seen.add(j)
    free = {x: j for j, x in enumerate(sorted(set(range(2*d))-pins))}
    rows = []
    factor = 1
    for p, (gen, volt, power) in enumerate(((t, b, 2), (k, a, 3))):
        for O in orbits(gen):
            row = [0]*(d+2)
            coeff = power//len(O)
            factor *= coeff
            for i in O:
                if p*d+i in free:
                    row[free[p*d+i]] += coeff
            total = coeff*sum(volt[i] for i in O)
            assert (total-1) % h == 0
            row[-1] = (total-1)//h
            rows.append(row)
    for O in orbits(z):
        row = [0]*(d+2)
        total = sum(b[inv(k)[i]]-a[inv(k)[i]] for i in O)
        order = h//gcd(h, total)
        factor *= order
        assert len(next(r for r in orbits(Z) if fibres[O[0]][0] in r)) == len(O)*order
        for i in O:
            j = inv(k)[i]
            if j in free:
                row[free[j]] += order
            if j+d in free:
                row[free[j+d]] -= order
        row[-1] = order*total//h
        rows.append(row)
    assert len(rows) == count(t)+count(k)+count(z) <= d+2
    if len(rows) == d+2:
        assert abs(determinant(rows))*6*h == d*factor


def example(t, k, h):
    # Use a unit carry on one dart per ordinary cycle. For fixed points
    # the shift is the inverse of the relevant power modulo h.
    def lift(p, power):
        a = [0]*len(p)
        for O in orbits(p):
            a[O[-1]] = pow(power//len(O), -1, h)
        return tuple(j*h+(u+a[i]) % h for i, j in enumerate(p) for u in range(h))

    check(lift(t, 2), lift(k, 3))


if __name__ == "__main__":
    for n in range(1, 25):
        z = perm(n, tuple(range(n)))
        check(mul(z, z, z), mul(z, z))
    k = perm(6, (0, 1, 2), (3, 4, 5))
    for h in (1, 2, 3, 4, 5, 7):
        example(perm(6, (0, 1), (2, 3), (4, 5)), k, h)
        example(perm(6, (0, 3), (1, 4), (2, 5)), k, h)
    for h in (5, 7, 11):
        example(perm(3, (0, 1)), perm(3, (0, 1, 2)), h)
        example(perm(4, (0, 1), (2, 3)), perm(4, (0, 1, 2)), h)
    print("Central orbits, return lengths and projected determinants verified.")
