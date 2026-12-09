"""One sequential terminal working-tree collapse probe; no all-size claim."""
from verify_four_face_tree_restoration import fixture, EN


def probe(edges,n,selected):
    t,pending,binref,helpers,continuation=fixture(edges,n,selected,return_state=True)
    while pending:
        tet,a,b=pending.pop(0);axis=tet.edge(EN[a][b])
        print('TREE_EDGE',axis.degree(),t.hasCollapseEdge(axis))
        if not t.hasCollapseEdge(axis):return
        doomed={em.simplex().index() for em in axis.embeddings()}
        saved=[]
        for tet,a,b in pending:
            ed=tet.edge(EN[a][b])
            em=next(em for em in ed.embeddings() if em.simplex().index() not in doomed)
            saved.append((em.simplex(),em.vertices()[0],em.vertices()[1]))
        def surviving_vertex(ref):
            tet,j=ref;wanted=tet.vertex(j).index()
            return next(((q,k) for q in t.tetrahedra() if q.index() not in doomed
                         for k in range(4) if q.vertex(k).index()==wanted),None)
        binref=surviving_vertex(binref);assert binref is not None
        helpers={z:surviving_vertex(ref) for z,ref in helpers.items() if ref is not None}
        workref=surviving_vertex((tet,a)) or surviving_vertex((tet,b))
        assert workref is not None
        assert t.collapseEdge(axis) and t.isSphere()
        pending=saved
    bv=binref[0].vertex(binref[1]).index()
    wv=workref[0].vertex(workref[1]).index()
    cores=[e for e in t.edges() if {e.vertex(k).index() for k in (0,1)}=={bv,wv}]
    print('AFTER_TREE',t.size(),'R-W directions',[(ed.index(),ed.degree()) for ed in cores])
    for name,ref in helpers.items():
        if ref is None:
            print('HELPER_GONE',name);continue
        tv=ref[0].vertex(ref[1]).index()
        cand=[e for e in t.edges() if {e.vertex(k).index() for k in (0,1)}=={bv,tv}]
        print('HELPER_TO_BIN',name,[(e.degree(),t.hasCollapseEdge(e),t.has20(e)) for e in cand])


if __name__=='__main__':
    probe([('T0','T1'),('T1','T2'),('T2','T3')],5,[0,2,3])
    probe([('T0','W'),('W','T2'),('W','T4')],6,[0,2,4])
