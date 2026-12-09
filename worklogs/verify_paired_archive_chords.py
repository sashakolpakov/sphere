"""Install two disjoint archive-pair pillows and recover complete old face maps."""
from verify_forced_switch_port_order import check as archive_fixture
from verify_open_pair_bridge import physical_edge


def signature(tri):
    return tuple(tuple((t.adjacentTetrahedron(f).index(),tuple(t.adjacentGluing(f)[k] for k in range(4)))
                       for f in range(4)) for t in tri.tetrahedra())


def check():
    tri,names,t,u,points,guards=archive_fixture([4,5,6,5,7,4,6,5,7,4,6,4],
                                              marked=True,archive_fixture=True)
    old=signature(tri)
    labels=[1,3,5,7,9]
    def cell(a,b,c):
        return next(i for i,r in enumerate(names) if {a,b,c}<=set(r))
    def page(i,a,b,c):
        f=next(f for f,z in enumerate(names[i]) if z not in (a,b,c))
        return tri.tetrahedron(i).triangle(f).index()
    def axis(i):return physical_edge(tri,names,i,t,u)
    def order(edge):
        result=[]
        for em in edge.embeddings():
            i=em.simplex().index();z=names[i][em.vertices()[2]]
            result.extend(k for k in labels if z==points[k])
        return result
    def cyclic(first,second):
        return len(first)==len(second) and any(first==r[j:]+r[:j] for r in (second,second[::-1]) for j in range(len(r)))
    base={k:cell(t,u,m) for k,m in points.items()}
    assert cyclic(order(axis(base[1])),labels)
    # 3 is deliberately not selected and belongs to the first cut-off arc.
    pairs=[(1,5),(7,9)]
    for left,right in pairs:
        a,b=points[left],points[right]; i,j=base[left],base[right]
        edge=axis(i);assert edge==axis(j)
        cuts=[]
        for c,k in ((a,i),(b,j)):
            face=page(k,t,u,c)
            w,=[n for n,e in enumerate(edge.embeddings()) if e.simplex().triangle(e.vertices()[3]).index()==face]
            cuts.append(w)
        nold=tri.size()
        assert tri.zeroTwoMove(edge,*cuts) and tri.isSphere()
        resolver={}
        for k in (i,j):
            for h,z in enumerate(names[k]):
                resolver[tri.tetrahedron(k).vertex(h).index()]=z
        for k in range(nold,tri.size()):
            tet=tri.tetrahedron(k)
            row=[resolver[tet.vertex(h).index()] for h in range(4)]
            assert set(row)=={t,u,a,b}
            names.append(row)
        assert physical_edge(tri,names,nold,a,b).degree()==2
        circles=[order(axis(k)) for k in (nold,nold+1)]
        if left==1:
            assert any(cyclic(seq,[1,3,5]) for seq in circles)
            assert any(cyclic(seq,[1,5,7,9]) for seq in circles)
        else:
            assert any(cyclic(seq,[7,9]) for seq in circles)
            assert any(cyclic(seq,[7,9,1,5]) for seq in circles)
    # Every original flag-to-guard edge still occurs in an untouched tetrahedron.
    for k,m in points.items():
        cells=[i for i,r in enumerate(names[:len(old)]) if {m,guards[k]}<=set(r)]
        assert cells and len({physical_edge(tri,names,i,m,guards[k]).index() for i in cells})==1
    new=tri.size()
    for a,b in reversed(pairs):
        center=tri.size()-1
        assert tri.move20(physical_edge(tri,names,center,points[a],points[b]))
        del names[-2:]
    assert tri.isSphere() and signature(tri)==old
    return dict(initial=len(old),paired=new,recovered=tri.size(),positions=labels,
                chords=pairs,full_face_table_recovered=True)


if __name__=='__main__':
    print(check())
