"""Open the native host and terminal paths and compare the two surviving donor stars."""
from itertools import permutations
from random import Random

from alternating_high_cuff_paths import cuff_trees
from verify_alternating_high_portal import build


def source(order):
    n = len(order)
    assert sorted(order) == list(range(1,n+1))
    return tuple(site for t,j in enumerate(order,1) for site in (2*t-1,2*n+2*j-1,2*t)) + tuple(range(2*n+2,4*n+1,2))


def check(order):
    n = len(order)
    p = source(order)
    m = len(p)
    times = {rank: s for s,rank in enumerate(p,1)}
    donor = {j: 2*n+2*j-1 for j in order}
    t = {j: i for i,j in enumerate(order,1)}
    _, words, _, _, _, _, _, bands = build(p)
    _, red, green = cuff_trees(p)
    # Use H_{m+1}, whose variation is empty, instead of the first red edge.
    def row(s):
        band = 2*(m+s)-1
        assert bands[band] == s
        return [x for x in words[band] if abs(x) <= m]
    assert row(1) == row(m+1) == []
    host = green[:2*n-1]
    assert all(not hits for _,_,hits in host)
    for a,b,_ in host:
        assert p[b-1] == p[a-1]+1
    tail = set(range(3*n+1,4*n+1))
    for j,q in donor.items():
        s = 3*n+j
        assert row(s) == [q-1,-q]
    # Native chronological row and green reading after clipping at the tail.
    red_names = {times[q]: j for j,q in donor.items()}
    green_names = {q:j for j,q in donor.items()}
    for j,q in donor.items():
        s = times[q]
        a,b,hits = red[s-1]
        assert p[a-1] == 2*t[j]-1 and p[b-1] == q
        earlier = sorted(l for l in order if l<j and t[l]<t[j])
        assert row(s) == [z for l in earlier for z in (donor[l]-1,-donor[l])]
        assert [green_names[r] for _,r in hits if r in green_names] == earlier
        a,b,hits = green[q-1]
        assert a == times[q] and b == times[q+1]
        cuts = [i for i,(s,_) in enumerate(hits) if s in tail]
        assert len(cuts) == 1 and hits[cuts[0]] == (3*n+j,q)
        native = [red_names[s] for s,_ in hits[:cuts[0]] if s in red_names]
        assert native == [u for u in order[t[j]:] if j<u]
        assert all(s not in red_names for s,_ in hits[cuts[0]:])
    return sum(1 for j in order for l in order if j>l and t[j]>t[l])


if __name__ == '__main__':
    count = crossings = 0
    for n in range(1,8):
        for order in permutations(range(1,n+1)):
            crossings += check(order)
            count += 1
    rng = Random(704)
    for n in (12,20,40):
        order = list(range(1,n+1))
        for _ in range(3):
            rng.shuffle(order)
            crossings += check(order)
            count += 1
    print(f'{count} physical common-hub charts, {crossings} ordered proper crossings')
