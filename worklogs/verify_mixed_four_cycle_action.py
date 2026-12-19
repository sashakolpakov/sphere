"""Check the five permutations, the word order and the common cyclic quotient."""

from itertools import permutations, product
from math import gcd
from random import Random

from verify_four_cycle_rotations import (
    count,
    cycles,
    expand,
    inverse,
    mul,
    orbit_labels,
    permutation,
    reduced,
    regina_group,
)


def transitive(*generators):
    return orbit_labels(*generators)[1] == 1


def charts(tau):
    n = len(tau)
    U = permutation(4 * n, [(i, n + i, 2 * n + i, 3 * n + i) for i in range(n)])
    K = permutation(
        4 * n, [(i, 3 * n + j, 2 * n + i, n + j) for i, j in enumerate(tau)]
    )
    J = permutation(
        4 * n,
        [(h * n + i, (h + 2) * n + j) for h in range(2) for i, j in enumerate(tau)],
    )
    return U, K, J


def original(tau, V):
    n = len(tau)
    h = tuple(range(2 * n)) + tuple(t * n + i for t in (2, 3) for i in inverse(tau))
    return mul(h, mul(V, inverse(h)))


def native(tau, V):
    c, d, z = expand(tau, original(tau, V))
    f = mul(z, mul(d, c))
    _, _, rels = reduced(c, mul(c, mul(d, c)), f, 0)
    return regina_group(count(f) - 1, rels)


def test(phi, psi, rho, eta, tau):
    n = len(tau)
    U, K, J = charts(tau)
    W = mul(U, J)
    X = (
        tuple(2 * n + j for j in phi)
        + tuple(n + j for j in rho)
        + psi
        + tuple(3 * n + j for j in eta)
    )
    V = mul(X, inverse(U))
    Y, Z = mul(X, J), mul(X, K)
    r = inverse(tau)
    v, u = [mul(r, mul(p, tau)) for p in [eta, rho]]
    assert count(X) == count(mul(psi, phi)) + count(rho) + count(eta)
    assert count(V) == count(mul(psi, eta)) + count(mul(phi, rho))
    assert count(Z) == count(mul(psi, v)) + count(mul(phi, u))
    assert count(Y) == count(mul(psi, tau)) + count(mul(phi, r)) + count(mul(rho, v))
    assert transitive(X, U) == transitive(phi, psi, rho, eta)
    assert transitive(X, K) == transitive(phi, psi, u, v)
    assert transitive(V, W) == transitive(
        mul(psi, tau), mul(phi, r), mul(r, eta), mul(tau, rho)
    )
    if count(X) + count(V) != 3 * n + 2 or not transitive(X, U):
        return
    rows = [
        [
            -i,
            psi[v[i]],
            -v[i],
            psi[eta[tau[i]]],
            -psi[tau[i]],
            rho[tau[i]],
            -tau[i],
            phi[i],
        ]
        for i in range(n)
    ]
    d = gcd(*(len(o) for p in (rho, eta) for o in cycles(p)))
    if d > 1:
        values = {0: 0}
        todo = [0]
        for i in todo:
            for p, s in [(phi, -1), (psi, 1), (rho, 1), (eta, -1)]:
                j = p[i]
                val = (values[i] + s) % d
                if j not in values:
                    todo.append(j)
                    values[j] = val
                assert values[j] == val
        assert set(values.values()) == set(range(d))
        assert all(
            sum(values[abs(x)] * (1 if x > 0 else -1) for x in row) % d == 0
            for row in rows
        )
    if (
        count(Y) != count(X)
        or count(Z) != count(V)
        or not transitive(V, W)
        or not transitive(X, K)
    ):
        return
    e = n - count(rho) - count(eta) + count(mul(rho, v))
    assert e % 2 == 0 and e >= 0
    assert e == n - count(mul(psi, tau)) - count(mul(phi, r)) + count(mul(psi, phi))
    small = regina_group(n - 1, [[j for j in row if j] for row in rows])
    full = native(tau, V)
    assert str(small.abelianisation()) == str(full.abelianisation())
    if not small.countGenerators() or not full.countGenerators():
        assert not small.countGenerators() and not full.countGenerators() and d == 1


def main():
    for data in product(permutations(range(2)), repeat=5):
        test(*data)
    rng = Random(197)
    for n in range(3, 10):
        for _ in range(40):
            test(*(tuple(rng.sample(range(n), n)) for _ in range(5)))
        p = tuple((i + 1) % n for i in range(n))
        r = inverse(p)
        for tau in (tuple(range(n)), p, r):
            test(p, r, r, p, tau)
    test((1, 2, 0), (0, 2, 1), (2, 0, 1), (0, 2, 1), (0, 1, 2))
    test((3, 0, 1, 2), (1, 2, 3, 0), (0, 2, 3, 1), (3, 1, 0, 2), (1, 0, 2, 3))
    print("Verified mixed permutation tests, native groups and cyclic characters.")


if __name__ == "__main__":
    main()
