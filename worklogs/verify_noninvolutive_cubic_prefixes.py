"""Run python3 -B worklogs/verify_noninvolutive_cubic_prefixes.py."""

from itertools import permutations
from random import Random

from verify_cubic_mother_six import four
from verify_uniform_eight_cycle import (
    cycles,
    cyclic,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    two_blocks,
)


def orbits(*generators):
    seen = set()
    for root in range(len(generators[0])):
        if root in seen:
            continue
        seen.add(root)
        queue = [root]
        for i in queue:
            for g in generators:
                if g[i] not in seen:
                    seen.add(g[i])
                    queue.append(g[i])
        yield queue


def prefix(a, z):
    return cycles(a) + cycles(mul(inv(a), z)) == len(a) + 1


def match(a):
    return two_blocks(a, inv(a), True)


def rename(a, order):
    return mul(order, a, inv(order))


def build(theta, F):
    k = len(F)
    U = perm(k, tuple(range(k)))
    eta = rename(theta, F)
    b = two_blocks(U, perm(k))
    a = two_blocks(perm(k), inv(theta))
    J = two_blocks(perm(k), mul(F, theta), True)
    f = mul(J, a)
    g0 = mul(inv(J), inv(a))
    assert g0 == rename(inv(f), a)
    t = perm(2 * k, (0, inv(g0)[0]))
    g = mul(g0, t)
    assert g[0] == 0 and cycles(g) == cycles(g0) + 1
    P, M, N = match(perm(2 * k)), match(b), match(a)
    D = two_blocks(f, g)
    R, T, Z = mul(M, P), mul(N, P), mul(N, inv(D), M, P)
    assert R == two_blocks(inv(b), b) and T == two_blocks(inv(a), a)
    assert D == mul(R, inv(Z), T, P)
    assert cycles(Z) == 1 and prefix(R, Z)
    assert mul(f, inv(b), g0, b) == two_blocks(mul(inv(eta), U), mul(inv(U), theta))
    assert prefix(T, Z) == (prefix(theta, U) and prefix(eta, U))

    # The clock and the first prefix do not depend on the choice of F or theta.
    order = two_blocks(perm(2 * k), J)
    by = two_blocks(perm(k), U)
    assert rename(Z, order) == two_blocks(inv(b), mul(perm(2 * k, (0, k)), by), True)
    assert rename(R, order) == two_blocks(inv(b), by)
    assert rename(T, order) == two_blocks(inv(a), two_blocks(inv(eta), perm(k)))
    assert rename(P, order) == match(J)
    return R, T, P, Z


def read(R, T, P, Z):
    """Recover names from a simultaneous conjugate with no chosen start."""
    k = len(P) // 4
    D = mul(R, inv(Z), T, P)
    banks = list(orbits(mul(Z, Z)))
    assert len(banks) == 2
    layers = [bank for bank in banks if all(D[i] != i for i in bank)]
    assert len(layers) == 1
    (layer,) = layers
    if k == 1:
        return (0,), (0,)

    def restrict(p):
        return tuple(layer.index(p[i]) for i in layer)

    b = restrict(mul(P, R, P))
    a = restrict(mul(P, T, P))
    f = restrict(D)
    g = restrict(mul(P, D, P))
    J = mul(f, inv(a))
    t = mul(a, J, g)
    (x0,) = [i for i in t if t[i] != i and b[i] != i]
    X = [x0]
    for _ in range(k - 1):
        X.append(b[X[-1]])
    Y = [J[i] for i in X]
    assert sorted(X + Y) == list(range(2 * k))
    return tuple(Y.index(inv(a)[i]) for i in Y), tuple(X.index(f[f[i]]) for i in X)


def check_words(theta, F, data, passing=False):
    k = len(F)
    R, T, P, Z = data
    M, N, D = mul(R, P), mul(T, P), mul(R, inv(Z), T, P)
    owners = {i: h for h, O in enumerate(orbits(theta), start=1) for i in O}
    w = [owners[i] for i in range(k)]
    z = cycles(theta) + 1
    labels = [z] * k + w
    labels += [-x for x in labels]

    # Compute the equivalence classes forced by all three matchings.
    for orbit in orbits(P, M, N):
        x = abs(labels[orbit[0]])
        assert set(orbit) == {i for i, y in enumerate(labels) if abs(y) == x}
    for matching in (P, M, N):
        for i in matching:
            assert labels[matching[i]] == -labels[i]
    rows = [[w[i] for i in O] for O in orbits(F)]
    raw = [[labels[i] for i in O] for O in orbits(D)]
    assert [-z] in raw
    projected = [cyclic([j for j in row if abs(j) != z]) for row in raw]
    assert sorted(row for row in projected if row) == sorted(
        cyclic(word) for row in rows for word in [row, inverse(row)]
    )
    if passing:
        assert prefix(T, Z)
        eliminate(rows, z - 1)
        eliminate([[i + 1 for i in O] for h in (P, M, N, D) for O in orbits(h)], 4 * k)
        four(R, T, Z, P)


def comparison(theta, F, passing=False):
    eta = rename(theta, F)
    blocks = list(orbits(theta, eta))
    q = cycles(theta)
    k = len(F)
    U = perm(k, tuple(range(k)))
    plane = 2 * q + cycles(mul(eta, inv(theta))) == k + 2 * len(blocks)
    if prefix(theta, U) and prefix(eta, U):
        assert plane

    # An independent free letter per coefficient orbit gives a solution of
    # every original row by telescoping.
    v = {i: h for h, O in enumerate(blocks, start=1) for i in O}
    diff = {i: [-v[i], v[F[i]]] for i in F}
    for i in F:
        assert diff[theta[i]] == diff[i]
    for row in orbits(F):
        assert not cyclic([j for i in row for j in diff[i]])
    if passing:
        assert all(v[i] == v[F[i]] for i in F)
        assert len(blocks) == len(list(orbits(theta, F)))
        assert plane

    if plane:
        # Merge cycles only along an eta edge, then concatenate the
        # resulting full cycles from different orbits.
        u = theta
        back = inv(eta)
        while cycles(u) > len(blocks):
            ids = {i: O[0] for O in orbits(u) for i in O}
            i = next(i for i in F if ids[i] != ids[back[i]])
            u = mul(perm(k, (i, u[back[i]])), u)
        for O in blocks[1:]:
            u = mul(perm(k, (blocks[0][0], O[0])), u)
        assert cycles(u) == 1 and prefix(theta, u) and prefix(eta, u)


def check(theta, F, rng, passing=False):
    data = build(theta, F)
    order = tuple(rng.sample(range(len(data[0])), len(data[0])))
    assert read(*(rename(a, order) for a in data)) == (theta, F)
    check_words(theta, F, data, passing)
    comparison(theta, F, passing)


if __name__ == "__main__":
    rng = Random(357710)
    for k in range(1, 5):
        for theta in permutations(range(k)):
            for F in permutations(range(k)):
                check(theta, F, rng)
    for k in (4, 5, 7, 9, 13):
        # Balanced passes with both prefixes of order greater than two.
        check(perm(k, tuple(range(k - 1))), perm(k, tuple(range(1, k))), rng, True)
        # Unbalanced passes and a nontrivial cyclic quotient of order k.
        u = perm(k, tuple(range(k)))
        check(u, perm(k), rng, True)
        check(u, u, rng)
    print(
        "Verified the two prefixes, fixed clock, signed quotient and recovery of names."
    )
