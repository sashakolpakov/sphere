"""Compare two signed cusp tests with the six first-return families on one block."""
from collections import defaultdict
from random import Random

from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_reversing_cycle_registrations import (
    group_from_words,
    make_base,
    prism,
    signed_words,
)
from verify_two_block_cubic_six_words import SIX, filled_group


def root_and_reflection(h,rng):
    buckets = defaultdict(list)
    for cycle in cycles(h):
        buckets[len(cycle)].append(cycle)
    p,x = [None]*len(h),[None]*len(h)
    pairs = []
    for length,bucket in buckets.items():
        rng.shuffle(bucket)
        while bucket:
            left = bucket.pop()
            if length % 2 and (not bucket or rng.randrange(3) == 0):
                for i,site in enumerate(left):
                    p[site] = left[(i+(length+1)//2)%length]
                period = left
            else:
                right = bucket.pop()
                r = rng.randrange(length)
                for i,site in enumerate(left):
                    p[site] = right[(i+r)%length]
                    p[right[(i+r)%length]] = left[(i+1)%length]
                period = [left[0]]
                while p[period[-1]] != period[0]:
                    period.append(p[period[-1]])
                pairs.append((left,right))
            phase = rng.randrange(len(period))
            for i,site in enumerate(period):
                x[site] = period[(phase-i)%len(period)]
    return tuple(p),tuple(x),pairs


def test(t,s,p,x,pairs):
    n = len(t)
    h = compose(s,t)
    y = compose(x,p)
    z = compose(inverse(p),s)
    assert compose(p,p) == h and compose(x,compose(p,x)) == inverse(p)
    assert compose(y,y) == tuple(range(n))
    assert compose(p,z) == s and compose(inverse(p),compose(compose(p,inverse(z)),p)) == t
    k = tuple(n+i for i in range(n))+h
    edge = tuple(n+s[i] for i in range(n))+s
    assert sum(len(list(cycles(q))) for q in (k,edge,compose(inverse(k),edge))) == 2*n+2
    outputs = []
    offsets = []
    rank = [0,0]
    for side,v in enumerate((x,y)):
        pair = compose(h,v)+tuple(n+v[i] for i in range(n))
        assert compose(pair,compose(k,pair)) == inverse(k)
        labels = [0]*n
        for left,right in pairs:
            if v[left[0]] in right:
                rank[side] += 1
                for i in left:
                    labels[i] = rank[side]
                for i in right:
                    labels[i] = -rank[side]
        offsets.append(sum(rank[:side]))
        outputs.append(signed_words(edge,pair,labels+labels))
    assert sum(rank) == len(pairs)
    words = [[(1 if v>0 else -1)*(abs(v)+offset) for v in word]
             for group,offset in zip(outputs,offsets) for word in group]
    reduced = group_from_words(len(pairs),words)
    full = filled_group({'x': x,'y': y,'z': inverse(z)}, SIX)
    assert full.abelianisation() == reduced.abelianisation()
    full.simplify()
    assert (full.countGenerators()==0) == (reduced.countGenerators()==0)
    return min(rank)>0,reduced.countGenerators()==0


def main():
    rng = Random(17791)
    total = mixed = passing = 0
    for length in (4,6,8,10):
        t,s = make_base(prism(length))
        h = compose(s,t)
        for _ in range(40):
            p,x,pairs = root_and_reflection(h,rng)
            both,yes = test(t,s,p,x,pairs)
            total += 1
            mixed += both
            passing += yes
    print(f"Matched {total} six-word presentations. Both signed groups had generators in {mixed}.")
    print(f"Both native tests simplified to the trivial group in {passing} cases.")


if __name__ == '__main__':
    main()
