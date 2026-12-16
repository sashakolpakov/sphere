"""Check strict-only band charges and the projected source's geometric substitutions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

from verify_guarded_register_spine import at_key, balanced, reduce_repeats
from verify_uncut_register_record_cost import record_cost, run_step


def local(word, h, target):
    bands = [(target, target+1)]
    scopes = []
    lo, hi = 0, 2**h
    while hi-lo > 1:
        mid = (hi+lo)//2
        scopes.append((lo,mid,hi))
        if target < mid:
            bands.append((mid,hi))
            hi = mid
        else:
            bands.append((lo,mid))
            lo = mid
    bands.sort()
    where = {k: 2*j for j, (a,b) in enumerate(bands) for k in range(a,b)}
    seq = reduce_repeats(where[x] for x in word)
    switches = records = 0
    for _, mid, _ in scopes:
        cut = where[mid]
        data = run_step(seq, cut)
        s,r = at_key(seq,data,cut,where[target])
        switches += s
        records += r
        seq = reduce_repeats(data.children[int(target>=mid)])
    return switches+records


def update(bits, probs):
    """The raw law on a target spine, 1 denotes continuing and 0 departing."""
    outcomes = []
    def descend(i, now, weight):
        if i == len(bits):
            outcomes.append((tuple(now), i, weight))
            return
        for choice in (1,0):
            chance = probs[i] if bits[i] != choice else 1-probs[i]
            nxt = now.copy()
            nxt[i] = choice
            if choice:
                descend(i+1,nxt,weight*chance)
            else:
                outcomes.append((tuple(nxt),i,weight*chance))
    descend(0,list(bits),F(1))
    assert sum(w for _,_,w in outcomes)==1
    return outcomes


def verify_source(probs,z,b):
    # From a raw entry to child category j, wait for the first different child
    # category. Mark completed internal parent interruptions with z and the
    # final preceding parent interruption with b. Solve on the two transient
    # full spine states directly using actual preferred-bit transitions.
    p=probs[0]
    checks=0
    for child in product((0,1),repeat=len(probs)-1):
        j=next((i for i,x in enumerate(child) if x==0), len(child))
        internal_q=1
        for q in probs[1:1+min(j+1,len(child))]:
            internal_q*=1-q
        internal_q=1-internal_q
        exits=[Counter(),Counter()]
        mat=[[F(a==i) for i in range(2)] for a in range(2)]
        for a in range(2):
            for nxt,cat,w in update((a,)+child,probs):
                if cat==0:
                    assert nxt[1:]==child
                    mat[a][0]-=w
                elif cat==j+1:
                    assert nxt[1:]==child
                    mat[a][1]-=w*(z if a==0 else 1)
                else:
                    exits[a][nxt[1:]]+=w*(b if a==0 else 1)
        det=mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0]
        law={nxt:w for nxt,cat,w in update(child,probs[1:]) if cat!=j}
        assert sum(law.values())==internal_q
        for nxt,w in law.items():
            actual=(mat[0][0]*exits[1][nxt]-mat[1][0]*exits[0][nxt])/det
            prediction=(w/internal_q)*(1-p+p*b)*internal_q/(internal_q+p*(1-internal_q)*(1-z))
            assert actual==prediction
            checks+=1
    return checks


if __name__=='__main__':
    rng=Random(18)
    words=0
    for h in range(1,7):
        g=2**h
        tree=balanced(0,2*g)
        seqs=[tuple(rng.randrange(g) for _ in range(5*g)) for _ in range(15)]
        if h<=3:
            seqs.extend(product(range(g),repeat=4))
        for word in seqs:
            assert sum(local(word,h,c) for c in set(word))==record_cost(tuple(2*x for x in word),tree).cost
            words+=1
    kernels=0
    for h in range(2,9):
        for z,b in ((F(1,3),F(1,2)), (F(1),F(1)), (F(0),F(0))):
            kernels+=verify_source(tuple(F(1,i+2) for i in range(h)),z,b)
    print(f'{words} exact charge comparisons; {kernels} rational first-exit comparisons')
