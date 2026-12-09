"""Trace both ends of one retained loop across the actual first spatial polarity."""
from verify_steered_guard_source import tri,rs,p,r,w,z,qn,other,walk,exact,physical_edge,R,actual
from binding_guard_charts import cutstage
from verify_open_pair_bridge import switch,occurrence,disk_inflate
from verify_stellar_marked_page_fold import marked_fold
from verify_forced_switch_port_order import actual
rim=p[0][:-1]+p[2][1:]
tri,rs,pieces=cutstage(tri,rs,rim,[other,r])
old='old'+qn
def info(label):
    num=actual(tri)
    eids={physical_edge(tri,rs,t,old,'A').index() for t,ro in enumerate(rs) if {'A',old}<=set(ro)}
    assert len(eids)==1
    e=tri.edge(next(iter(eids)))
    assert e.degree()==11 and e.isLoop()
    qset={t for t,ro in enumerate(rs) if any(v.startswith('cell') or v.startswith('face') for v in ro) and not any(v.startswith('new.') for v in ro)}|{em.simplex().index() for em in e.embeddings()}
    seen={em.simplex().index() for em in e.embeddings()};queue=list(seen);marks=set()
    while queue:
        t=queue.pop();tt=tri.tetrahedron(t);ro=rs[t]
        for a in ('A',old):
            if a in ro and 'C' in ro:marks.add(physical_edge(tri,rs,t,a,'C').index())
        for f in range(4):
            j=tt.adjacentTetrahedron(f).index()
            if j in qset and j not in seen:seen.add(j);queue.append(j)
    fresh={physical_edge(tri,rs,t,'A','C').index() for t,ro in enumerate(rs) if {'A','C'}<=set(ro) and any(v.startswith('new.') for v in ro)}
    assert len(fresh)==2 and len(marks & fresh)==1
def classify_link_ends(tri,rs,slot1,slot2):
    """Cut the true vertex link along the two edges of the actual switch."""
    t0,f0=slot1
    base=tri.tetrahedron(t0).vertex(rs[t0].index('A')).index()
    cuts={tri.tetrahedron(t).triangle(f).index() for t,f in (slot1,slot2)}
    assert len(cuts)==2
    remaining={(t,i) for t in range(tri.size()) for i in range(4)
               if tri.tetrahedron(t).vertex(i).index()==base}
    components=[]
    while remaining:
        start=remaining.pop()
        reached={start};queue=[start]
        while queue:
            t,corner=queue.pop();tet=tri.tetrahedron(t)
            for f in range(4):
                if f==corner or tet.triangle(f).index() in cuts:continue
                target=(tet.adjacentTetrahedron(f).index(),tet.adjacentGluing(f)[corner])
                if target in remaining:
                    reached.add(target);remaining.remove(target);queue.append(target)
        components.append(reached)
    assert len(components)==2
    anchor=next(t for t,row in enumerate(rs) if {'A',old}<=set(row))
    ends={(anchor,rs[anchor].index(name)) for name in ('A',old)}
    occupancy=[len(ends & part) for part in components]
    print('A link components',[(len(part),k) for part,k in zip(components,occupancy)])
    assert sorted(occupancy)==[0,2]

info('preswitch')
for pole,hub in (('A','U+'),('C','U-')):
    ap=occurrence(tri,rs,[pole,other,r],hub)
    t=exact(rs,['new.0',pole,other,r]);src=(t,rs[t].index('new.0'))
    if pole=='A':classify_link_ends(tri,rs,ap,src)
    switch(tri,rs,ap,src,pole,other)
    info('switched '+pole)
axis=disk_inflate(tri,rs,['B0',other,r,'B2'])
info('inflated')
t=exact(rs,['A','U+',*pieces[0][-2:]])
live=tri.tetrahedron(t).vertex(rs[t].index(other)).index()
tri,rs,fixture=marked_fold(tri,rs,axis,other,r,'B0','B2',live,prefix='regr.')
info('folded')
print('FULL',tri.size(),tri.isSphere())
