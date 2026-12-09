"""Verify physical common arcs, actual cap endpoints and reference cycles under row pruning."""
from collections import defaultdict
from itertools import groupby
from random import Random
from verify_doubled_fan_pair_merger import from_cells, labels_after_identifications, replace_patch


def check(g,t,chosen,order,return_state=False):
    U=lambda i:g+i%t
    cells=[[a,(a+1)%g,U(i),U(i+1)] for i in range(t) for a in range(g)]
    tri=from_cells(cells); assert tri.isSphere()
    keep=[{0,1,2}|set(chosen[i])|set(chosen[(i+1)%t]) for i in range(t)]
    keep[0].update(range(g))
    lists=[list(range(g)) for _ in range(t)]
    def arcs(i):
        seq=lists[i]; return list(zip(seq,seq[1:]+seq[:1]))
    def check_native():
        work={frozenset(row):i for i,row in enumerate(cells) if sum(x>=g for x in row)==2}
        assert len(work)==sum(map(len,lists))
        for i in range(t):
            left=set(arcs((i-1)%t)); right=set(arcs(i))
            for a,b in left&right:
                q=work[frozenset([a,b,U(i-1),U(i)])]
                n=work[frozenset([a,b,U(i),U(i+1)])]
                assert tri.tetrahedron(q).adjacentTetrahedron(cells[q].index(U(i-1))).index()==n
            for j,a in enumerate(lists[i]):
                prev=lists[i][j-1]; nex=lists[i][(j+1)%len(lists[i])]
                q=work[frozenset([prev,a,U(i),U(i+1)])]
                n=work[frozenset([a,nex,U(i),U(i+1)])]
                assert tri.tetrahedron(q).adjacentTetrahedron(cells[q].index(prev)).index()==n
        return work
    cap_count=0; by_causes=0
    for row in order:
        before=check_native(); roles=[]
        for i,seq in enumerate(lists):
            j=seq.index(row)
            roles.append(None if row in keep[i] else (seq[j-1],seq[(j+1)%len(seq)]))
        for i in range(t):
            l,r=roles[i-1],roles[i]
            if l!=r: by_causes+=(l is not None)+(r is not None)
        for flank,run in groupby(range(t),key=lambda i:roles[i]):
            if flank is None:continue
            a,b=flank; chunks=list(run); cols=[U(i) for i in chunks]+[U(chunks[-1]+1)]
            old={frozenset([n,row,u,v]) for n in (a,b) for u,v in zip(cols,cols[1:])}
            remove=[i for i,cell in enumerate(cells) if frozenset(cell) in old]
            assert len(remove)==2*len(chunks)
            added=[[a,b,u,v] for u,v in zip(cols,cols[1:])] + [[a,row,b,cols[0]],[a,row,b,cols[-1]]]
            cap_count+=2
            tri,cells,_=replace_patch(tri,cells,remove,added)
            for i in chunks:lists[i].remove(row)
        assert cap_count==by_causes and tri.isSphere()
    check_native()
    _,named=labels_after_identifications(tri,cells)
    assert len(named)==len(set(named.values()))==g+t
    for i,sites in enumerate(chosen):
        for a in sites:
            assert a in lists[i-1] and a in lists[i]
            assert any(a in c and U(i) in c for c in cells)
    assert set(lists[0])==set(range(g)) and all({0,1,2}<=set(s) for s in lists)
    assert tri.size()==sum(map(len,keep))+cap_count
    if return_state:
        return tri,cells,lists,keep
    return dict(rows=g,columns=t,initial=g*t,working=sum(map(len,keep)),caps=cap_count,final=tri.size())

if __name__=='__main__':
    for g,t,k in ((17,13,1),(29,11,2)):
        rng=Random(20261208+g); chosen=[rng.sample(range(g),k) for _ in range(t)]
        order=rng.sample(range(g),g)
        print(check(g,t,chosen,order))
