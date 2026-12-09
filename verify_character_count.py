"""Verify the perfect-matching projection for prescribed vertex links."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial

from dessin_census import chart, completion_counts, cusp_cycles, rooted_maps


def compose(x, y):
    return tuple(x[v] for v in y)


def cycles(p):
    used, result = set(), []
    for v in range(len(p)):
        if v not in used:
            orbit = []
            while v not in used:
                used.add(v)
                orbit.append(v)
                v = p[v]
            result.append(orbit)
    return result


def tetrahedron_generators(n):
    aa, bb = (1, 2, 0, 3), (1, 3, 2, 0)
    group = []
    for g in permutations(range(4)):
        inversions = sum(x > y for i, x in enumerate(g) for y in g[i+1:])
        if inversions % 2 == 0:
            group.append(g)
    order = [group[i] for orb in cycles(tuple(group.index(compose(bb, g)) for g in group))
             for i in orb]
    return tuple(tuple(12*j + order.index(compose(s, g)) for j in range(n) for g in order)
                 for s in (aa, bb))


def reversing_matches(orbit_list):
    t = [-1] * sum(map(len, orbit_list))

    def visit(orbits):
        if not orbits:
            yield tuple(t)
            return
        first, *tail = orbits
        for k, other in enumerate(tail):
            for offset in range(len(first)):
                for j, u in enumerate(first):
                    v = other[(offset-j) % len(other)]
                    t[u], t[v] = v, u
                yield from visit(tail[:k] + tail[k+1:])

    yield from visit(orbit_list)


def within_count(x, t):
    return sum(sum(t[i] in orb and i < t[i] for i in orb) for orb in cycles(x))


def verify_direct_average():
    a, b = tetrahedron_generators(1)
    admissible = list(reversing_matches(cycles(a)))
    totals = Counter()
    for perm in permutations(range(4)):
        for shift in product(range(3), repeat=4):
            g = tuple(3*perm[i//3] + (i+shift[i//3]) % 3 for i in range(12))
            for t in admissible:
                shifted = [0]*12
                for x in range(12):
                    shifted[g[x]] = g[t[x]]
                totals[tuple(shifted)] += 1
    for count in totals.values():
        assert count % 12 == 0
    tested = 0
    moments = Counter()
    for t in reversing_matches([[i] for i in range(12)]):
        za, zb = within_count(a,t), within_count(b,t)
        moments[0] += 1
        moments[1] += za
        moments[2] += za*za
        moments[3] += za*zb
        assert zb == sum(len(c) == 1 for c in cusp_cycles(t))
        try:
            chart(t, 0)
        except ValueError:
            continue
        assert completion_counts(t)[0] == totals[t] // 12
        tested += 1
    mu = Fraction(moments[1], moments[0])
    var = Fraction(moments[2], moments[0])-mu*mu
    cov = Fraction(moments[3], moments[0])-mu*mu
    assert mu == Fraction(12,11) and var == Fraction(120,121)
    assert cov/var == Fraction(-2,9)
    print(f"n=1: {moments[0]} matchings, {tested} connected comparisons, correlation {cov/var}")


def verify_orbit_intersection(n):
    a, _ = tetrahedron_generators(n)
    d = len(a)
    intersection = Counter()
    for t in reversing_matches(cycles(a)):
        try:
            chart(t, 0)
        except ValueError:
            continue
        if len(cusp_cycles(t)) == 2*n+2:
            key = min(chart(t, x)[0] for x in range(d))
            intersection[key] += 1
    seen = set()
    outcomes = Counter()
    shared_profile_counts = set()
    for t in rooted_maps(n):
        if t in seen:
            continue
        charts = [chart(t,x) for x in range(d)]
        forms = [row[0] for row in charts]
        seen.update(forms)
        labelled, ordinary = completion_counts(t, charts=charts)
        aut = forms.count(forms[0])
        assert labelled * 12**n * factorial(n) == aut * intersection[min(forms)]
        outcomes[ordinary] += 1
        if tuple(sorted(map(len, cusp_cycles(t)))) == (1, 1, 2, 2, 9, 9):
            shared_profile_counts.add(labelled)
    assert set(intersection) <= seen
    if n == 2:
        assert {0, 1} <= shared_profile_counts
    print(f"n={n}: {sum(outcomes.values())} oriented planar links, counts {dict(sorted(outcomes.items()))}")


if __name__ == "__main__":
    verify_direct_average()
    verify_orbit_intersection(1)
    verify_orbit_intersection(2)
