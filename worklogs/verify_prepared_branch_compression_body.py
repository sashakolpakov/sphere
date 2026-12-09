"""Check the branch incidence and compression-body invariants against Regina."""

from itertools import permutations, product

from verify_primitive_cyclic_branch_seed import (
    BASE_ROWS, INTEGER_VOLTAGES, cycles, inverse, native_triangulation, relative,
)


def prepared_rows(p, q, r):
    degree = len(p)
    identity = tuple(range(degree))
    shifts = {-1: inverse(p), 0: identity, 1: p}
    rows = [[degree * target + shifts[INTEGER_VOLTAGES[c][u]][s]
             for u, target in enumerate(row) for s in identity]
            for c, row in enumerate(BASE_ROWS)]
    for u, target, transport in ((3, 5, p), (5, 7, identity), (9, 9, identity)):
        rows[1][u * degree:(u + 1) * degree] = [target * degree + t for t in transport]
    for u, target, transport in ((6, 6, inverse(q)), (8, 2, inverse(r))):
        rows[3][u * degree:(u + 1) * degree] = [target * degree + t for t in transport]
    return rows


def orbits(*generators):
    unseen = set(range(len(generators[0])))
    result = []
    while unseen:
        orbit = [unseen.pop()]
        for point in orbit:
            for g in generators:
                image = g[point]
                if image in unseen:
                    unseen.remove(image)
                    orbit.append(image)
        result.append(set(orbit))
    return result


def surface_genera(p, a):
    ai = inverse(a)
    returns = (p, a, tuple(p[ai[s]] for s in range(len(p))))
    genera = []
    for orbit in orbits(p, a):
        circuit_count = sum(c[0] in orbit for perm in returns for c in cycles(perm))
        twice_genus = 2 + len(orbit) - circuit_count
        assert twice_genus >= 0 and twice_genus % 2 == 0
        genera.append(twice_genus // 2)
    return genera


def check_base():
    rows = prepared_rows((0,), (0,), (0,))
    mesh = native_triangulation(rows)
    assert mesh.isSphere()
    axes = []
    voltages = [list(v) for v in INTEGER_VOLTAGES]
    for u, value in [(3, 1), (5, 0), (9, 0)]:
        voltages[1][u] = value
    for a in range(4):
        for b in range(a + 1, 4):
            for circuit in cycles(relative(rows[b], rows[a])):
                net = sum(voltages[a][i] - voltages[b][i] for i in circuit)
                if net:
                    assert abs(net) == 1
                    tet = mesh.tetrahedron(circuit[0])
                    axes.append(frozenset(tet.vertex(i).index() for i in range(4)
                                          if i not in (a, b)))
    assert sorted(sorted(p) for p in axes) == [[1, 2], [1, 5], [2, 3], [3, 5]]
    assert [{mesh.tetrahedron(t).vertex(i).index() for i in range(3)}
            for t in (6, 8)] == [{0, 1, 2}, {5, 1, 4}]


def check(p, q, r):
    negative = surface_genera(p, q) + surface_genera(p, r)
    rank = len(cycles(p)) - len(negative) + 1
    assert rank >= 0
    predicted = negative + [sum(negative) + rank]
    mesh = native_triangulation(prepared_rows(p, q, r))
    assert mesh.isValid() and mesh.isOrientable() and mesh.isConnected()
    actual = sorted(1 - v.linkEulerChar() // 2 for v in mesh.vertices() if v.isIdeal())
    assert actual == sorted(g for g in predicted if g)
    group = mesh.homology()
    assert group.rank() == 2 * sum(negative) + rank and group.countInvariantFactors() == 0


if __name__ == '__main__':
    check_base()
    tested = 0
    for degree in range(1, 4):
        for p, q, r in product(permutations(range(degree)), repeat=3):
            if len(orbits(p, q, r)) == 1:
                check(p, q, r)
                tested += 1
    print(f'Branch incidences verified; link genera and integral H1 match for {tested} transitive triples.')
