"""Verify the improved marginal weights on face tables from schreier_census --emit."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
import sys

from verify_fragments import PERMS, edge_walks, first_two


def check(gluing):
    faces = defaultdict(list)
    n = len(gluing)//4
    for walk in edge_walks(gluing):
        pieces = first_two(walk)
        original = not pieces
        for indices in pieces or [range(len(walk))]:
            support = frozenset(walk[i][1] for i in indices)
            assert len(support) == len(indices)
            for f in support:
                faces[f].append((original, support))
    for f, entries in faces.items():
        supports = [s for _, s in entries]
        q = sum(F((-1)**(size+1), len(frozenset.union(*part)))
                for size in range(1, len(entries)+1)
                for part in combinations(supports, size))
        exceptional = (len(entries) == 3 and sum(o for o, _ in entries) == 1
                       and all(s == {f} for s in supports))
        weight = F()
        for o, s in entries:
            d = len(s)
            weight += F(1, (2 if o else 4)*d)
            if not exceptional:
                if o and d < n:
                    weight += F(1, 24*d*(d+1))
                if not o:
                    weight += F(1, 60*d)
        assert q >= weight, (n, f, entries, q, weight)
        for (o1, s), (o2, t) in combinations(entries, 2):
            if o1 != o2 and min(len(s), len(t)) >= 2:
                assert len(s&t) <= (min(len(s), len(t))+1)//2
                two_marginals = F(1, len(s))+F(1, len(t))
                assert two_marginals-F(1, len(s|t)) >= F(5, 8)*two_marginals


if __name__ == '__main__':
    count = 0
    for line in sys.stdin:
        if line.startswith('faces '):
            _, n, v, *entries = line.split()
            check([(int(e)//24, PERMS[int(e)%24]) for e in entries])
            count += 1
    if not count:
        sys.exit('Expected at least one face table from schreier_census N --emit.')
    print('tables checked', count)
