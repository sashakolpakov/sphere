from verify_forced_switch_port_order import *
from verify_open_pair_bridge import sector_component
import regina as R
tri,rs,p=initial((6,7,8,9,10,11))
tri,rs=install_pages(tri,rs,p)
tri,rs=switch_at(tri,rs,p,1,marked=True)
l,r=p[0][-2],p[2][1]
q,x=p[1][0],p[1][-1]
b='B0'
# attach the other ear at the right flank
ear='event1.Q1';bb='B2'
qi=exact(rs,(ear,'U+',bb,x));gi=exact(rs,(bb,'U+',r,x))
rail=physical_edge(tri,rs,qi,bb,x)
ends=[]
for t in (qi,gi):
    face=tri.tetrahedron(t).triangle(rs[t].index('U+'))
    j,=[j for j,em in enumerate(rail.embeddings()) if em.simplex().triangle(em.vertices()[3])==face]
    ends.append(j)
n=tri.size();assert tri.zeroTwoMove(rail,*ends) and tri.isSphere()
def vv(i,s):return tri.tetrahedron(i).vertex(rs[i].index(s)).index()
tags={vv(i,z):z for i,z in ((qi,ear),(qi,x),(qi,bb),(gi,r))}
rs += [[tags[tri.tetrahedron(i).vertex(k).index()] for k in range(4)] for i in range(n,tri.size())]
# outer original guard l has a pristine stellar 6-cell H_l source page
h='H'+l
tets=[i for i,row in enumerate(rs) if h in row]
ds={z for i in tets for z in rs[i] if z.startswith('D')}
assert len(ds)==2 and len(tets)==6
tri,rs,_=replace_patch(tri,rs,tets,[[d,'A','C',l] for d in sorted(ds)])
# choose small 4-tet K side with B0 and U+ using true corner not next real arm.
real=exact(rs,('B0','U+',*p[0][-3:-1]))
big=vv(real,'U+')
frames=[i for i,row in enumerate(rs) if {l,r}<=set(row)]
dome=[i for i in frames if 'U+' in rs[i] and vv(i,'U+')!=big]
smallB=vv(next(i for i in dome if b in rs[i]),b)
dome+=[i for i in frames if 'U-' in rs[i] and b in rs[i] and vv(i,b)==smallB]
sm=vv(dome[-1],'U-')
dome+=[i for i in frames if 'U-' in rs[i] and 'C' in rs[i] and vv(i,'U-')==sm]
assert len(dome)==4
pent=[['A','U+',b],['A',b,'U-'],['A','U-','C']]
new=[['A','C',l,r]]+[row+[end] for end in (l,r) for row in pent]
num=actual(tri)
attrs={s:num[i][j] for i in dome for j,s in enumerate(rs[i])}
tri,_,patch=replace_patch(tri,num,dome,[[attrs[s] for s in row] for row in new])
rs=[row for i,row in enumerate(rs) if i not in dome]+new
private=(patch[0],rs[patch[0]].index(r))
oldidx=exact(rs,[sorted(ds)[0],'A','C',l])
old=(oldidx,rs[oldidx].index(sorted(ds)[0]))
assert physical_edge(tri,rs,oldidx,'A',l)==physical_edge(tri,rs,patch[0],'A',l)
assert physical_edge(tri,rs,oldidx,'C',l)==physical_edge(tri,rs,patch[0],'C',l)
assert physical_edge(tri,rs,oldidx,'A','C')!=physical_edge(tri,rs,patch[0],'A','C')
switch(tri,rs,old,private,'A',l)
assert physical_edge(tri,rs,oldidx,'A','C')==physical_edge(tri,rs,patch[0],'A','C')
real=exact(rs,('B0','U+',*p[0][-3:-1]))
live=vv(real,l)
big=vv(real,'U+')
num=actual(tri)
def images(label):
    return {co[row.index(label)] for co,row in zip(num,rs) if label in row}
qset=images('event1.Q0')
assert len(qset)==1 and qset==images('event1.Q1')
qv,=qset
def receipt_targets(label):
    return {co[row.index(label)] for co,row in zip(num,rs) if label in row and qv in co}
assert len(images(l))==2 and receipt_targets(l)==images(l)-{live}
assert len(images(r))==1 and receipt_targets(r)==images(r)
assert vv(patch[0],l)==live
live_rows=[i for i,row in enumerate(rs) if {l,r}<=set(row) and i not in patch]
assert len(live_rows)==4 and {vv(i,l) for i in live_rows}=={live}
fine_edges={physical_edge(tri,rs,i,l,r).index() for i in [patch[0],*live_rows]}
assert len(fine_edges)==1 and tri.isSphere()
print(dict(tetrahedra=tri.size(), sphere=tri.isSphere(), four_working_quadrants=len(live_rows),
           joined_AC=physical_edge(tri,rs,patch[0],'A','C').index(), distinct_l_daughters=len(images(l)),
           shared_Q=len(qset), active_r=len(receipt_targets(r)), five_sector_fine_edge=fine_edges.pop()))
