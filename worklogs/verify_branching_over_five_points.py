"""Five coarse positions, two unrestricted return permutations, path products."""

from random import Random

from verify_cyclic_periodic_anchor import free_reduce
from verify_three_phase_planar_interpolations import (
    binary_nullity,
    cycles,
    inverse,
    orbits,
    perm,
    product,
    tietze_trivial,
)


def c(p):
    return len(cycles(p))


def count(*ps):
    return len(orbits(ps))


def lift(p, transports):
    return tuple(
        5 * transports[j][x] + p[j] for x in range(len(transports[0])) for j in range(5)
    )


def check(eta, gamma, trivial=False):
    m = len(eta)
    n = m // 3
    assert m == 3 * n
    a = perm(m, *[(x, x + 1) for x in range(0, m, 3)])
    d = perm(m, *[(x + 1, x + 2) for x in range(0, m, 3)])
    j = perm(m, *[(x, x + 2) for x in range(0, m, 3)])
    w = product(a, d)
    assert w == product(d, j)
    eye = tuple(range(m))
    h0 = product(inverse(w), eta, w)
    g = product(a, inverse(w), gamma, w)
    u = lift(perm(5, (0, 2), (1, 3, 4)), [eye, eye, h0, eye, eye])
    v = lift(
        perm(5, (0, 1), (2, 3, 4)),
        [inverse(w), w, product(inverse(w), a), w, product(w, g)],
    )
    f = product(inverse(v), u, v)
    assert f == lift(
        perm(5, (1, 3), (0, 4, 2)), [eye, a, inverse(g), product(a, eta), g]
    )
    assert c(u) == m + c(eta) and c(v) == m + c(gamma)

    # Obtain the positive words before and after the two-letter eliminations.
    original = {i: k for k, cycle in enumerate(cycles(u), 1) for i in cycle}
    words = [[original[i] for i in cycle] for cycle in cycles(v)]
    names = {i: k for k, cycle in enumerate(cycles(eta), 1) for i in cycle}
    rows = [
        [z for i in cycle for z in (-names[i], names[a[i]], names[d[i]])]
        for cycle in cycles(gamma)
    ]
    assert binary_nullity(c(u), words) == binary_nullity(c(eta), rows)
    for i in range(m):
        assert v[5 * w[i]] == 5 * i + 1
        assert v[5 * i + 1] == 5 * w[i]
        assert v[5 * w[i] + 2] == 5 * a[i] + 3
        assert v[5 * a[i] + 3] == 5 * d[i] + 4
        assert v[5 * d[i] + 4] == 5 * w[gamma[i]] + 2
    if trivial:
        tietze_trivial(c(eta), [free_reduce(r) for r in rows])
        tietze_trivial(c(u), list(words))

    b = product(eta, w, inverse(eta), j)
    rho = product(j, eta, j, gamma)
    jp = product(inverse(eta), j, eta)
    e = m - c(eta)
    chi = 2 * c(u) + c(product(u, inverse(f))) - 5 * m
    assert chi == 2 * n - 2 * e + c(product(b, rho)) + c(rho) - m
    if c(u) != c(v) or binary_nullity(c(eta), rows):
        return False
    h = count(w, jp)
    blocks = count(a, d, eta)
    atoms = orbits([j, jp])
    t = count(eta, j)
    assert h - blocks <= len(atoms) - t <= e - n
    if count(u, f) > 1 or chi != 2:
        return False

    assert h - blocks == len(atoms) - t == e - n
    closed = sum(all(j[i] != i and jp[i] != i for i in chain) for chain in atoms)
    assert len(atoms) == n + closed
    assert all(any(j[i] == i for i in s) for s in orbits([eta, j]))
    assert c(eta) - n + closed + t == 2 * t
    assert c(b) == 2 * h
    s = count(b, rho)
    assert c(b) == blocks + s - 1
    assert c(b) + c(rho) + c(product(b, rho)) == m + 2 * s
    return True


if __name__ == "__main__":
    rng = Random(2711)
    for n in (1, 2, 3, 5, 8, 11):
        m = 3 * n
        j = perm(m, *[(x, x + 2) for x in range(0, m, 3)])
        eta = perm(m, *[(3 * i + 1, 3 * ((i + 1) % n) + 2) for i in range(n)])
        assert check(eta, product(j, eta, j), True)
        beta = rng.sample(range(n), n)
        paired = perm(m, *[(3 * i + 1, 3 * beta[i] + 2) for i in range(n)])
        assert not check(eta, paired, True)
        for _ in range(28):
            check(tuple(rng.sample(range(m), m)), tuple(rng.sample(range(m), m)))
    print(
        "Verified the two arbitrary transports, positive rows, cycle bounds and both incidence forests."
    )
