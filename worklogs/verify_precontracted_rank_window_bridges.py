"""Open native twin repairs before a rank cut; retain the two extremal transition fragments."""

from collections import Counter
from itertools import pairwise
from random import Random

from alternating_high_cuff_paths import cuff_trees
from verify_rare_switch_window_repairs import Arc, stock, visible


def run(chronology):
    n = len(chronology)
    _, red_native, green_native = cuff_trees(chronology)
    # Exchange the empty initial attachment H1 for the empty terminal H_{m+1}.
    assert red_native[0][2] == [] or not red_native[0][2]
    assert chronology[-1] == n
    red_native = [*red_native[1:], (n, 0, ())]
    def convert(arcs):
        return [Arc(chronology[a-1] if a else 0, chronology[b-1] if b else 0,
                    tuple(hits), j) for j, (a, b, hits) in enumerate(arcs, 1)]
    totals = dict(nodes=0, twins=0, hits=0, bridges=0, stub_deletions=0)
    switch_owners, green_owners = set(), set()
    red_material = Counter()
    def side(x, mid):
        rank = 2*x[1] if isinstance(x, tuple) else 2*x if x > 0 else -x if x < 0 else 2*n+2
        return rank > 2*mid+1
    def descend(lo, hi, times, reds, greens):
        if hi-lo+1 <= 2:
            return
        mid = (lo+hi)//2
        wall = -(2*mid+1)
        current = [list(filter(lambda a: side(a, mid) == bool(k), times)) for k in range(2)]
        ext = {a for g in greens for a in (g.a,g.b) if a not in times}
        assert 1 <= len(ext) <= 2
        assert times[0] == lo or times[0]+1 == lo
        assert times[-1] in (hi,hi-1)
        reals = [r for r in reds if r.a in times and r.b in times]
        assert [(r.a,r.b) for r in sorted(reals,key=lambda r:times.index(r.a))] == list(pairwise(times))
        switches = [r for r in reals if side(r.a,mid)!=side(r.b,mid)]
        assert switches
        for r in switches:
            assert r.name not in switch_owners
            switch_owners.add(r.name)
        paid, hit_owners = {}, {h:r for r in reds for h in r.hits}
        for child in current:
            for a,b in pairwise(child):
                if (a,b) in {(r.a,r.b) for r in reals}:
                    continue
                assert b==a+1 and a%2
                green=next(g for g in greens if (g.a,g.b)==(a,b))
                assert green.name not in green_owners
                green_owners.add(green.name)
                assert len(green.hits) <= 2
                red_material.update(hit_owners[h].name for h in green.hits)
                assert all(hit_owners[h] in switches for h in green.hits)
                for x in (a,b,*green.hits):
                    assert x not in paid
                    paid[x]=a
                totals['twins']+=1
                totals['hits']+=len(green.hits)
        def open_arc(arc):
            segments=[]
            anchor=paid.get(arc.a,arc.a)
            hits=[]
            for x in (*arc.hits, arc.b):
                if x in paid or x == arc.b:
                    end=paid.get(x,x)
                    if end!=anchor:
                        segments.append(Arc(anchor,end,tuple(hits),arc.name))
                    anchor=end
                    hits=[]
                else:
                    hits.append(x)
            return segments
        atoms=[list(dict.fromkeys(paid.get(x,x) for x in child)) for child in current]
        fragment={r:open_arc(r) for r in reds}
        real_edges={ab for child in atoms for ab in pairwise(child)}
        rs=[s for r in reals if r not in switches for s in fragment[r]]
        assert {(s.a,s.b) for s in rs}==real_edges
        gs=[s for g in greens for s in open_arc(g)]
        def bridge(r):
            choices=[s for s in fragment[r] if side(s.a,mid)!=side(s.b,mid)]
            assert len(choices)==1
            return choices[0]
        # Orient from low to high. The two extreme transitions can coincide.
        last_low=bridge(next(r for r in switches if r.a==current[0][-1]))
        first_high=bridge(next(r for r in switches if r.b==current[1][0]))
        assert last_low.a==atoms[0][-1] and first_high.b==atoms[1][0]
        bridges=list(dict.fromkeys((last_low,first_high)))
        assert all(r.a in atoms[0] and r.b in atoms[1] for r in bridges)
        external=[s for r in reds if r not in reals for s in fragment[r] if s.a in ext or s.b in ext]
        assert len(external)==len(ext)
        assert all(side(s.a,mid)==side(s.b,mid) for s in external)
        rs,gs=visible([*rs,*bridges,*external],gs)
        def halves(arc):
            row=(arc.a,*arc.hits,arc.b)
            flips=[i for i in range(1,len(row)) if side(row[i-1],mid)!=side(row[i],mid)]
            assert len(flips)<=1
            if not flips:
                return [(int(side(arc.a,mid)),arc)]
            j=flips[0]
            return [(int(side(arc.a,mid)), Arc(arc.a,wall,tuple(row[1:j]),arc.name)),
                    (int(side(arc.b,mid)), Arc(wall,arc.b,tuple(row[j:-1]),arc.name))]
        red_halves=[[],[]]
        green_halves=[[],[]]
        for r in rs:
            for k,s in halves(r):
                if s.a==wall or s.b==wall:
                    if (k==0 and r.name!=last_low.name) or (k==1 and r.name!=first_high.name):
                        totals['stub_deletions']+=1
                        continue
                red_halves[k].append(s)
        for g in gs:
            for k,s in halves(g):
                green_halves[k].append(s)
        totals['nodes']+=1
        totals['bridges']+=len(bridges)
        red_material.update(r.name for r in bridges)
        midpoint_green=[g for g in gs if side(g.a,mid)!=side(g.b,mid)]
        assert len(midpoint_green)==1
        assert midpoint_green[0].name not in green_owners
        green_owners.add(midpoint_green[0].name)
        for k,(l,h) in enumerate(((lo,mid),(mid+1,hi))):
            rr,gg=visible(red_halves[k],green_halves[k])
            assert len(rr)==len(gg)==len(atoms[k]) + len({x for a in gg for x in (a.a,a.b)}-set(atoms[k]))-1
            descend(l,h,atoms[k],rr,gg)
    descend(1,n,chronology,convert(red_native),convert(green_native))
    assert max(red_material.values(),default=0)<=3
    return totals


if __name__=='__main__':
    rng=Random(731)
    total={}
    for d in range(2,9):
        for heavy in (False,True):
            for _ in range(4):
                for key,val in run(stock(d,rng,heavy)).items():
                    total[key]=total.get(key,0)+val
    print(total)
