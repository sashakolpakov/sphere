from runpy import run_path
s=run_path('worklogs/verify_dual_register_birth.py',init_globals={'FAN_AT_SPENT_POLE':True})
globals().update({k:s[k] for k in ('p','l','r','w','qn','left_split','right_split','actual','exact','physical_edge','replace_patch','switch','R','base','base_rows','add_guard_pair','subdivide_face','edge_star')})
tri=R.Triangulation3(base);rs=[ro[:] for ro in base_rows]
def eid(i,a,b):return physical_edge(tri,rs,i,a,b).index()
def slot(i,z):return (i,rs[i].index(z))
h0=exact(rs,('A','C','D14','H'+w));h1=exact(rs,('A','C','D14',w))
for pole in ('A','C'):assert eid(h0,pole,'D14')==eid(h1,pole,'D14')
switch(tri,rs,slot(h0,'H'+w),slot(h1,w),'A','D14')
front=exact(rs,('A','U+',r,w));fine=physical_edge(tri,rs,front,r,w)
native,=[z.simplex().index() for z in fine.embeddings() if set(rs[z.simplex().index()])=={'A','C',r,w}]
gac,wac=eid(h0,'A','C'),eid(native,'A','C')
def qport(rail):return next(i for i,row in enumerate(rs) if set(row)=={'A','C',qn,r} and eid(i,'A','C')==rail)
t0,t1=qport(gac),qport(wac)
for pole in ('A','C'):assert eid(t0,pole,qn)==eid(t1,pole,qn)
dt=actual(tri);assert dt[t0][rs[t0].index('A')]!=dt[t0][rs[t0].index(qn)]
switch(tri,rs,slot(t0,r),slot(t1,r),'A',qn)
assert tri.isSphere() and eid(native,'A','C')==eid(h0,'A','C')
loopbcell=exact(rs,('A',qn,'U+','B2'))
site=next(i for i,row in enumerate(rs) if {'A',qn,w}<=set(row))
n=actual(tri);qw=n[site][rs[site].index(qn)]
csite=exact(rs,('C','U-',r,w));cw=physical_edge(tri,rs,csite,'C',w)
emb=list(cw.embeddings());tips=[e.simplex().vertex(e.vertices()[2]).index() for e in emb]
av=n[front][rs[front].index('A')]
print('PREJOIN',tri.size(),gac,wac,'qwork',qw,'A',av,'tips',tips,flush=True)
iq=tips.index(qw);valid=[]
for ia in [j for j,v in enumerate(tips) if v==av]:
    T=R.Triangulation3(tri);N=T.size();assert T.zeroTwoMove(T.edge(cw.index()),ia,iq)
    qend=T.tetrahedron(emb[iq].simplex().index()).vertex(emb[iq].vertices()[2]).index()
    aend=T.tetrahedron(emb[ia].simplex().index()).vertex(emb[ia].vertices()[2]).index()
    tet=T.tetrahedron(N);core,=[tet.edge(k) for k in range(6) if {tet.edge(k).vertex(h).index() for h in (0,1)}=={qend,aend}]
    if not T.hasCollapseEdge(core):continue
    assert T.collapseEdge(core) and T.isSphere()
    def pe(i,a,b):return physical_edge(T,rs,i,a,b)
    eb,ew=pe(loopbcell,'A',qn),pe(site,'A',qn)
    print('VALID',ia,'Eb,Ew',eb.index(),ew.index(),'Cr',pe(t0,'C',r).index(),pe(t1,'C',r).index(),'foot',pe(site,qn,w).index(),pe(front,'A',w).index(),flush=True)
    assert eb!=ew and pe(t0,'C',r)==pe(t1,'C',r)
    print('Q r tets',[(i,pe(i,'A',qn).index(),pe(i,'C',r).index(),pe(i,'A',r).index()) for i,row in enumerate(rs) if set(row)=={'A','C',qn,r}],flush=True)
    assert pe(site,qn,w)==pe(front,'A',w)
    valid.append(T)
assert valid
tri=valid[0]
for T in valid:
    def edge(i,a,b):return physical_edge(T,rs,i,a,b)
    eb=edge(loopbcell,'A',qn);ew=edge(site,'A',qn)
    rsites=[i for i,row in enumerate(rs) if set(row)=={'A','C',qn,r}]
    wsites=[i for i,row in enumerate(rs) if set(row)=={'A','C',qn,w}]
    assert len(rsites)==len(wsites)==2
    assert all(edge(i,'A',qn)==eb for i in rsites)
    assert all(edge(i,'A',qn)==ew for i in wsites)
    assert len({edge(i,'C',r).index() for i in rsites})==1
    assert edge(native,'A','C')==edge(h0,'A','C')
    assert edge(site,qn,w)==edge(front,'A',w)
    print(dict(cells=T.size(),global_AC=edge(native,'A','C').index(),En_b=eb.index(),
               En_w=ew.index(),Cr=edge(rsites[0],'C',r).index(),r_tets=rsites,w_tets=wsites),flush=True)
