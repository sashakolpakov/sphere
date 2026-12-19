"""Check the arbitrary trivalent rotation and involution in the five-position lift."""

from random import Random

from verify_cyclic_periodic_anchor import free_reduce, tietze_trivial
from verify_three_phase_planar_interpolations import (
    binary_nullity,
    cycles,
    inverse,
    orbits,
    perm,
    product,
)


def count(permutation):
    return len(cycles(permutation))


def lift(positions, transports):
    size = len(transports[0])
    return tuple(
        positions[position] * size + target
        for position, row in enumerate(transports)
        for target in row
    )


def cyclic_word(word):
    return min(tuple(word[i:] + word[:i]) for i in range(len(word)))


def signed_faces(eta, j):
    """Trace before/after dart ends through each corner and across each band."""
    previous = inverse(eta)
    corners = []
    bands = []
    for i, mate in enumerate(j):
        corners.extend((2 * previous[i] + 1, 2 * eta[i]))
        if mate == i:
            bands.extend((2 * i + 1, 2 * i))
        else:
            bands.extend((2 * mate, 2 * mate + 1))
    return [min(face) // 2 for face in orbits([corners, bands])]


def check(w, j, eta, gamma, *, trivial=False):
    m = len(w)
    n = m // 3
    identity = tuple(range(m))
    assert all(len(cycle) == 3 for cycle in cycles(w))
    assert product(j, j) == identity
    p = (m - sum(x == i for i, x in enumerate(j))) // 2
    e = m - count(eta)
    a, d = product(j, w), product(j, w, w)
    h_transport, last = product(inverse(w), eta, w), product(j, gamma, w)
    u = lift((2, 3, 0, 4, 1), [identity, identity, h_transport, identity, identity])
    v = lift(
        (1, 0, 3, 4, 2), [inverse(w), w, product(inverse(w), a), w, product(w, last)]
    )
    f = product(inverse(v), u, v)
    assert f == lift(
        (4, 3, 0, 1, 2), [identity, a, inverse(last), product(inverse(a), eta), last]
    )
    assert count(u) == m + count(eta) and count(v) == m + count(gamma)

    # Read all positive words directly. Naming X at fibre iW makes the
    # two-letter rows x_[i] y_i and the long rows exactly the joined triples.
    eta_name = {i: k for k, c in enumerate(cycles(eta), 1) for i in c}
    offset = count(eta)
    x_block = [eta_name[i] for i in inverse(w)]
    y_block = list(range(offset + 1, offset + m + 1))
    u_names = x_block + y_block + x_block + y_block + y_block
    assert all(u_names[x] == u_names[u[x]] for x in range(5 * m))
    native = [[u_names[i] for i in circuit] for circuit in cycles(v)]
    expected = [[eta_name[i], offset + i + 1] for i in range(m)]
    reduced = []
    for circuit in cycles(gamma):
        expanded = []
        row = []
        for i in circuit:
            expanded.extend((eta_name[i], offset + a[i] + 1, offset + d[i] + 1))
            row.extend((-eta_name[i], eta_name[a[i]], eta_name[d[i]]))
        expected.append(expanded)
        reduced.append(row)
    assert sorted(map(cyclic_word, native)) == sorted(map(cyclic_word, expected))
    nullity = binary_nullity(count(eta), reduced)
    assert binary_nullity(count(u), native) == nullity
    if trivial:
        tietze_trivial(count(u), native.copy())
        tietze_trivial(count(eta), [free_reduce(row) for row in reduced])

    # The three actual first returns of UF^-1 start in positions 1, 2, 0.
    rotation = product(u, inverse(f))
    for source, length, transport in (
        (1, 1, inverse(a)),
        (2, 1, product(h_transport, last)),
        (0, 3, product(inverse(last), inverse(eta), a)),
    ):
        ret = product(*([rotation] * length))
        assert all(ret[source * m + i] == source * m + transport[i] for i in range(m))
    b = product(eta, w, inverse(eta), j)
    rho = product(j, eta, j, gamma)
    jp = product(inverse(eta), j, eta)
    chi = count(u) + count(f) + count(rotation) - 5 * m
    assert chi == count(a) - 2 * e + count(product(b, rho)) - (m - count(rho))
    assert count(product(h_transport, last)) == count(product(b, rho))
    assert count(product(inverse(last), inverse(eta), a)) == count(rho)

    atoms = orbits([j, jp])
    signed_components = orbits([eta, j])
    t = len(signed_components)
    no_buds = sum(all(j[i] != i for i in component) for component in signed_components)
    circles = sum(all(j[i] != i and jp[i] != i for i in atom) for atom in atoms)
    assert len(atoms) == (m - 2 * p) + circles
    faces = signed_faces(eta, j)
    assert len(faces) >= circles + t - no_buds

    if nullity or count(u) != count(v) or chi != 2 or len(orbits([u, f])) != 1:
        return None
    o = len(orbits([w, j]))
    h = len(orbits([w, jp]))
    joint = len(orbits([w, j, jp]))
    h0 = len(orbits([w, j, eta]))
    r = p - n + o
    assert count(a) + n + count(j) == m + 2 * o
    assert count(b) + n + count(jp) == m + 2 * h
    assert h - h0 == e - r
    assert len(atoms) - t == joint - h0
    assert no_buds == n - o - h + joint
    assert len(faces) == circles + t - no_buds
    for component in signed_components:
        vertices = sum(c[0] in component for c in cycles(eta))
        paired_edges = sum(i < j[i] for i in component)
        assert vertices - paired_edges + sum(x in component for x in faces) == 2
    return no_buds


def main():
    rng = Random(11531)
    # All J darts are matched here. The positive rows really kill the group.
    w = perm(6, (0, 1, 2), (3, 4, 5))
    j = perm(6, (0, 1), (2, 3), (4, 5))
    eta = perm(6, (1, 2), (3, 4))
    gamma = perm(6, (0, 3), (2, 5))
    assert check(w, j, eta, gamma, trivial=True) == 1
    for n in (1, 2, 5):
        m = 3 * n
        w = perm(m, *[(3 * i, 3 * i + 2, 3 * i + 1) for i in range(n)])
        j = perm(m, *[(3 * i, 3 * i + 2) for i in range(n)])
        eta = perm(m, *[(3 * i + 1, 3 * ((i + 1) % n) + 2) for i in range(n)])
        assert check(w, j, eta, product(j, eta, j), trivial=True) == 0

        for _ in range(75):
            sites = rng.sample(range(m), m)
            w = perm(m, *(sites[i : i + 3] for i in range(0, m, 3)))
            sites = rng.sample(range(m), m)
            pair_count = rng.randrange(m // 2 + 1)
            j = perm(m, *[sites[i : i + 2] for i in range(0, 2 * pair_count, 2)])
            eta = tuple(rng.sample(range(m), m))
            gamma = tuple(rng.sample(range(m), m))
            check(w, j, eta, gamma)
    print(
        "Verified the five-position transports, ordered relators, orbit identities and signed faces, including a passing case with b=1."
    )


if __name__ == "__main__":
    main()
