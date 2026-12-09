"""Group actual cap pairs into equal-interval polygons and corrected record fans."""
from collections import defaultdict, Counter
from itertools import groupby
from random import Random
from verify_sparse_join_pruning import check
from verify_doubled_fan_pair_merger import replace_patch


def cap_normal_form(g, values, order):
    n = len(values)
    tri, cells, _, keep = check(g,n,[[v] for v in values],order,True)
    initial_size = tri.size()
    rank = {r:i for i,r in enumerate(order)}
    baseline = {}
    for r in order:
        if r in {0,1,2}:
            continue
        active = sorted({0,1,2}|{v for v in order if rank[v]>=rank[r]})
        i = active.index(r)
        baseline[r] = (active[i-1],r,active[(i+1)%len(active)])

    # A block is indexed by its actual two old cells; the sentinel edge is
    # excluded from every run, so the column at index 0 is a right endpoint.
    blocks = {}
    first = defaultdict(list)
    for s,c in enumerate(cells):
        if sum(v>=g for v in c)!=1:
            continue
        u = c[3]-g
        p = tri.tetrahedron(s).adjacentTetrahedron(3).index()
        uprime = cells[p][3]-g
        if (u or n) >= (uprime or n):
            continue
        assert cells[p][:3]==c[:3]
        blocks[s] = (p,u,uprime,tuple(c[:3]))
        first[u,c[1]].append(s)
    assert all(len(xs)==1 for xs in first.values())

    # Union equal-column-interval blocks over the global baseline polygon.
    bare = {s for s,(_,u,v,abc) in blocks.items() if baseline[abc[1]]==abc}
    graph = {s:set() for s in bare}
    for s in bare:
        e,u,v,abc = blocks[s]
        for f in range(3):
            q = tri.tetrahedron(s).adjacentTetrahedron(f).index()
            if q not in bare or blocks[q][1:3]!=(u,v):
                continue
            alt = tri.tetrahedron(e).adjacentTetrahedron(f).index()
            assert alt==blocks[q][0]
            graph[s].add(q)
    patches=[]
    seen=set()
    for s in bare:
        if s in seen:
            continue
        group=[];queue=[s];seen.add(s)
        while queue:
            q=queue.pop();group.append(q)
            for r in graph[q]-seen:
                queue.append(r);seen.add(r)
        assert sum(len(graph[q]) for q in group)==2*(len(group)-1)
        patches.append(group)

    # On each forward-start bank keep only nonbaseline cap pairs.  A cap can
    # appear twice in a gap only if it is a last record; those were omitted.
    phases=[]
    assigned=set()
    for u in range(n):
        right,left=keep[u],keep[u-1]
        for step in (1,-1):
            for d in right^left:
                x=(d+step)%g
                records=[];high=rank[d]
                while x not in right|left:
                    if rank[x]>high:
                        records.append(x);high=rank[x]
                    x=(x+step)%g
                chain=[]
                for r,b in zip(records,records[1:]):
                    result=first.get((u,r),[])
                    item=None
                    if result and result[0] not in bare:
                        s=result[0]
                        p,_,remote,abc=blocks[s]
                        a,actual_b=(abc[0],abc[2]) if step==1 else (abc[2],abc[0])
                        assert actual_b==b and rank[a]<rank[r]<rank[b]
                        item=(a,remote)
                    chain.append((item,result[0] if item else None))
                for signature, part in groupby(chain,key=lambda el:el[0]):
                    if signature is None:
                        continue
                    mates=[q for _,q in part]
                    assert not (set(mates)&assigned)
                    assigned.update(mates)
                    phases.append(mates)
    exceptions=set(blocks)-bare-assigned

    # Perform the disjoint suspension-to-edge exchanges.  This verifies the
    # whole polygon: all expected old cells are found with their ordered row
    # and column occurrences, and every external facet map is copied.
    active=[]
    for group in patches+phases:
        _,u,v,_=blocks[group[0]]
        interior=set()
        boundary_count=Counter()
        for q in group:
            e,uq,vq,abc=blocks[q]
            assert (u,v)==(uq,vq)
            interior.update([(*abc,g+u),(*abc,g+v)])
            for j in range(3):
                boundary_count[tuple(sorted((abc[j],abc[(j+1)%3])))]+=1
        rim=defaultdict(list)
        for (a,b),cnt in boundary_count.items():
            assert cnt in (1,2)
            if cnt==1:
                rim[a].append(b);rim[b].append(a)
        assert len(rim)==len(group)+2 and all(len(nbs)==2 for nbs in rim.values())
        word=[min(rim)];x=rim[word[0]][0]
        while x!=word[0]:
            a,b=rim[x]
            nxt=b if a==word[-1] else a
            word.append(x);x=nxt
        assert set(word)==set(rim)
        removed=[i for i,c in enumerate(cells) if tuple(c) in interior]
        assert len(removed)==2*len(group)
        new=[[g+u,g+v,a,b] for a,b in zip(word,word[1:]+word[:1])]
        tri,cells,_=replace_patch(tri,cells,removed,new)
        active.append((g+u,g+v,word))
    assert tri.isSphere()
    assert tri.size()==initial_size+sum(2-len(group) for group in patches+phases)
    return tri,cells,active,dict(initial=initial_size,final=tri.size(),baseline_blocks=len(bare),
        baseline_patches=len(patches),modified_pairs=len(assigned),modified_fans=len(phases),
        exceptional_pairs=len(exceptions),mixed_sectors=sum(len(q[2]) for q in active))


if __name__=='__main__':
    g,t=39,22
    rng=Random(701)
    values=rng.sample(range(3,g),t)
    _,_,_,result=cap_normal_form(g,values,rng.sample(range(g),g))
    print(result)
