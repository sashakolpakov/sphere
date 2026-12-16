"""Compare isotone twin assignments with independently compiled strict-register costs."""
from collections import defaultdict
from itertools import groupby,product
from fractions import Fraction
from random import Random

from verify_uncut_register_record_cost import run_step, tree_layout


def gather(word,tree):
    # Double every numerical coordinate for the native strict-only tests.
    _, top = tree_layout(tree)
    seq=[(2*k,t) for t,k in enumerate(word)]
    limits=set()
    spans=[]
    cost=0
    virtuals=0
    def visit(seq,node):
        nonlocal cost, virtuals
        if node is None:
            assert [t for _,t in seq]==sorted(t for _,t in seq)
            return
        split,left,right=node
        keys=[k for k,_ in seq]
        step=run_step(keys,2*split)
        cost+=step.totals.cost
        virtuals+=step.totals.inserted
        runs=[list(rows) for _,rows in groupby(range(len(seq)),key=lambda i:keys[i]<2*split)]
        tags={}
        for run in runs[1:-1]:
            is_max=keys[run[0]]<2*split
            for walk in (run,run[::-1]):
                stack=[]
                def close():
                    if not stack:
                        return
                    first,last=stack[0],stack[-1]
                    spans.append((min(first,last),max(first,last)))
                    for tag in stack:
                        for bound in (first,last):
                            if bound!=tag:
                                limits.add((tag,bound) if is_max else (bound,tag))
                record=keys[walk[0]]
                for a,i in enumerate(walk):
                    k,t=seq[i]
                    if (k>record if is_max else k<record):
                        gap=min(i,walk[a-1])
                        indicator=step.indicators[gap]
                        if indicator.insert:
                            assert gap not in tags
                            tags[gap]=stack[-1]
                        close()
                        stack=[]
                        record=k
                    if k==record:
                        stack.append(t)
                close()
        children=([],[])
        for i,item in enumerate(seq):
            child=children[int(item[0]>=2*split)]
            child.append(item)
            if i in tags:
                child.append((step.indicators[i].previous_record,tags[i]))
        for child,expected in zip(children,step.children):
            assert tuple(k for k,_ in child)==expected
        for child,branch in zip(children,(left,right)):
            visit(child,branch)
    visit(seq,top)
    return cost, virtuals, limits,spans


def defects(fine,tree):
    # Input values are ranks 2*x+b. Double them again for strict-only scans.
    _, layout=tree_layout(tree)
    detailed=[]
    def visit(seq,node):
        if node is None or len(seq)<2:
            return 0,0
        split,left,right=node
        cut=4*split
        first_bad=last_bad=0
        runs=[list(r) for _,r in groupby(seq,key=lambda v:v<cut)]
        for run in runs[1:-1]:
            is_max=run[0]<cut
            for scan in (run,run[::-1]):
                record=scan[0]//4
                attain=[]
                def bad():
                    extreme=(max if is_max else min)(attain)
                    return int(attain[0]!=extreme),int(attain[-1]!=extreme)
                for v in scan:
                    key=v//4
                    if (key>record if is_max else key<record):
                        f,l=bad()
                        detailed.append((record,f,l,True))
                        first_bad+=f
                        last_bad+=l
                        attain=[]
                        record=key
                    if key==record:
                        attain.append(v)
                terminal=bad()[0]
                first_bad+=terminal
                detailed.append((record,terminal,0,False))
        child=run_step(seq,cut).children
        for a,branch in zip(child,(left,right)):
            f,l=visit(a,branch)
            first_bad+=f
            last_bad+=l
        return first_bad,last_bad
    f,l=visit([2*v for v in fine],layout)
    return f,l,detailed


def exposures(word,tree):
    """Conservative tag intervals of old plateaux, counting both scan directions."""
    _,layout=tree_layout(tree)
    seen=defaultdict(int)
    seq=[]
    for x in word:
        seq.append((x,seen[x],seen[x]))
        seen[x]+=1
    result=[]
    def compact(items):
        buckets=[]
        for x,part in groupby(items,key=lambda item:item[0]):
            part=list(part)
            buckets.append((x,min(item[1] for item in part),max(item[2] for item in part)))
        return buckets
    def visit(seq,node):
        if node is None or len(seq)<2:
            return
        seq=compact(seq)
        split,left,right=node
        keys=[x for x,_,_ in seq]
        indicators=run_step([2*x for x in keys],2*split).indicators
        widened=list(seq)
        markers={}
        runs=[list(part) for _,part in groupby(range(len(seq)),key=lambda i:keys[i]<split)]
        for run in runs[1:-1]:
            is_max=keys[run[0]]<split
            for scan in (run,run[::-1]):
                record=keys[scan[0]]
                attain=[]
                def finish(exit_gap):
                    low=min(seq[i][1] for i in attain)
                    high=max(seq[i][2] for i in attain)
                    result.append((record,low,high,exit_gap is not None))
                    for i in attain:
                        x,l,r=widened[i]
                        widened[i]=(x,min(l,low),max(r,high))
                    if exit_gap is not None and indicators[exit_gap].insert:
                        markers[exit_gap]=(record,low,high)
                for j,i in enumerate(scan):
                    x=keys[i]
                    if (x>record if is_max else x<record):
                        finish(min(i,scan[j-1]))
                        record=x
                        attain=[]
                    if x==record:
                        attain.append(i)
                finish(None)
        children=([],[])
        for i,item in enumerate(widened):
            child=children[int(item[0]>=split)]
            child.append(item)
            if i in markers:
                child.append(markers[i])
        visit(children[0],left)
        visit(children[1],right)
    visit(seq,layout)
    return result


def twins(tree):
    if isinstance(tree,int):
        return (2*tree,2*tree+1)
    return tuple(twins(c) for c in tree)


def interval_inventory(m, intervals, z):
    values=[Fraction(1)]
    for t in range(1,m):
        values.append(z*sum(weight*z**sum(c for lo,hi,c in intervals if s<=lo<t<=hi) for s,weight in enumerate(values)))
    return sum(values)


def check_interval_inventory(rng):
    for _ in range(100):
        m=rng.randrange(1,10)
        intervals=[]
        for _ in range(rng.randrange(1,10)):
            l=rng.randrange(m)
            intervals.append((l,rng.randrange(l,m),rng.choice((1,3))))
        z=Fraction(2,3)
        direct=0
        for bits in product((0,1),repeat=m-1):
            selected=[t for t,b in enumerate(bits,start=1) if b]
            charge=len(selected)+sum(c for l,r,c in intervals if any(l<t<=r for t in selected))
            direct+=z**charge
        assert direct==interval_inventory(m,intervals,z)


def safe(word,spans):
    linked=defaultdict(list)
    for a,b in spans:
        linked[word[a]].append((a,b))
    last={}
    gaps=[]
    for t,x in enumerate(word):
        if x in last and not any(a<=last[x] and t<=b for a,b in linked[x]):
            gaps.append(t)
        last[x]=t
    return set(gaps)


def check(w,tree,assignments):
    old,virtuals,limits,spans=gather(w,tree)
    safe_gaps=safe(w,spans)
    accepted=strict=0
    for bits in assignments:
        if any(bits[a]>bits[b] for a,b in limits):
            continue
        accepted+=1
        refined=[2*k+b for k,b in zip(w,bits)]
        last={}
        flips=[]
        guaranteed=[]
        for t,(k,b) in enumerate(zip(w,bits)):
            if k in last and bits[last[k]]!=b:
                flips.append(t)
                if any(old_k==k for old_k,old_b in zip(w[:last[k]+1],bits[:last[k]+1]) if old_b==b):
                    guaranteed.append(t)
            last[k]=t
        new, more, _,sp=gather(refined,twins(tree))
        assert new==old+len(flips) and more==virtuals
        if set(flips)<=safe_gaps:
            assert set(guaranteed)<=safe(refined,sp)
        else:
            strict+=1
    return accepted,strict,virtuals


if __name__=='__main__':
    rng=Random(654)
    check_interval_inventory(Random(241))
    tree=((0,1),(2,(3,4)))
    total=outside=markers=0
    for _ in range(20):
        word=tuple(rng.randrange(5) for _ in range(9))
        a,b,c=check(word,tree,product((0,1),repeat=len(word)))
        total+=a; outside+=b; markers+=c
    word=(4,0,1,0,2,0,1,0,4,1,0,1,2,0,4)
    a,b,c=check(word,(((0,1),(2,3)),4),(tuple(rng.randrange(2) for _ in word) for _ in range(900)))
    total+=a; outside+=b; markers+=c
    extra=0
    charged_bad=exposed=0
    for _ in range(240):
        w=tuple(rng.randrange(5) for _ in range(rng.randrange(12,64)))
        old,_,_,_=gather(w,tree)
        b=tuple(rng.randrange(2) for _ in w)
        finer=tuple(2*x+y for x,y in zip(w,b))
        delta=gather(finer,twins(tree))[0]-old
        f,l,detail=defects(finer,tree)
        prev={}
        flips=0
        for x,y in zip(w,b):
            flips+=x in prev and prev[x]!=y
            prev[x]=y
        assert flips+f<=delta<=flips+f+2*l,(w,b,delta,f,l,flips)
        per_key=defaultdict(list)
        for x,bit in zip(w,b):
            per_key[x].append(bit)
        risk=0
        for (x,lo,hi,has_exit),(fine_x,first,last,fine_exit) in zip(exposures(w,tree),detail,strict=True):
            assert (x,has_exit)==(fine_x,fine_exit)
            if len(set(per_key[x][lo:hi+1]))>1:
                risk+=1+2*int(has_exit)
            else:
                assert first==last==0
        assert f+2*l<=risk,(w,b,f,l,risk)
        exposed+=risk
        extra+=delta-flips-f
        charged_bad+=f+l
    assert extra and charged_bad
    print(f'240 arbitrary fine arrays, {charged_bad} observed endpoint defects and {extra} extra bottom switches, total exposure bound {exposed}')
    assert outside and markers
    print(f'{total} exact charge-preserving refinements, {outside} beyond constant plateaux, {markers} virtuals on source words')
