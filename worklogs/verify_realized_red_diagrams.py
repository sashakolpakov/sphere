"""Build the disk-exterior double and compare its red group with native sphere tests."""
import argparse
from collections import Counter
from itertools import permutations

from regina import engine as regina

from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


class Partition:
    def __init__(self, n):
        self.parent = list(range(n))

    def root(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        i, j = self.root(i), self.root(j)
        if i == j:
            return False
        self.parent[i] = j
        return True


def orbits(*rows):
    part = Partition(len(rows[0]))
    for row in rows:
        for i, j in enumerate(row):
            part.join(i, j)
    return [part.root(i) for i in range(len(rows[0]))]


def realize(r, u):
    part = Partition(len(r))
    for i, j in enumerate(r):
        part.join(i, j)
    v = list(range(len(r)))
    for orbit in cycles(u):
        pivot = orbit[0]
        # The cycle is (pivot,last)...(pivot,second) in composition order.
        for other in reversed(orbit[1:]):
            if part.join(pivot, other):
                v[pivot], v[other] = v[other], v[pivot]
    v = tuple(v)
    assert len(set(orbits(r, v))) == 1
    assert len(cycles(r)) + len(cycles(v)) == len(r) + 1
    b = compose(inverse(v), u)
    assert len(cycles(v)) + len(cycles(b)) == len(r) + len(cycles(u))
    return v, b


def red_group(r, a, q, u):
    n = len(r)
    ap, qp = orbits(r, a), orbits(r, q)
    tree = Partition(2*n)
    label = [0]*n
    nvars = 0
    for star in cycles(r):
        i = star[0]
        if not tree.join(ap[i], n+qp[i]):
            nvars += 1
            for site in star:
                label[site] = nvars
    assert nvars == len(cycles(r))-len(set(ap))-len(set(qp))+1
    group = regina.GroupPresentation(nvars)
    for orbit in cycles(u):
        rel = regina.GroupExpression()
        for i in orbit:
            for g in (label[i], -label[q[i]]):
                if g:
                    rel.addTermLast(abs(g)-1, 1 if g > 0 else -1)
        group.addRelation(rel)
    group.simplify()
    return group, nvars


def census(n):
    ps = list(permutations(range(n)))
    num = {p: len(cycles(p)) for p in ps}
    inv = {p: inverse(p) for p in ps}
    counts = Counter()
    for r in ps:
        planar = [p for p in ps if num[p]+num[r]+num[compose(p, inv[r])] ==
                  n+2*len(set(orbits(p, r)))]
        for a in planar:
            for q in planar:
                u = compose(inv[a], q)
                if len(set(orbits(r, u))) != 1:
                    continue
                v, b = realize(r, u)
                group, rank = red_group(r, a, q, u)
                new = tuple(range(n, 2*n))
                tri = native_table(r+new, new+v, a+tuple(i+n for i in b))
                assert group.abelianisation() == tri.homology()
                sphere = tri.isSphere()
                assert (group.countGenerators() == 0) == sphere
                counts['realized'] += 1
                counts['spheres'] += sphere
                counts['sphere_positive_overlap'] += sphere and rank > 0
                counts['max_sphere_overlap'] = max(counts['max_sphere_overlap'], rank if sphere else 0)
    print(n, dict(counts), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sizes', nargs='*', type=int, default=[2,3,4])
    for size in parser.parse_args().sizes:
        census(size)
