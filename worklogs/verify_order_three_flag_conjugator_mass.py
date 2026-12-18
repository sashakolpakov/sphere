"""Compare the fixed-profile conjugator masses with the orbits on one tetrahedron."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod

from verify_flag_origami_realization import decode_triangulation, flag_matchings
from verify_origami_johansson_lifts import regina
from verify_wheel_registration_counts import compose, cycles, inverse


def centralizer(rows):
    """List the commuting permutations of a connected named action."""
    n = len(rows[0])
    for root in range(n):
        mapping = {0: root}
        queue = [0]
        for i in queue:
            for p in rows:
                if p[i] not in mapping:
                    mapping[p[i]] = p[mapping[i]]
                    queue.append(p[i])
        assert len(mapping) == n
        t = tuple(mapping[i] for i in range(n))
        if len(set(t)) == n and all(t[p[i]] == p[t[i]] for p in rows for i in range(n)):
            yield t


def verify():
    x, y, z0 = flag_matchings(regina.Example3.threeSphere())
    triples = cycles(x)
    assert len(x) == 12 and len(triples) == 4
    chart_aut = list(centralizer((x, y)))
    assert len(chart_aut) == 12
    conjugators = Counter()
    for targets in permutations(triples):
        for shifts in product(range(3), repeat=4):
            alpha = list(range(12))
            for old, new, shift in zip(triples, targets, shifts):
                for i, v in enumerate(old):
                    alpha[v] = new[(i+shift) % 3]
            z = tuple(compose(alpha, compose(z0, inverse(alpha))))
            conjugators[z] += 1
    assert len(conjugators) == 27 and set(conjugators.values()) == {6**2*factorial(2)}
    weights = Counter()
    readings = Counter()
    seen = set()
    for z, alpha_count in conjugators.items():
        tri = decode_triangulation((x, y, z))
        if not tri.isSphere():
            continue
        profile = tuple(sorted(edge.degree() for edge in tri.edges()))
        degree = Counter(profile)
        assert Counter(map(len, cycles(compose(y, z)))) == Counter({j: 2*m for j,m in degree.items()})
        edge_symmetry = prod((2*j)**m*factorial(m) for j,m in degree.items())
        total_symmetry = 12*(6**2*factorial(2))*edge_symmetry
        readings[profile] += Fraction(alpha_count*edge_symmetry, total_symmetry)
        if z not in seen:
            orbit = {tuple(compose(t, compose(z, inverse(t)))) for t in chart_aut}
            stabilizer = sum(tuple(compose(t,z)) == tuple(compose(z,t)) for t in chart_aut)
            assert len(orbit)*stabilizer == 12
            seen.update(orbit)
            weights[profile] += Fraction(1, stabilizer)
    assert readings == weights and readings
    print('Native oriented sphere masses by edge degrees:', sorted(readings.items()))


if __name__ == '__main__':
    verify()
