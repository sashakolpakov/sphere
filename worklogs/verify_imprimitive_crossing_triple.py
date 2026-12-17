"""Count all finite noncrossing imprimitive lifts of the three-chord donor."""

import argparse
from collections import Counter
from itertools import permutations
from math import gcd

from verify_double_ring_power_donors import terminal_paths, triangulation
from verify_full_wreath_native_doubling import compose, cycles


def inverse(p):
    ans = [None]*len(p)
    for i, j in enumerate(p):
        ans[j] = i
    return tuple(ans)


def actual_table(a,b,c):
    d = len(a)
    pairs = []
    phases = []
    for i in range(d):
        pairs.extend(((6*i,6*a[i]+3),(6*i+1,6*b[i]+4),(6*i+2,6*c[i]+5)))
        phases.extend((1,1,2))
    matching, terminals, _ = terminal_paths(pairs,phases)
    face = tuple((j+1)%(6*d) for j in matching)
    assert sum(1 for _ in cycles(face)) == 3*d+1
    t = triangulation(pairs,phases,matching,terminals)
    assert t.isValid() and t.isClosed() and t.isConnected() and t.isOrientable()
    group = t.group()
    group.simplify()
    assert group.countGenerators() == 1 and str(group.abelianisation()) == 'Z_3'


def inventory(d, physical_samples):
    if gcd(d,3) != 1:
        return Counter()
    s = tuple((i+1)%d for i in range(d))
    all_perms = list(permutations(range(d)))
    inv = {p: inverse(p) for p in all_perms}
    count = {p: sum(1 for _ in cycles(p)) for p in all_perms}
    full = [(u,compose(u,u)) for u in all_perms if count[u] == 1]
    result = Counter()
    for t in all_perms:
        if count[t]+count[compose(s,t)] != d+1:
            continue
        h = inv[compose(t,s)]
        inside = [p for p in all_perms if count[p]+count[compose(inv[p],t)] == d+count[t]]
        outside = {p for p in all_perms if count[p]+count[compose(inv[p],h)] == d+count[h]}
        for u, u2 in full:
            a, b = compose(t,u), compose(t,u2)
            for inner in inside:
                c = compose(b,inv[inner])
                if compose(c,inv[b]) not in outside:
                    continue
                p = compose(s,compose(c,a))
                if count[p] != count[inner]:
                    continue
                result[d-count[inner]] += 1
                if physical_samples:
                    actual_table(a,b,c)
                    physical_samples -= 1
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-degree', type=int, default=5)
    parser.add_argument('--physical-samples', type=int, default=5)
    args = parser.parse_args()
    expected = [1,2,0,22,142,0]
    for d in range(1,args.max_degree+1):
        counts = inventory(d,args.physical_samples)
        if d <= len(expected):
            assert sum(counts.values()) == expected[d-1]
        print(d, sum(counts.values()), dict(sorted(counts.items())), flush=True)
