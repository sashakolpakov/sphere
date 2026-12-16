"""Compile all separators on streams whose bracketed runs return to their facing extrema."""
from collections import Counter
from dataclasses import dataclass
from itertools import groupby, product
from random import Random

from verify_clock_cycle_substitution import cycles
from verify_complementary_register_slides import align,copy_before,slide
from verify_multivisit_register_crossings import verify
from verify_renewed_register_cells import check,recover


@dataclass
class Edge:
    row: int | None
    time: int


def valid(values,lo,hi):
    if hi-lo<=1 or not values:
        return True
    mid=(lo+hi)//2
    runs=[(side,list(run)) for side,run in groupby(values,key=lambda x:x<mid)]
    for side,run in runs[1:-1]:
        extremum=max(run) if side else min(run)
        if run[0]!=extremum or run[-1]!=extremum:
            return False
    return all(valid([a for a in values if start<=a<end],start,end)
               for start,end in ((lo,mid),(mid,hi)))


def compile_tree(data,visits,state,back,owner,marker,firings,packets,answer):
    stats=Counter(arrays=1)
    all_visits=len(visits)
    g=visits[-1]
    count=all_visits-1
    def solve(lo,hi,times,edges,depth):
        assert len(edges)==max(0,len(times)-1)
        if hi-lo<=1 or not edges:
            return
        mid=(lo+hi)//2
        crossings=[i for i,e in enumerate(edges)
                   if (visits[times[i]]<mid)!=(visits[times[i+1]]<mid)]
        stats['largest_depth']=max(stats['largest_depth'],depth)
        local={}
        # Record every simple edge inside a run, in its old physical placement.
        for i,e in enumerate(edges):
            if i not in crossings:
                local[times[i],times[i+1]]=e
        for i,j in zip(crossings[-2::-1],crossings[:0:-1]):
            t0,t1=times[i],times[j+1]
            p,q=visits[t0],visits[t1]
            run=[visits[t] for t in times[i+1:j+1]]
            in_right=run[0]>=mid
            v=min(run) if in_right else max(run)
            assert run[0]==run[-1]==v
            left,right=(max(p,q),v) if in_right else (v,min(p,q))
            early,late=edges[i],edges[j]
            common=[x for a in range(left+1,right) for x in state(early.time)[a]]
            assert common==[x for a in range(left+1,right) for x in state(late.time)[a]]
            old,new=late.row,early.row
            if old is not None and new is not None:
                extra=slide(data,old,new,common)
            else:
                assert not common
                extra=None
                if new is not None:
                    data.rows.append(copy_before(data,data.rows[new]))
                    extra=len(data.rows)-1
            # The longer crossing on the outside child carries its projected
            # word. The other new row has only bounded endpoint sites.
            older_larger=(q<p) if in_right else (q>p)
            row,t=(old,late.time) if older_larger else (extra,early.time)
            piece=[x for a in range(min(p,q)+1,max(p,q)) for x in state(t)[a]]
            out=None
            if piece:
                assert row is not None
                data.replace([(row,align(data,row,piece))])
                out=len(data.rows)-2
            for idx in (old,extra):
                if idx is not None:
                    assert len(data.rows[idx])<=14
            local[t0,t1]=Edge(out,t)
            stats['exchanges']+=1
            stats['nonempty_common']+=bool(common)
            stats['projected_words']+=bool(piece)
            stats['multivisit']+=len(run)>1
        cut=edges[crossings[0]].time if crossings else None
        for start,end in ((lo,mid),(mid,hi)):
            child=[t for t in times if start<=visits[t]<end]
            slabs=[child] if cut is None else [[t for t in child if t<cut],[t for t in child if t>cut]]
            for slab in slabs:
                child_edges=[local[a,b] for a,b in zip(slab,slab[1:])]
                solve(start,end,slab,child_edges,depth+1)
    solve(0,g,list(range(count)),[Edge(back(t)+1,t) for t in range(1,count)],0)
    r,_,physical=data.permutations()
    names={site:i for i,ring in enumerate(cycles(r)) for site in ring}
    old_names={data.names[s]:names[physical[s]] for s in data.rows[0]}
    clock=[names[physical[s]] for s in data.rows[0]]
    records=[([names[physical[s]] for s in data.rows[back(t)]],None if q is None else old_names[q])
             for t,(_,q) in enumerate(firings)]
    assert recover(clock,old_names[marker],{old_names[w] for _,w,_ in packets},records)==answer
    return stats


def test(values):
    return check(tuple(values),False,True,compiler=lambda *args:verify(*args,None,recursive=compile_tree))


if __name__=='__main__':
    total=Counter()
    for g,n in ((2,6),(3,7),(4,6)):
        used=0
        for seq in product(range(g),repeat=n):
            if set(seq)!=set(range(g)) or not valid(seq,0,g):
                continue
            # Deterministic spread over the complete set, including variable block sizes.
            used+=1
            if used%8==1:
                result=test(seq)
                result.pop('largest_depth',None)
                total.update(result)
    print('Recursive physical checks:',dict(total),flush=True)
    for g in (8,16):
        # Each projected bracketed run is a singleton distinct key, with its
        # visits doubled or tripled in place. Spatial order is bit-reversal.
        rng=Random(g)
        indices=sorted(range(g),key=lambda x:format(x,'0%db'%(g.bit_length()-1))[::-1])
        seq=[x for _ in range(3) for x in indices for _ in range(rng.choice((2,3)))]
        assert valid(seq,0,g)
        print('Larger recursive trace:',g,len(seq),dict(test(seq)),flush=True)
