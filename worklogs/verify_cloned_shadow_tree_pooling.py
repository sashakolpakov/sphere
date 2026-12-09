"""Audit clone-then-collapse pooling on a fixed path over two bins."""
from verify_stellar_router_pooling import State,v,e,edge_faces,EN
from verify_local_archive_export import old_merge


def triangle(t,ids):
    for face in t.triangles():
        if sorted(face.vertex(j).index() for j in range(3))!=sorted(ids):continue
        em=face.embedding(0);tet=em.simplex();f=em.face()
        cs=[next(j for j in range(4) if j!=f and tet.vertex(j).index()==x) for x in ids]
        return tet.index(),cs
    raise AssertionError(('missing actual triangle',ids))


def collapse(s,key):
    axis=e(s.t,s.er[key]);assert s.t.hasCollapseEdge(axis),(key,axis.degree())
    ends={axis.vertex(j).index() for j in (0,1)}
    doomed={em.simplex().index() for em in axis.embeddings()}
    def vertex(ref):
        target=v(s.t,ref);allowed=ends if target in ends else {target}
        return next((tet,j) for tet in s.t.tetrahedra() if tet.index() not in doomed
                    for j in range(4) if tet.vertex(j).index() in allowed)
    vr={z:vertex(ref) for z,ref in s.vr.items()}
    er={}
    for z,ref in s.er.items():
        if z==key:continue
        ed=e(s.t,ref)
        em=next(em for em in ed.embeddings() if em.simplex().index() not in doomed)
        er[z]=em.simplex(),em.vertices()[0],em.vertices()[1]
    assert s.t.collapseEdge(axis)
    s.vr={z:(tet.index(),j) for z,(tet,j) in vr.items()}
    s.er={z:(tet.index(),a,b) for z,(tet,a,b) in er.items()}
    assert s.t.isSphere()


def run_bin(s,tree,selected,b,*,collapse_archives=False):
    nodes=sorted({x for edge in tree for x in edge})
    oldlink=s.t.vertex(v(s.t,s.vr['A'])).buildLink().isoSig()
    s.er={}
    for j,(x,y) in enumerate(tree):
        i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in ('A',x,y)])
        s.er[f'tree{j}']=i,cs[1],cs[2]
    traffic=0
    for x in nodes:
        aid,xid=v(s.t,s.vr['A']),v(s.t,s.vr[x])
        matches=[ed for ed in s.t.edges() if {ed.vertex(j).index() for j in (0,1)}=={aid,xid}]
        assert len(matches)==1
        em=matches[0].embedding(0);s.er['clone']=em.simplex().index(),em.vertices()[0],em.vertices()[1]
        degree,surplus=s.star('clone','A',f'new{b}_{x}');traffic+=degree
        del s.er['clone']
    for j in range(len(tree)):
        axis=e(s.t,s.er[f'tree{j}'])
        print('SHADOW',b,j,axis.degree(),s.t.hasCollapseEdge(axis))
        collapse(s,f'tree{j}')
    rkey=nodes[0]
    assert len({v(s.t,s.vr[x]) for x in nodes})==1
    s.vr[f'bin{b}']=s.vr[rkey]
    for source in selected:
        live=f'new{b}_T{source}'
        i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in (live,rkey,f'X{source}')])
        if collapse_archives:
            s.er['archive']=(i,cs[1],cs[2])
            axis=e(s.t,s.er['archive'])
            print('ARCHIVE_COLLAPSE',b,source,axis.degree(),s.t.hasCollapseEdge(axis))
            collapse(s,'archive')
        else:
            old_merge(s.t,s.t.tetrahedron(i),cs)
    for x in nodes:s.vr[x]=s.vr[f'new{b}_{x}']
    assert s.t.vertex(v(s.t,s.vr['A'])).buildLink().isoSig()==oldlink
    assert all(v(s.t,s.vr[f'X{i}'])==v(s.t,s.vr[f'bin{b}']) for i in selected)
    assert s.t.isSphere()
    print('BIN_DONE',b,'traffic',traffic,'size',s.t.size())
    for old in range(b+1):
        rid=v(s.t,s.vr[f'bin{old}'])
        contacts=[]
        for x in nodes:
            xid=v(s.t,s.vr[x])
            contacts.append((x,sum({ed.vertex(j).index() for j in (0,1)}=={rid,xid} for ed in s.t.edges())))
        print('BIN_WORKING_CONTACTS',old,contacts)
    if b:
        a,c=[v(s.t,s.vr[f'bin{i}']) for i in (b-1,b)]
        print('INTERBIN_CORES',sum({ed.vertex(j).index() for j in (0,1)}=={a,c} for ed in s.t.edges()))


if __name__=='__main__':
    s=State(5);tree=[('T0','T1'),('T1','T2'),('T2','T3')]
    run_bin(s,tree,[0,2],0)
    run_bin(s,tree,[1,3],1)
