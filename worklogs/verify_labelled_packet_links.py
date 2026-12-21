"""Verify the link inequalities on all labelled graphs by subset inversion.

For a set of edges F write r(F) for the number of components minus
the number of vertices, with isolated vertices counted. Invert r by
inclusion-exclusion on all subsets, multiply each coefficient by
the probability that the subset survives thinning, then sum over
subsets again. The expected number of surviving isolated and
nonisolated vertices must be added back after the two transforms.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import lcm

from verify_virtual_packets import COEFFICIENTS


def all_labelled(n):
    edges = list(combinations(range(n), 2))
    E = len(edges)
    N = 1 << E
    M = lcm(*range(1, 2 * n + E + 2))
    tab = []
    ws = []
    ds = []
    for mask in range(N):
        h = list(range(n))
        d = [0] * n
        for r, (a, b) in enumerate(edges):
            if mask >> r & 1:
                d[a] += 1
                d[b] += 1
                i, j = h[a], h[b]
                h = [j if x == i else x for x in h]
        ds.append(d)
        tab.append(len(set(h)) - n)
        ws.append(M // (2 * (n - d.count(0)) + mask.bit_count() + 1))

    def transform(k):
        for r in range(E):
            step = 1 << r
            for i in range(0, N, 2 * step):
                for j in range(i, i + step):
                    tab[j + step] += k * tab[j]

    transform(-1)
    for i in range(N):
        tab[i] *= ws[i]
    transform(1)
    for m in range(max(4, n), 7):
        scale, t, b, cs = COEFFICIENTS[m]
        maximum = max(
            t * (v + M * n // 3)
            + M * n * scale // 3
            + M * sum(cs[p] * (2 * m + 2 + p - 3 * n) for p in d)
            for v, d in zip(tab, ds)
        )
        assert maximum <= b * M
        print(n, m, N, Q(maximum, M))


if __name__ == "__main__":
    for n in range(1, 7):
        all_labelled(n)
