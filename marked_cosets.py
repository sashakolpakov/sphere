"""Weighted boundary double-coset statistic on actual oriented coset actions."""

import itertools
import sys
from collections import Counter
from fractions import Fraction

from face_pairing_census import (
    conjugate,
    dual_pairing_reps,
    even,
    gluings,
    link_perms,
    triangulation_code,
)


def orbit_list(*gens):
    rem = set(range(len(gens[0])))
    ans = []
    while rem:
        i = min(rem)
        comp = [i]
        rem.remove(i)
        for x in comp:
            for s in gens:
                if s[x] in rem:
                    comp.append(s[x])
                    rem.remove(s[x])
        ans.append(comp)
    return ans


def reframe(n):
    for s in itertools.permutations(range(n)):
        for ps in itertools.product(even, repeat=n):
            yield [4 * s[k] + ps[k][x] for k in range(n) for x in range(4)]


def run(n):
    names = list(reframe(n))
    mass, ordinary = Counter(), Counter()
    seen = set()
    for pairs in dual_pairing_reps(n):
        orbit = len({conjugate(pairs, p) for p in names})
        for g in gluings(n, pairs):
            rot, t = link_perms(g)
            # The opposite traversal of link triangles gives the same cusp signature.
            p = [rot[x] for x in t]
            components = orbit_list(rot, t)
            cusp_orbits = orbit_list(p)

            s = []
            for component in components:
                size = len(component)
                cusps = sum(c[0] in component for c in cusp_orbits)
                genus = (12 + size - 6 * cusps) // 12
                s.append((size, cusps, genus))
            assert all(12 + d - 6 * c == 12 * g and g >= 0 for d, c, g in s)
            V = len(s)
            total = sum(i[2] for i in s)
            assert sum(i[1] for i in s) % 2 == 0
            assert total == V + n - sum(i[1] for i in s) // 2
            mass[V, total] += orbit
            key = triangulation_code(g, False)
            if key not in seen:
                seen.add(key)
                ordinary[V, total] += 1
    rooted = {k: Fraction(12 * n * v, len(names)) for k, v in mass.items()}
    assert all(x.denominator == 1 for x in rooted.values())
    print(
        "N",
        n,
        "rooted",
        sorted((k, int(v)) for k, v in rooted.items()),
        "sum",
        sum(rooted.values()),
        "unrooted",
        sorted(ordinary.items()),
        flush=True,
    )


if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or [1, 2, 3]):
        run(n)
