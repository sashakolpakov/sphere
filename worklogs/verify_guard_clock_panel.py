"""A bounded radial Q–T pillow and its two complementary panel switches."""
from verify_guard_side_binding_arch import prepare,fold_page,qn,r,w,p,R,actual,physical_edge,exact
import verify_forced_switch_port_order as m
from verify_open_pair_bridge import mate,face_sign
def run(a, t_ear):
    tri,rows,arms=prepare(a);tag='old'+qn
    qtname='clockQ';T='T-'
    t=exact(rows,('C','U-',p[0][2],r));edge=physical_edge(tri,rows,t,'C',r)
    ems=list(edge.embeddings());names=[rows[e.simplex().index()][e.vertices()[2]] for e in ems]
    qpos=9; ti=names.index(T)
    assert names[qpos] in (tag,'A')
    base_size=tri.size()
    ids=actual(tri)
    support={name:ids[t][rows[t].index(name)] for name in ('C',r)}
    support[qtname]=ids[ems[qpos].simplex().index()][ems[qpos].vertices()[2]]
    support[T]=ids[ems[ti].simplex().index()][ems[ti].vertices()[2]]
    assert tri.zeroTwoMove(edge,ti,qpos) and tri.isSphere()
    for j in (base_size,base_size+1):
        new=tri.tetrahedron(j)
        rows.append([next(z for z,s in support.items() if s==new.vertex(k).index()) for k in range(4)])
    print('INFLATED',a,base_size,rows[-2:],flush=True)
    base_switch=m.switch
    def plus_ear(tri,rows,first,second,po,x):
        if po!='C' or x!=p[0][2]:
            return base_switch(tri,rows,first,second,po,x)
        def cr(slot):return physical_edge(tri,rows,slot[0],'C',r).index()
        efirst,esecond=cr(first),cr(second)
        eartip = T if t_ear else qtname
        drop = qtname if eartip==T else T
        caps={cr((j,rows[j].index(drop))):(j,rows[j].index(drop)) for j in (base_size,base_size+1)}
        assert efirst!=esecond and set(caps)=={efirst,esecond}
        pairs=[(first,second,('C',r,x)),(caps[efirst],caps[esecond],('C',r,eartip))]
        # Use physical face coordinates, especially for the Q=A alias.
        slabs=[]
        for u,v,fname in pairs:
            bank=[]
            for slot in (u,v):
                one,two=slot,mate(tri,slot)
                frame=[rows[one[0]].index(z) for z in fname]+[one[1]]
                gl=tri.tetrahedron(one[0]).adjacentGluing(one[1])
                frames=[frame,[gl[k] for k in frame]]
                sign=face_sign(tri,rows,one,fname)
                bank.append({sign:(one,frames[0]),-sign:(two,frames[1])})
            slabs.append(bank)
        for u,v,_ in pairs:
            for i,f in (u,v):tri.tetrahedron(i).unjoin(f)
        assert tri.isBall()
        for src,dst in slabs:
            for sgn in (1,-1):
                (i,f),fr=src[sgn];(j,g),gr=dst[-sgn]
                M=dict(zip(fr,gr));tri.tetrahedron(i).join(f,tri.tetrahedron(j),R.Perm4(*(M[k] for k in range(4))))
        assert tri.isValid() and tri.isSphere()
    m.switch=plus_ear
    tri,rows=m.switch_at(tri,rows,arms,1,marked=True,guard_at_right=True)
    m.switch=base_switch
    def trace(stage):
        at=actual(tri)
        def site(x,terms):return {at[i][rr.index(x)] for i,rr in enumerate(rows) if {x,*terms}<=set(rr)}
        tags={physical_edge(tri,rows,i,T,qtname).index() for i,ro in enumerate(rows) if {T,qtname}<=set(ro)}
        edges=[i for i,rr in enumerate(rows) if {T,qtname}<=set(rr)]
        def ident(s):return {at[i][rows[i].index(s)] for i in edges}
        q,t=ident(qtname),ident(T)
        assert len(tags) == 1
        aq,={physical_edge(tri,rows,i,'A',tag).index() for i,rr in enumerate(rows) if {'A','C',w,tag}==set(rr)}
        around={em.simplex().index() for em in tri.edge(aq).embeddings()}
        near=[(i,f,j) for i in around for f in range(4) for j in [tri.tetrahedron(i).adjacentTetrahedron(f).index()] if j in edges]
        pending={physical_edge(tri,rows,i,qtname,T).index() for i in edges}
        oldedge=tri.edge(aq)
        aqends={oldedge.vertex(i).index() for i in (0,1)}
        oldt=site(T,[p[2][4]])|site(T,[p[2][6]])
        rsite={at[i][rows[i].index(r)] for i in edges if r in rows[i]}
        rrhist=site(r,['T+'])
        assert len(pending)==len(q)==len(t)==len(sites_w:=site(w,[tag]))==1
        if t_ear:
            assert near and q==aqends and t.isdisjoint(oldt)
            tiny,=t
            assert tri.vertex(tiny).degree()==2 and rsite.isdisjoint(rrhist)
        else:
            assert not near and q.isdisjoint(aqends) and t==oldt
            tiny,=q
            assert tri.vertex(tiny).degree()==2 and rsite==rrhist
        print(dict(stage=stage, ear='T' if t_ear else 'Q', cells=tri.size(),
                   AQ=aq, QT=sorted(pending), common_facet_count=len(near),
                   tagged_station=sites_w, tag_Q=q, tag_T=t, master_T=oldt,
                   tiny_degree=tri.vertex(tiny).degree(), new_r=rsite,
                   positive_archive_r=rrhist),flush=True)
    trace('first')
    tri,rows=m.switch_at(tri,rows,arms,3,marked=True,guard_at_right=True);trace('firsts')
    tri,rows,_=fold_page(tri,rows,arms,2,working_source=True);trace('opposite')
    assert tri.isSphere()
if __name__ == '__main__':
    for t_ear in (True,False):
        run(6,t_ear)
