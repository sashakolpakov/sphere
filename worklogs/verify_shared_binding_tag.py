from verify_two_lane_outward_transfer import tri,rs,p,l,r,w,actual,physical_edge,exact,replace_patch
import regina as R

def ids(tri,rows,label):
    return {tri.tetrahedron(t).vertex(row.index(label)).index() for t,row in enumerate(rows) if label in row}

def femb(tri,rows,idx,endpoints,tip):
    a,b=endpoints
    e=physical_edge(tri,rows,idx,a,b)
    row=rows[idx];face=tri.tetrahedron(idx).triangle(next(j for j,z in enumerate(row) if z not in (a,b,tip)))
    port,=[k for k,em in enumerate(e.embeddings()) if em.simplex().triangle(em.vertices()[3])==face]
    return e,port

def pillow(tri,rows,idx,jdx,ab,goals):
    a,b=ab;x,y=goals
    e,i=femb(tri,rows,idx,ab,x);h,j=femb(tri,rows,jdx,ab,y)
    assert e==h
    cut=tri.size()
    assert tri.zeroTwoMove(e,i,j) and tri.isSphere()
    by_vertex={tri.tetrahedron(k).vertex(rows[k].index(z)).index():z for k,z in ((idx,a),(idx,b),(idx,x),(jdx,y))}
    rows.extend([[by_vertex[tri.tetrahedron(t).vertex(j).index()] for j in range(4)] for t in range(cut,tri.size())])
    return [cut,cut+1]

qn='event1.Q1'
i=next(i for i,row in enumerate(rs) if {qn,r,w}<=set(row))
j=exact(rs,('C','U-',r,w))
pillow(tri,rs,i,j,(r,w),(qn,'C'))
for unused in range(2):
    i=next(i for i,row in enumerate(rs) if set(row)=={qn,'C',r,w} and 'A' in rs[tri.tetrahedron(i).adjacentTetrahedron(row.index('C')).index()])
    j=tri.tetrahedron(i).adjacentTetrahedron(rs[i].index('C')).index()
    assert set(rs[j])=={qn,'A',r,w}
    num=actual(tri);coord={z:num[t][k] for t in (i,j) for k,z in enumerate(rs[t])}
    cells=[['A','C',qn,r],['A','C',qn,w],['A','C',r,w]]
    tri,_,_=replace_patch(tri,num,[i,j],[[coord[z] for z in row] for row in cells])
    rs=[row for t,row in enumerate(rs) if t not in (i,j)]+cells
    assert tri.isSphere()
def edge_choices(tri,rows,a,b):
    return {physical_edge(tri,rows,t,a,b).index():physical_edge(tri,rows,t,a,b) for t,row in enumerate(rows) if {a,b}<=set(row)}
def word(e):
    return [rs[em.simplex().index()][em.vertices()[2]] for em in e.embeddings()]
rw=edge_choices(tri,rs,r,w)
print('rw',[(e.degree(),word(e)) for e in rw.values()])
e,=[e for e in rw.values() if e.degree()==3]
sups=[em.simplex().index() for em in e.embeddings()]
d,={z for z in word(e) if z.startswith('D')}
num=actual(tri);coord={z:num[t][j] for t in sups for j,z in enumerate(rs[t])}
cells=[['A','C',d,z] for z in (r,w)]
tri,_,_=replace_patch(tri,num,sups,[[coord[z] for z in row] for row in cells]);rs=[row for t,row in enumerate(rs) if t not in sups]+cells
assert tri.isSphere()
print('QC',[(e.index(),e.degree(),word(e)) for e in edge_choices(tri,rs,qn,'C').values()])
print('AQ',[(e.index(),e.degree(),word(e),tri.hasCollapseEdge(e)) for e in edge_choices(tri,rs,qn,'A').values()])
s=p[1][-1];chosen=None
for ed in tri.edges():
    em=ed.embedding(0);t=em.simplex().index();ab={rs[t][em.vertices()[k]] for k in (0,1)}
    if ab!={'U+',s}:continue
    pp=list(ed.embeddings());z=[rs[em.simplex().index()][em.vertices()[2]] for em in pp]
    if 'A' in z and qn in z:chosen=(ed,z.index('A'),z.index(qn))
ed,i,j=chosen
old=tri.size();pre=actual(tri);oldq,=ids(tri,rs,qn)
oldaq_t=next(t for t,row in enumerate(rs) if {qn,'A'}<=set(row))
oldqc_t=next(t for t,row in enumerate(rs) if {qn,'C'}<=set(row))
pp=list(ed.embeddings())
it0,it1=pp[i].simplex().index(),pp[j].simplex().index();va,vq=pp[i].vertices()[2],pp[j].vertices()[2]
assert tri.zeroTwoMove(ed,i,j) and tri.isSphere()
apex={tri.tetrahedron(it0).vertex(va).index(),tri.tetrahedron(it1).vertex(vq).index()}
tet=tri.tetrahedron(old)
fresh,=[tet.edge(k) for k in range(6) if {tet.edge(k).vertex(h).index() for h in (0,1)}==apex]
assert fresh.degree()==2 and {em.simplex().index() for em in fresh.embeddings()}=={old,old+1}
assert tri.collapseEdge(fresh) and tri.isSphere() and tri.size()==old
aq=physical_edge(tri,rs,oldaq_t,qn,'A')
tag=physical_edge(tri,rs,oldqc_t,qn,'C');num=actual(tri)
assert aq.isLoop() and aq.degree()==7 and tag.degree()==4
qa,qc=(num[oldqc_t][rs[oldqc_t].index(x)] for x in (qn,'C'))
print('true endpoints',qa,qc,'old loop',aq.index(),word(aq),'tag',tag.index(),word(tag))
for em in aq.embeddings():
    t=em.simplex().index()
    print('loopflag',rs[t], [rs[t][em.vertices()[k]] for k in range(4)])
def edge_idxs(a,b,channels):
    return {(physical_edge(tri,rs,t,a,b).index(),num[t][rs[t].index(a)],num[t][rs[t].index(b)]) for t,row in enumerate(rs) if {a,b,*channels}<=set(row)}
for z in (r,w):
    for a,hub in (('A','U+'),('C','U-')):
        print('spokes',z,a,'Hsource',edge_idxs(a,z,['H'+z]),'active',edge_idxs(a,z,[hub,r,w]),'newarea',edge_idxs(a,z,['A','C']))
print('AC register',[edge_idxs('A','C',[s]) for s in ('H'+w,r,w)])
from collections import deque
oldcells={i for i,row in enumerate(pre) if oldq in row}
loops={em.simplex().index() for em in aq.embeddings()}
source={i for i in oldcells if any(z.startswith('event1.L') for z in rs[i])}
print('seed',[(i,rs[i]) for i in source])
prev={i:None for i in sorted(source)};que=deque(prev)
while que:
    t=que.popleft()
    if t in loops:break
    row=rs[t];slot=pre[t].index(oldq);tet=tri.tetrahedron(t)
    for f in range(4):
        if f==slot:continue
        shared=row[:f]+row[f+1:]
        # Every retained adjacency requires a historically retired direction.
        # The four global or current fine labels alone may recur.
        if not any(z in ('U+','U-','B0','B2',p[1][0],p[1][-1]) or z.startswith(('event1.Z','event1.L')) for z in shared):continue
        a=tet.adjacentTetrahedron(f).index()
        if a in oldcells and a not in prev:prev[a]=(t,f,shared);que.append(a)
assert t in loops
path=[]
while prev[t] is not None:
    src,facet,roles=prev[t];path.append((src,t,roles));t=src
print('old cap to loop',path[::-1])
print('exact ACr',[(i,rs[i],physical_edge(tri,rs,i,'A','C').index(),physical_edge(tri,rs,i,'A',r).index()) for i,ro in enumerate(rs) if {'A','C',r}<=set(ro) and l in ro])
