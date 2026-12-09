"""Restore an ordered word on the protected side of an outward data site."""
from pathlib import Path
from runpy import run_path
source=run_path(str(Path(__file__).with_name('verify_widened_pending_stock.py')),
                init_globals={'KEEP_REFILL_FRINGE': True})
for name in ('tri','rs','w','v','r','arms','rail','exact','physical_edge','edge_star','subdivide_face','replace_patch','actual','p'):
    globals()[name]=source[name]
t=source['extra'][0]
guards=('restore.p0','restore.b0','restore.p1','restore.b1')
original_size=tri.size()

def snapshot(tri,rows,low):
    q='oldevent1.Q1'
    working=exact(rows,('A','U+',low,w))
    old=next(i for i,row in enumerate(rows) if {'A','C',w,q}<=set(row))
    footprint=physical_edge(tri,rows,old,q,w)
    assert footprint==physical_edge(tri,rows,working,'A',w)
    for pole,hub in (('A','U+'),('C','U-')):
        directions={physical_edge(tri,rows,i,pole,w).index() for i,row in enumerate(rows) if {pole,'H'+w,w}<=set(row)}
        active=physical_edge(tri,rows,exact(rows,(pole,hub,low,w)),pole,w)
        assert directions=={active.index()}
    return footprint.index()

before=snapshot(tri,rs,t)
low=t
for z in guards:
    cell=exact(rs,('A','C',low,w))
    fine=physical_edge(tri,rs,cell,low,w)
    assert fine.degree()==5
    tri,rs=edge_star(tri,rs,fine,low,w,z)
    low=z
sites=(t,*guards,w)
for j,(a,b) in enumerate(zip(sites,sites[1:])):
    cell=exact(rs,('A','C',a,b));owner='Drestored.'+str(j)
    new=[[owner if k==f else z for k,z in enumerate(rs[cell])] for f in range(4)]
    tri,rs,_=replace_patch(tri,rs,[cell],new)
for j,z in enumerate(guards):
    i=exact(rs,('A','C',z,'Drestored.'+str(j)))
    tri,rs=subdivide_face(tri,rs,i,rs[i].index('Drestored.'+str(j)),'H'+z)
assert tri.size()==original_size+12*len(guards)+3
def sources(z):
    pages=[i for i,row in enumerate(rs) if 'H'+z in row]
    assert len(pages)==6
    for pole,hub in (('A','U+'),('C','U-')):
        rr={physical_edge(tri,rs,i,pole,z).index() for i,row in enumerate(rs) if {pole,hub,z}<=set(row)}
        gg={physical_edge(tri,rs,i,pole,z).index() for i in pages if {pole,z}<=set(rs[i])}
        assert len(rr)==1 and gg==rr
    rail,={physical_edge(tri,rs,i,'A','C').index() for i in pages if {'A','C'}<=set(rs[i])}
    return rail
assert len({sources(z) for z in (*guards,w)})==1
after=snapshot(tri,rs,guards[-1])
assert tri.isSphere()
print(dict(original=original_size,final=tri.size(),new_sites=guards,old_w=before,new_w=after,sphere=tri.isSphere()),flush=True)
