"""Export each matching as an actual chord and guard the indexed red graph from blue collapse."""
from collections import Counter
import regina as R
from verify_private_pair_cores_in_cycle_join import matching_cores
from verify_doubled_fan_pair_merger import edge_inventory, labels_after_identifications, replace_patch


def chord_sphere(pairs, guard=True):
    tri,cells,roles=matching_cores(pairs)
    for d,a,b,e,x,y in roles:
        old=[k for k,c in enumerate(cells) if a in c and b in c]
        assert len(old)==4
        ring=[a,d,b,e]
        new=[[x,y,f,h] for f,h in zip(ring,ring[1:]+ring[:1])]
        tri,cells,where=replace_patch(tri,cells,old,new)
        js={tri.tetrahedron(k).edge(R.Edge3.edgeNumber[0][1]).index() for k in where}
        assert len(js)==1 and tri.edge(js.pop()).degree()==4
    assert tri.isSphere()
    if guard:
        M=len(pairs);targets=[(f'u{i}',f'u{(i+1)%(2*M)}') for i in range(2*M)]
        targets.extend((x,y) for d,a,b,e,x,y in roles)
        # Use nonadjacent matchings for this particular index dictionary.
        assert len({frozenset(t) for t in targets})==len(targets)
        for i,(x,y) in enumerate(targets):
            idx=next(z for z,c in enumerate(cells) if x in c and y in c)
            src=cells[idx];s=f'sock{i}'
            new=[[s]+[v for k,v in enumerate(src) if k!=f] for f in range(4)]
            tri,cells,_=replace_patch(tri,cells,[idx],new)
        assert tri.isSphere()
    return tri,cells,roles


def greedy(pairs):
    tri,cells,roles=chord_sphere(pairs)
    blue={n for row in roles for n in row[:4]}
    result=[]
    while True:
        options=[]
        for e in tri.edges():
            emb=e.embedding(0);c=cells[emb.tetrahedron().index()];perm=emb.vertices()
            a,b=c[perm[0]],c[perm[1]]
            if a in blue and b in blue and a!=b and tri.hasCollapseEdge(e):
                options.append((e.degree(),a,b,e.index()))
        if not options:break
        deg,a,b,k=max(options)
        for i,t in enumerate(tri.tetrahedra()):t.setDescription(str(i))
        assert tri.collapseEdge(tri.edge(k))
        cells=[[b if v==a else v for v in cells[int(t.description())]] for t in tri.tetrahedra()]
        result.append(deg)
    assert tri.isSphere()
    named,_=labels_after_identifications(tri,cells)
    targets=[(f'u{i}',f'u{(i+1)%(2*len(pairs))}') for i in range(2*len(pairs))]
    targets.extend((x,y) for d,a,b,e,x,y in roles)
    for i,(x,y) in enumerate(targets):
        s=f'sock{i}'
        protected=[j for j,c in enumerate(cells) if s in c and x in c and y in c]
        assert len(protected)==2
        pe={tri.tetrahedron(j).edge(R.Edge3.edgeNumber[cells[j].index(x)][cells[j].index(y)]).index() for j in protected}
        assert len(pe)==1
    return dict(terminal_size=tri.size(),degrees=result,
                distinct_blue=len({v for c in cells for v in c if v in blue}))


if __name__=='__main__':
    print(greedy([(0,5),(1,7),(2,4),(3,6)]))
