"""Cut the two physical cuff paths at rank thresholds and repair interrupted native twins."""
from dataclasses import dataclass
from itertools import pairwise
from random import Random

from alternating_high_cuff_paths import cuff_trees


@dataclass(frozen=True)
class Arc:
    a: int
    b: int
    hits: tuple
    name: int


def stock(depth, rng, heavy=False):
    def visit(start, d):
        if not d:
            return [start, start+1], [start]
        left, ll = visit(start, d-1)
        right, rr = visit(start + (1 << d), d-1)
        k = min(len(ll), len(rr), max(int(heavy), (1 << (d-1)) // (2*depth)))
        chosen = [set(rng.sample(options,k)) for options in (ll,rr)]
        packets = []
        for word, cuts in zip((left,right),chosen):
            pieces = [[]]
            for i in word:
                pieces[-1].append(i)
                if i in cuts:
                    pieces.append([])
            packets.append(pieces)
        merged = [i for pair in zip(*packets) for piece in pair for i in piece]
        return merged, [i for i in ll+rr if all(i not in part for part in chosen)]
    return visit(1,depth)[0]


def components(vertices):
    parent = {v:v for v in vertices}
    def root(v):
        while parent[v]!=v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    def add(a,b):
        a,b = root(a),root(b)
        if a == b:
            return False
        parent[a] = b
        return True
    return add


def visible(red, green):
    shared = {h for a in red for h in a.hits} & {h for a in green for h in a.hits}
    def strip(arc):
        return Arc(arc.a,arc.b,tuple(x for x in arc.hits if x in shared),arc.name)
    return [strip(a) for a in red], [strip(a) for a in green]


def treeselect(red, green, chronological):
    cuffs = {v for a in green for v in (a.a,a.b)}
    assert len(green) == len(cuffs)-1
    wanted = {frozenset(pair) for pair in pairwise(chronological)}
    red = sorted(red, key=lambda a:(frozenset((a.a,a.b)) not in wanted, len(a.hits)))
    join = components(cuffs)
    keep = [a for a in red if join(a.a,a.b)]
    assert len(keep) == len(cuffs)-1
    return visible(keep, green)


def run(p):
    n = len(p)
    whole = frozenset(range(1,n+1))
    def node(t):
        return p[t-1] if t else 0  # cuff zero lives just above the final spatial rank
    _, rr, gg = cuff_trees(p)
    def convert(arcs):
        return [Arc(node(a),node(b),tuple(hits),name) for name,(a,b,hits) in enumerate(arcs,1)]
    count = {'nodes':0,'switches':0,'repairs':0,'wall_crossings':0,'repair_crossings':0}
    def rank(x):
        if isinstance(x,tuple):
            return 2*x[1]
        return 2*x if x>0 else -x if x<0 else 2*n+2
    def descend(lo, hi, chronological, red, green):
        real = set(chronological)
        external = {v for g in green for v in (g.a,g.b)}-real
        assert 1 <= len(external) <= 2
        assert all(v not in whole for v in external)
        assert {frozenset((a.a,a.b)) for a in red if a.a in real and a.b in real} == {
            frozenset(pair) for pair in pairwise(chronological)}
        assert sum(a.a not in real or a.b not in real for a in red) == len(external)
        assert {frozenset((a.a,a.b)) for a in green if a.a in real and a.b in real} == {
            frozenset(pair) for pair in pairwise(sorted(real))}
        if hi-lo+1 <= 2:
            return
        mid = (lo+hi)//2
        cut = 2*mid+1
        wall = -cut
        count['nodes'] += 1
        switches = sum((a<=mid)!=(b<=mid) for a,b in pairwise(chronological))
        count['switches'] += switches
        def halves(arcs):
            result = [[],[]]
            crosses = 0
            for arc in arcs:
                row = [arc.a,*arc.hits,arc.b]
                sides = [int(rank(v)>cut) for v in row]
                flips = [i for i in range(1,len(row)) if sides[i]!=sides[i-1]]
                assert len(flips)<=1
                if not flips:
                    result[sides[0]].append(arc)
                else:
                    i=flips[0];crosses+=1
                    result[sides[0]].append(Arc(arc.a,wall,tuple(row[1:i]),arc.name))
                    result[sides[-1]].append(Arc(wall,arc.b,tuple(row[i:-1]),arc.name))
            return result,crosses
        reds, rprice=halves(red); greens,gprice=halves(green)
        assert gprice==1 and switches<=rprice<=switches+len(external)
        count['wall_crossings'] += gprice+rprice
        for low, high, rs, gs in zip((lo,mid+1),(mid,hi),reds,greens):
            current = [x for x in chronological if low<=x<=high]
            rs,gs=treeselect(rs,gs,current)
            internal={frozenset((a.a,a.b)) for a in rs if a.a in current and a.b in current}
            missing=[(a,b) for a,b in pairwise(current) if frozenset((a,b)) not in internal]
            assert all(b==a+1 and a%2 for a,b in missing)
            paid={}
            owners={h:r for r in rs for h in r.hits}
            for a,b in missing:
                arc=next(g for g in gs if g.a==a and g.b==b)
                assert len(arc.hits)<=6
                assert all(owners[h].a not in current or owners[h].b not in current for h in arc.hits)
                count['repair_crossings'] += len(arc.hits)
                for v in (a,b,*arc.hits):
                    assert v not in paid
                    paid[v]=a
            count['repairs'] += len(missing)
            def opened(arcs):
                result=[]
                for arc in arcs:
                    start=paid.get(arc.a,arc.a);run=[]
                    for h in arc.hits:
                        if h in paid:
                            end=paid[h]
                            if start!=end:
                                result.append(Arc(start,end,tuple(run),arc.name))
                            start,run=end,[]
                        else:
                            run.append(h)
                    end=paid.get(arc.b,arc.b)
                    if start!=end:
                        result.append(Arc(start,end,tuple(run),arc.name))
                return result
            current=[x for x in current if x not in paid or paid[x]==x]
            rs,gs=treeselect(opened(rs),opened(gs),current)
            descend(low,high,current,rs,gs)
    descend(1,n,p,convert(rr),convert(gg))
    return count


if __name__=='__main__':
    rng=Random(93)
    cases=repairs=hits=0
    for depth in range(2,9):
        for heavy in (False,True):
            for _ in range(4):
                data=run(stock(depth,rng,heavy))
                cases+=1;repairs+=data['repairs'];hits+=data['repair_crossings']
    print(f'{cases} full recursive overlay programs, {repairs} separate twin repairs with {hits} selected crossings')
