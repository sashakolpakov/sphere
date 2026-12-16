"""Recompile shared-record hit rows as two child transitions around a virtual visit."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from random import Random

from verify_clock_cycle_substitution import cycles
from verify_complementary_register_slides import align,copy_before,slide
from verify_multivisit_register_crossings import verify
from verify_renewed_register_cells import check,recover,restricted_orders


@dataclass(frozen=True)
class Visit:
    key:int
    rank:Fraction


@dataclass
class Edge:
    row:int|None
    state:int
    slot:Fraction


def compile_register(data,values,state,back,owner,marker,firings,packets,answer,comb=False,prepare=None):
    g=values[-1]
    n=len(values)-1
    stats=Counter(arrays=1)
    def interval(a,b,snapshot):
        lo,hi=sorted((a,b))
        return [x for i in range(lo+1,hi) for x in state(snapshot)[i]]
    def extract(row,piece):
        if not piece:
            return None
        assert row is not None
        data.replace([(row,align(data,row,piece))])
        return len(data.rows)-2
    def solve(lo,hi,visits,edges,depth):
        assert len(edges)==max(0,len(visits)-1)
        assert all(u.rank<e.slot<v.rank for u,e,v in zip(visits,edges,visits[1:]))
        stats['max_depth']=max(stats['max_depth'],depth)
        if hi-lo<=1 or not edges:
            return
        mid=lo+1 if comb else (lo+hi)//2
        switches=[i for i in range(len(edges)) if (visits[i].key<mid)!=(visits[i+1].key<mid)]
        switch_set=set(switches)
        stats['switches']+=len(switches)
        # Each projected child gap will have its intermediate visit (if any)
        # and one or two literal principal rows.
        local={(u,v):([], [e]) for i,(u,e,v) in enumerate(zip(visits,edges,visits[1:])) if i not in switch_set}
        bookends=[]
        for i,j in zip(switches[-2::-1],switches[:0:-1]):
            u,v=visits[i],visits[j+1]
            run=visits[i+1:j+1]
            right_run=run[0].key>=mid
            extremum=(min if right_run else max)(visit.key for visit in run)
            left,right=(max(u.key,v.key),extremum) if right_run else (extremum,min(u.key,v.key))
            early,late=edges[i],edges[j]
            shared=interval(left,right,early.state)
            assert shared==interval(left,right,late.state)
            old,new=late.row,early.row
            if old is not None and new is not None:
                extra=slide(data,old,new,shared)
            else:
                assert not shared
                extra=None
                if new is not None:
                    data.rows.append(copy_before(data,data.rows[new]))
                    extra=len(data.rows)-1
            projected=Edge(None,early.state,early.slot)
            for idx,e,outer,inside,forward in ((old,late,v.key,run[-1].key,False),
                                               (extra,early,u.key,run[0].key,True)):
                farther=outer<max(u.key,v.key) if right_run else outer>min(u.key,v.key)
                if farther:
                    projected=Edge(extract(idx,interval(u.key,v.key,e.state)),e.state,e.slot)
                tail=interval(inside,extremum,e.state)
                tail_row=extract(idx,tail)
                if tail:
                    bookends.append((i,j,e,forward,right_run,tail_row))
                if idx is not None:
                    assert len(data.rows[idx])<=15
            local[u,v]=([], [projected])
            stats['exchanges']+=1
            stats['nonempty_common']+=bool(shared)
        for i,j,source,forward,right_run,tail in bookends:
            scan=range(i+1,j+1) if forward else range(j,i,-1)
            record=visits[scan[0]].key
            for idx in scan[1:]:
                value=visits[idx].key
                if (value>=record if right_run else value<=record):
                    continue
                pos=idx-1 if forward else idx
                u,v=visits[pos],visits[pos+1]
                hit=edges[pos]
                assert local[u,v]==([], [hit])
                chunk=interval(value,record,source.state)
                assert chunk==interval(value,record,hit.state)
                chunk_row=None
                if chunk:
                    assert tail is not None and hit.row is not None
                    here=align(data,tail,chunk)
                    there=align(data,hit.row,chunk)
                    pair=[(hit.row,there),(tail,here)]
                    data.replace(pair if forward else pair[::-1])
                    chunk_row=len(data.rows)-2
                other=u if forward else v
                leftover=interval(other.key,record,hit.state)
                rest=extract(hit.row,leftover)
                if hit.row is not None:
                    assert len(data.rows[hit.row])<=14
                if other.key==record:
                    local[u,v]=([], [Edge(chunk_row,hit.state,hit.slot)])
                else:
                    middle=Visit(record,hit.slot)
                    row1,row2=(rest,chunk_row) if forward else (chunk_row,rest)
                    e1=Edge(row1,hit.state,(u.rank+middle.rank)/2)
                    e2=Edge(row2,hit.state,(middle.rank+v.rank)/2)
                    local[u,v]=([middle],[e1,e2])
                    stats['new_visits']+=1
                record=value
                stats['records']+=1
                stats['shared']+=bool(chunk)
        cut=edges[switches[0]].slot if switches else None
        for a,b in ((lo,mid),(mid,hi)):
            child=[t for t in visits if a<=t.key<b]
            if not child:
                continue
            expanded=[child[0]]
            rows=[]
            for u,v in zip(child,child[1:]):
                points,segments=local[u,v]
                expanded.extend(points+[v])
                rows.extend(segments)
            if cut is None:
                solve(a,b,expanded,rows,depth+1)
            else:
                before=sum(t.rank<cut for t in expanded)
                after=sum(t.rank<=cut for t in expanded)
                solve(a,b,expanded[:before],rows[:max(0,before-1)],depth+1)
                solve(a,b,expanded[after:],rows[after:],depth+1)
    times=[Visit(key,Fraction(t)) for t,key in enumerate(values[:-1])]
    initial=[Edge(back(t)+1,t,Fraction(2*t-1,2)) for t in range(1,n)]
    components = [(0,g,times,initial)] if prepare is None else prepare(data,times,initial,interval,extract,stats)
    for lo,hi,visits,edges in components:
        solve(lo,hi,visits,edges,0)
    r,_,physical=data.permutations()
    names={s:i for i,ring in enumerate(cycles(r)) for s in ring}
    old_names={data.names[s]:names[physical[s]] for s in data.rows[0]}
    clock=[names[physical[s]] for s in data.rows[0]]
    records=[([names[physical[s]] for s in data.rows[back(t)]],None if q is None else old_names[q])
             for t,(_,q) in enumerate(firings)]
    assert recover(clock,old_names[marker],{old_names[w] for _,w,_ in packets},records)==answer
    stats['columns']=sum(map(len,data.rows))
    return stats


def test(seq,comb=False):
    return check(tuple(seq),False,True,compiler=lambda *args:verify(*args,None,
                 recursive=lambda *arr:compile_register(*arr,comb=comb)))


if __name__=='__main__':
    totals=Counter()
    for g,b in ((1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)):
        for order in restricted_orders(g,b):
            for comb in (False,True):
                r=test(order,comb)
                r.pop('max_depth',None)
                totals.update(r)
    print('Small recursive record checks:',dict(totals),flush=True)
    for g,b in ((8,4),(12,3),(16,3)):
        rng=Random(902+g)
        seq=list(range(g))*b
        rng.shuffle(seq)
        print('Random array:',g,b,dict(test(seq)),flush=True)
        seq=[a for k in seq if k<g-1 for a in (g-1,k)]+[g-1]
        print('Ordered comb star:',g,len(seq),dict(test(seq,True)),flush=True)
