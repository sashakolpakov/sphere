"""Retain a B-large/B-small record through the next temporal sheets."""
from verify_forced_switch_port_order import initial,install_pages,switch_at,actual,physical_edge,exact
from verify_doubled_fan_pair_merger import join_named
from verify_inherited_guard_cleanup import template
import binding_guard_charts as charts
import regina as R

def mark(tri,rows,p,broken=None):
    l,r=(p[0][-2],p[2][1]) if broken is None else broken
    left=exact(rows,('A','U+',*p[0][-3:-1]))
    n=actual(tri);big=n[left][rows[left].index('U+')]
    cells=[i for i,ro in enumerate(rows) if {l,r,'U+'}<=set(ro) and any(x.startswith('B') for x in ro)]
    poles={}
    for i in cells:
        row=rows[i];b,=[s for s in row if s.startswith('B')]
        poles['land.work' if n[i][row.index('U+')]==big else 'land.spent']=n[i][row.index(b)]
    assert len(set(poles.values()))==2
    i=cells[0];e=physical_edge(tri,rows,i,l,r);ports=[]
    for v in poles.values():
        j,=[k for k,em in enumerate(e.embeddings()) if em.simplex().vertex(em.vertices()[2]).index()==v];ports.append(j)
    poles.update({x:n[i][rows[i].index(x)] for x in (l,r)})
    count=tri.size();assert tri.zeroTwoMove(e,*ports) and tri.isSphere()
    for i in (count,count+1):rows.append([next(s for s,v in poles.items() if v==tri.tetrahedron(i).vertex(j).index()) for j in range(4)])
    return l,r

def trace(tri,rows,lr):
    n=actual(tri);cells=[i for i,ro in enumerate(rows) if {'land.work','land.spent'}<=set(ro)]
    e,={physical_edge(tri,rows,i,'land.work','land.spent').index() for i in cells}
    assert tri.edge(e).degree()==2 and len({physical_edge(tri,rows,i,*lr).index() for i in cells})==2
    work,={n[i][rows[i].index('land.work')] for i in cells}
    master={n[i][ro.index('B')] for i,ro in enumerate(rows) if {'B','oldU+'}<=set(ro)}
    print(dict(cells=tri.size(),record=e,work=work,master=master),flush=True)
    qname='oldevent1.Q0' if master else 'event1.Q0'
    q,={num[ro.index(qname)] for num,ro in zip(n,rows) if qname in ro}
    spent,={n[i][rows[i].index('land.spent')] for i in cells}
    witness,=[ed for ed in tri.edges() if {ed.vertex(j).index() for j in (0,1)}=={q,spent}]
    assert witness!=tri.edge(e)
    return work,master

def two_lip_graft(tri,vals,removed,block,newvals,oldflags,newflags):
    keep={i:j for j,i in enumerate(i for i in range(tri.size()) if i not in removed)}
    out=R.Triangulation3()
    for i in keep:out.newTetrahedron()
    off=out.size();out.insertTriangulation(block)
    coords=[vals[i] for i in keep]+newvals;outer={}
    for i,j in keep.items():
        tet=tri.tetrahedron(i)
        for f in range(4):
            k=tet.adjacentTetrahedron(f).index();perm=tet.adjacentGluing(f)
            if k in keep:
                if out.tetrahedron(j).adjacentTetrahedron(f) is None:
                    out.tetrahedron(j).join(f,out.tetrahedron(keep[k]),perm)
            else:
                key=(frozenset(vals[i][:f]+vals[i][f+1:]),oldflags.get((k,perm[f])))
                assert key not in outer
                outer[key]=(j,f)
    for i,row in enumerate(newvals):
        for f in range(4):
            if block.tetrahedron(i).adjacentTetrahedron(f) is None:
                key=(frozenset(row[:f]+row[f+1:]),newflags.get((i,f)))
                if key[1] is None:
                    join_named(out,coords,(off+i,f),outer.pop(key))
                else:
                    previous,=[k for k in outer if k[1]==key[1]]
                    a,b=key[0]-previous[0],previous[0]-key[0]
                    assert len(a)==len(b)<=1
                    join_named(out,coords,(off+i,f),outer.pop(previous),dict(zip(a,b)))
    assert not outer and out.isSphere()
    return out,coords,keep

def graft_backing_pocket(tri,rows,rim,cuts,broken,even):
    """Replace the temporal sheets while preserving the two lips of the given backing edge."""
    l,r=broken
    oldflags={};newflags={};n=actual(tri)
    for side,ext in (('+','A'),('-','C')):
        t=exact(rows,(ext,'U'+side,*rim[:2]));big=n[t][rows[t].index('U'+side)]
        i,=[i for i,ro in enumerate(rows) if {l,r,'U'+side}<=set(ro) and
            any(s.startswith('B') for s in ro) and n[i][ro.index('U'+side)]==big]
        oldflags[i,rows[i].index('U'+side)]=side
    def opened_template(arms):
        index,=[i for i,arm in enumerate(arms) if (l,r) in list(zip(arm,arm[1:]))]
        assert (index%2==0)==even
        b='B'+str(index) if even else 'B'
        hub='U' if even else 'V'
        block,names=template(arms)
        for side in ('+','-'):
            i=exact(names,(b,hub+side,l,r));newflags[i,names[i].index(hub+side)]=side
        a,b=list(newflags)
        assert block.tetrahedron(a[0]).adjacentTetrahedron(a[1]).index()==b[0]
        block.tetrahedron(a[0]).unjoin(a[1])
        return block,names
    def graft(tri,coords,removed,block,newvals):
        return two_lip_graft(tri,coords,removed,block,newvals,oldflags,newflags)
    oldtemplate,oldgraft=charts.template,charts.graft
    try:
        charts.template,charts.graft=opened_template,graft
        tri,rows,arms=charts.cutstage(tri,rows,rim,cuts)
    finally:
        charts.template,charts.graft=oldtemplate,oldgraft
    return tri,rows,arms

def build(*, even=False):
    tri,rows,p=initial((6,7,8,9,10,11));tri,rows=install_pages(tri,rows,p)
    tri,rows=switch_at(tri,rows,p,1,marked=True);l,r=mark(tri,rows,p)
    trace(tri,rows,(l,r))
    rim=p[0][:-1]+p[2][1:]
    cuts=[p[0][2],p[0][4] if even else r,p[2][4],p[2][6]]
    tri,rows,arms=graft_backing_pocket(tri,rows,rim,cuts,(l,r),even)
    actual_work,master=trace(tri,rows,(l,r));assert ({actual_work}!=master)==even
    return tri,rows,p,arms,(l,r)



def opposite_shield(tri,rows,arms,k):
    from verify_buffered_ear_front import add_front
    n=actual(tri);poles=['A','V+','B','V-','C']
    lhs,rhs=arms[k-1][-3:-1],arms[k+1][1:3]
    def ref(a,b,seg):
        i=exact(rows,[a,b,*seg]);return {s:n[i][j] for j,s in enumerate(rows[i])}
    pts={**ref('A','V+',lhs),**ref('B','V+',lhs),**ref('C','V-',lhs),**ref('A','V+',rhs)}
    ll,rr=lhs[1],rhs[0]
    strips=add_front(tri,n,[pts[x] for x in poles],(pts[ll],pts[rr]),(pts[lhs[0]],pts[rhs[1]]),-1,[[]],return_cells=True)
    for strip in strips:
        for j,i in enumerate(strip):
            assert i==len(rows);rows.append([*poles[j:j+2],ll,rr])
    return (ll,rr),strips

def spatial_followup():
    tri,rows,p,arms,broken=build()
    for k in (1,3):
        tri,rows=switch_at(tri,rows,arms,k,marked=True)
        work,master=trace(tri,rows,broken);assert {work}==master
    from verify_refined_opposite_page import fold_page
    from verify_buffered_ear_front import add_front
    tri,rows,_=fold_page(tri,rows,arms,2,working_source=True)
    work,master=trace(tri,rows,broken);assert {work}==master
    (ll,rr),strips=opposite_shield(tri,rows,arms,2)
    work,master=trace(tri,rows,broken)
    assert tri.size()==934 and tri.isSphere() and work not in master
    return tri,rows,arms,(ll,rr),strips,work,master


def restore_cohort():
    tri,rows,arms,ends,strips,previous_work,master=spatial_followup()
    l,r=ends;n=actual(tri);a,b=strips[0][1],strips[1][1]
    work=n[a][rows[a].index('B')];spent=n[b][rows[b].index('B')]
    assert spent==previous_work and work in master
    edge=physical_edge(tri,rows,a,l,r)
    assert edge==physical_edge(tri,rows,b,l,r)
    ports=[]
    for v in (work,spent):
        k,=[j for j,em in enumerate(edge.embeddings()) if em.simplex().vertex(em.vertices()[2]).index()==v]
        ports.append(k)
    labels={work:'relay.work',spent:'relay.spent',n[a][rows[a].index(l)]:l,n[a][rows[a].index(r)]:r}
    before=tri.size();assert tri.zeroTwoMove(edge,*ports) and tri.isSphere()
    for i in range(before,tri.size()):
        rows.append([labels[tri.tetrahedron(i).vertex(j).index()] for j in range(4)])
    n=actual(tri)
    def verts(tag):
        return {num[ro.index(tag)] for num,ro in zip(n,rows) if tag in ro}
    assert verts('land.work')==verts('relay.spent')
    old,={physical_edge(tri,rows,i,'land.work','land.spent').index() for i,row in enumerate(rows) if 'land.work' in row}
    new=physical_edge(tri,rows,before,'relay.work','relay.spent')
    assert tri.edge(old).degree()==new.degree()==2
    full={num[ro.index('B')] for num,ro in zip(n,rows) if {'B','oldU+'}<=set(ro)}
    assert full==verts('relay.work') and len(full)==1
    assert len(verts('relay.work')|verts('land.work')|verts('land.spent'))==3
    print(dict(cells=tri.size(),restored_two_edge_chain=True,
               old_edge=old,new_edge=new.index(),master=full),flush=True)
    return tri,rows,arms,ends

if __name__=='__main__': restore_cohort()
