"""Separate native register rows at boundaries of consecutive numerical banks."""

from bisect import bisect_right
from collections import Counter
from itertools import combinations, permutations
from random import Random

from verify_multivisit_register_crossings import verify
from verify_recursive_record_register import Edge, Visit, compile_register
from verify_renewed_register_cells import check, restricted_orders


def bank_walk(visits, bounds):
    bank = lambda x: bisect_right(bounds, x) - 1
    for u, v in zip(visits, visits[1:]):
        a, b = bank(u.key), bank(v.key)
        if a == b:
            yield [u,v], 0
            continue
        lo, hi = sorted((u.key, v.key))
        endpoints = {x for boundary in bounds[min(a,b)+1:max(a,b)+1]
                     for x in (boundary-1, boundary) if lo < x < hi}
        path = sorted(endpoints, reverse=u.key>v.key)
        gap = (v.rank-u.rank)/(1+len(path))
        yield [u, *(Visit(key,u.rank+i*gap) for i,key in enumerate(path,1)), v], abs(a-b)


def project(data, visits, old_edges, interval, extract, stats, bounds):
    bank = lambda x: bisect_right(bounds, x) - 1
    trace = [visits[0]]
    available = {}
    for (steps, crossings), edge in zip(bank_walk(visits,bounds),old_edges,strict=True):
        trace.extend(steps[1:])
        stats['bank_crossings'] += crossings
        stats['bank_virtual'] += len(steps)-2
        if not crossings:
            available[steps[0],steps[1]] = edge
            continue
        for u,v in zip(steps,steps[1:]):
            if bank(u.key) != bank(v.key):
                assert abs(u.key-v.key)==1
                continue
            piece = interval(u.key,v.key,edge.state)
            row = extract(edge.row,piece)
            available[u,v] = Edge(row,edge.state,(u.rank+v.rank)/2)
            stats['bank_extracts'] += row is not None
        assert len(data.rows[edge.row]) <= 8*(crossings+1)
    components = []
    for i,(lo,hi) in enumerate(zip(bounds,bounds[1:])):
        part = [u for u in trace if bank(u.key)==i]
        edges = []
        for u,v in zip(part,part[1:]):
            if (u,v) in available:
                edges.append(available[u,v])
            else:
                assert u.key==v.key and u.key in (lo,hi-1)
                # A missing edge has empty interior. A comparison involving
                # it can only have an empty common word.
                edges.append(Edge(None,int(u.rank),(u.rank+v.rank)/2))
                stats['bank_empty_excursions'] += 1
        if part:
            components.append((lo,hi,part,edges))
    assert sum(len(e[2]) for e in components)==len(visits)+stats['bank_virtual']
    assert stats['bank_virtual']<=2*stats['bank_crossings']
    return components


def test(word,bounds):
    def prepare(*args):
        return project(*args,bounds)
    def compiler(*args):
        return verify(*args,None,recursive=lambda *arr:compile_register(*arr,prepare=prepare))
    return check(tuple(word),False,True,compiler=compiler)


def check_epochs(h):
    for order in permutations(range(h)):
        x=0
        visited_right=set()
        for depth in order:
            bit=1<<(h-1-depth)
            assert not x&bit
            y=(x//(2*bit))*(2*bit)+bit
            assert x<y and (x^y).bit_length()==h-depth
            for i in range(h):
                power=h-1-i
                if y & (1<<power):
                    visited_right.add((i,y>>(power+1)))
            x=y
        assert len(visited_right)==h


if __name__ == '__main__':
    for h in range(1,8):
        check_epochs(h)
    total = Counter()
    for g,b in ((2,2),(3,2),(4,2)):
        for order in restricted_orders(g,b):
            for q in (1,2):
                for boundaries in combinations(range(1,g),q):
                    result=test(order,(0,*boundaries,g))
                    total.update({k:v for k,v in result.items() if k.startswith('bank_') or k=='arrays'})
    print(dict(total),flush=True)
    rng=Random(734)
    for g in (8,12):
        word=list(range(g))*3
        rng.shuffle(word)
        result=test(word,(0,2,g-3,g))
        print(g,dict(result),flush=True)
