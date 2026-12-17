"""Check neutral-occurrence smoothing in raw cubic pairings, including dual loops."""
from collections import Counter
from random import Random

from verify_reversing_cycle_registrations import (
    all_reversions,
    assemble,
    make_base,
    prism,
)


def polygons(ports, edge, mate):
    unseen = set(ports)
    while unseen:
        start = cur = min(unseen)
        darts = []
        while cur in unseen:
            darts.append(cur)
            unseen.remove(cur)
            unseen.remove(mate[cur])
            cur = edge[mate[cur]]
        assert cur == start
        yield darts


def exponent_row(darts, labels):
    data = Counter()
    for dart in darts:
        x = labels[dart]
        data[abs(x)] += 1 if x > 0 else -1
    return {x:v for x,v in data.items() if v}


def check(edge, mate, labels):
    ports = range(len(mate))
    source = list(polygons(ports,edge,mate))
    rows = [exponent_row(darts,labels) for darts in source]
    marked = set()
    origins = {}
    for i,darts in enumerate(source):
        for d in darts:
            origins[d] = (i,1)
            origins[mate[d]] = (i,-1)
            if len(rows[i]) <= 2 and abs(labels[d]) not in rows[i]:
                marked.update((d,mate[d]))

    smoothing = {}
    for x in range(0,len(mate),3):
        sites = [d for d in range(x,x+3) if d in marked]
        if sites:
            a,b = sites
            smoothing[a],smoothing[b] = b,a

    kept = set(ports)-marked
    new_edge = {}
    for d in kept:
        u = edge[d]
        while u in marked:
            u = edge[smoothing[u]]
        new_edge[d] = u
    assert all(new_edge[u] == d and u != d for d,u in new_edge.items())

    sums = [Counter() for _ in rows]
    for darts in polygons(kept,new_edge,mate):
        (idx,orientation), = {origins[d] for d in darts}
        if len(rows[idx]) <= 2:
            assert {abs(labels[d]) for d in darts} <= set(rows[idx])
        for x,v in exponent_row(darts,labels).items():
            sums[idx][x] += orientation*v
    assert [{x:v for x,v in r.items() if v} for r in sums] == rows
    return len(marked)//4


if __name__ == '__main__':
    rng = Random(63019)
    a,b = make_base([(1,2,3),(0,3,2),(0,1,3),(0,2,1)])
    faces = [list(range(j,j+3)) for j in range(0,len(a),3)]
    tests = smoothed = 0
    for spec in all_reversions(faces):
        if any(x == y for x,y,_ in spec):
            continue
        p,letters,_ = assemble(a,spec)
        smoothed += check(b,p,letters)
        tests += 1

    for q in range(3,30):
        a,plane_edges = make_base(prism(q))
        faces = [list(range(j,j+3)) for j in range(0,len(a),3)]
        for j in range(100):
            rng.shuffle(faces)
            spec = [(x,y,rng.randrange(3)) for x,y in zip(faces[::2],faces[1::2])]
            p,letters,_ = assemble(a,spec)
            if j % 2:
                edges = plane_edges
            else:
                shuffled = list(range(len(a)))
                rng.shuffle(shuffled)
                edges = [0]*len(a)
                for u,v in zip(shuffled[::2],shuffled[1::2]):
                    edges[u],edges[v] = v,u
            smoothed += check(edges,p,letters)
            tests += 1
    print(f"{tests} full registrations verified, {smoothed} neutral names smoothed")
