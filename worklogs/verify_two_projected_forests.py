"""Compare the two planar map and component tests with native gluings."""
import argparse
from collections import Counter
from itertools import permutations

from verify_tree_shore_positive_cycles import compose, cycles, native_table


def components(*perms):
    n = len(perms[0])
    parent = list(range(n))

    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for perm in perms:
        for i, j in enumerate(perm):
            parent[root(i)] = root(j)
    return len({root(i) for i in range(n)})


def submatchings(matching):
    table = [p for p in cycles(matching) if len(p) == 2]
    for subset in range(1 << len(table)):
        a = list(range(len(matching)))
        for j, (x, y) in enumerate(table):
            if subset >> j & 1:
                a[x], a[y] = y, x
        yield tuple(a)


def census(n):
    ps = list(permutations(range(n)))
    num = {p: len(cycles(p)) for p in ps}
    ident = tuple(range(n))
    c = ident[1:] + (0,)
    counters = Counter()
    for r in ps:
        if compose(r, r) != ident:
            continue
        v = compose(c, r)
        if num[v] + num[r] != n + 1:
            continue
        red = r + tuple(x+n for x in ident)
        blue = tuple(x+n for x in ident) + v
        h = {b: components(b, v) for b in ps}
        for a in submatchings(r):
            d1 = compose(a, v)
            d2 = compose(r, d1)
            for b in ps:
                g = []
                k = []
                for d in (d1, d2):
                    k.append(components(b, d))
                    g.append(2*k[-1] - (num[b]+num[d]+num[compose(b, d)]-n))
                rank = h[b]+1-sum(k)
                assert min(g + [rank]) >= 0
                t = a + tuple(x+n for x in b)
                tri = native_table(red, blue, t)
                both_planar = max(g) == 0
                assert tri.isSphere() == (both_planar and rank == 0)
                if both_planar:
                    group = tri.fundamentalGroup()
                    group.simplify()
                    assert group.countGenerators() == rank and group.countRelations() == 0
                    counters['planar'] += 1
                    counters['positive_free_rank'] += (rank > 0)
                counters['sphere'] += tri.isSphere()
                counters['total'] += 1
    print(n, dict(counters), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sizes', nargs='*', type=int, default=[2, 3, 4, 5])
    for size in parser.parse_args().sizes:
        census(size)
