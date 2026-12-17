"""Compare direct Schreier abelianizations with the orbit incidence formula."""

from itertools import permutations, product
from math import gcd
from regina import engine as regina
from verify_full_wreath_native_doubling import cycles


class Components:
    def __init__(self, n):
        self.parents = list(range(n))

    def root(self, i):
        while i != self.parents[i]:
            self.parents[i] = self.parents[self.parents[i]]
            i = self.parents[i]
        return i

    def join(self, i, j):
        i, j = self.root(i), self.root(j)
        self.parents[i] = j
        return i != j


def abelianization(n, rows):
    group = regina.GroupPresentation(n)
    for row in rows:
        word = regina.GroupExpression()
        for i, power in enumerate(row):
            if power:
                word.addTermLast(i, power)
        group.addRelation(word)
    return group.abelianisation()


def compare(a, clocks, powers):
    n = len(a)
    hs = []
    b = list(a)
    for clock, q in zip(clocks, powers):
        h = list(range(n))
        for _ in range(q):
            h = [clock[i] for i in h]
        hs.append(h)
        b = [h[i] for i in b]
    a_cycles = list(cycles(a))
    b_cycles = list(cycles(b))
    tree = Components(n)
    arc_ids = []
    rank = 0
    for p in (a, *clocks):
        for i, j in enumerate(p):
            if tree.join(i, j):
                arc_ids.append(None)
            else:
                arc_ids.append(rank)
                rank += 1
    if rank != len(clocks)*n+1:
        return False

    rows = []
    for stock, use_k in ((a_cycles, False), (b_cycles, True)):
        for cycle in stock:
            row = [0] * rank
            for i in cycle:
                trail = [i]
                if use_k:
                    j = a[i]
                    for role, (clock, q) in enumerate(zip(clocks, powers), start=1):
                        for _ in range(q):
                            trail.append(role*n+j)
                            j = clock[j]
                for arc in trail:
                    if arc_ids[arc] is not None:
                        row[arc_ids[arc]] += 1
            rows.append(row)
    direct = abelianization(rank, rows)

    parts = Components(n)
    for i in range(n):
        for h in hs:
            parts.join(i, h[i])
        parts.join(i, a[i])
    roots = sorted({parts.root(i) for i in range(n)})
    k_cycles = [(circle, q) for clock, q in zip(clocks, powers) for circle in cycles(clock)]
    w = sum(1 for h in hs for _ in cycles(h))
    v, u = len(k_cycles), len(roots)
    twice_genus = len(clocks)*n + 2*u - len(a_cycles) - len(b_cycles) - w
    free = w-u-v+1 + twice_genus
    assert free >= 0 and twice_genus >= 0 and twice_genus % 2 == 0
    matrix = [[0] * (free+v) for _ in roots]
    for j, (circle, q) in enumerate(k_cycles):
        d = gcd(q, len(circle))
        for start in circle[:d]:
            matrix[roots.index(parts.root(start))][j] += q//d
    predicted = abelianization(free+v, matrix)
    assert direct == predicted, (a, clocks, powers, str(direct), str(predicted))
    return True


if __name__ == '__main__':
    for n in range(1, 5):
        stock = list(permutations(range(n)))
        checks = sum(compare(a, (k,), (q,)) for a, k, q in product(stock, stock, (1, 2, 3, 4, 6)))
        print(n, checks)
    for n in range(1, 4):
        stock = list(permutations(range(n)))
        checks = sum(compare(a, (k, l), powers)
                     for a, k, l, powers in product(stock, stock, stock, ((2, 3), (3, 4))))
        print('two powers', n, checks)
