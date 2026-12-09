"""Trace source transfer beyond the buffered right endpoint."""
from verify_two_lane_connector import actual, exact, images, l, p, physical_edge, qv, r, replace_patch, rs, tri
def vv(i,s):return tri.tetrahedron(i).vertex(rs[i].index(s)).index()
s=p[1][-1]; w=p[2][2]
bs=bcol=None
for t,row in enumerate(rs):
    if {'B2',s,'event1.Q1'}<=set(row):
        bcol=vv(t,'B2'); scol=vv(t,s); break
num=actual(tri); q=qv; rcol=next(iter(images(r)))
edges={}
for i,nrow in enumerate(num):
    if {bcol,scol}<=set(nrow):
        e=physical_edge(tri,num,i,bcol,scol)
        edges[e.index()]=e
e,=[e for e in edges.values() if e.degree()==3]
patch=[em.simplex().index() for em in e.embeddings()]
up=next(num[t][rs[t].index('U+')] for t in patch if 'U+' in rs[t])
cycle={frozenset(num[em.simplex().index()][em.vertices()[j]] for j in (2,3)) for em in e.embeddings()}
assert cycle=={frozenset((up,q)),frozenset((up,rcol)),frozenset((q,rcol))}
# The Qr side occurs in two pillows but this star has just one copy.
def refit(tr,rows,inds,news,labels):
    nn=actual(tr); tr,_,repl=replace_patch(tr,nn,inds,news)
    rows=[row for i,row in enumerate(rows) if i not in inds]+[[labels[z] for z in row] for row in news]
    assert tr.isSphere()
    return tr,rows,repl
labels={q:'event1.Q1',rcol:r,bcol:'B2',up:'U+',scol:s}
tri,rs,rep=refit(tri,rs,patch,[[q,rcol,up,bcol],[q,rcol,up,scol]],labels)
i=rep[0]; f=rs[i].index('event1.Q1'); other=tri.tetrahedron(i).adjacentTetrahedron(f).index()
assert 'A' in rs[other]
num=actual(tri); q=num[i][0]; rcol=num[i][1];up=num[i][2];bcol=num[i][3]
a=vv(other,'A');labels={q:'event1.Q1',rcol:r,up:'U+',bcol:'B2',a:'A'}
tri,rs,rep=refit(tri,rs,[i,other],[[q,a,up,bcol],[q,a,bcol,rcol],[q,a,rcol,up]],labels)
i=rep[-1];f=rs[i].index('U+')
front=exact(rs,('A','U+',r,w))
assert physical_edge(tri,rs,i,'A',r)==physical_edge(tri,rs,front,'A',r)
faces=[tri.tetrahedron(j).triangle(rs[j].index('U+')) for j in (i,front)]
rail=physical_edge(tri,rs,i,'A',r)
ports=[]
for face in faces:
    n,=[n for n,em in enumerate(rail.embeddings()) if em.simplex().triangle(em.vertices()[3])==face]
    ports.append(n)
cut=tri.size();assert tri.zeroTwoMove(rail,*ports) and tri.isSphere()
ids={vv(j,z):z for j,z in ((i,'event1.Q1'),(i,'A'),(i,r),(front,w))}
rs.extend([[ids[tri.tetrahedron(k).vertex(j).index()] for j in range(4)] for k in range(cut,tri.size())])
num=actual(tri)
def images_of(label):
    return {nr[row.index(label)] for nr,row in zip(num,rs) if label in row}
qids=images_of('event1.Q0')
assert len(qids)==1 and images_of('event1.Q1')==qids
q,=qids
records=[]
for station in (r,w):
    true_site,=images_of(station)
    es={physical_edge(tri,num,t,q,true_site).index() for t,nr in enumerate(num) if {q,true_site}<=set(nr)}
    assert len(es)==1
    records.append(es.pop())
assert records[0]!=records[1]
def matched_edges(a,b,required,optional=()):
    return {physical_edge(tri,rs,t,a,b).index() for t,row in enumerate(rs)
            if {a,b,*required}<=set(row) and (not optional or any(z in row for z in optional))}
ear_page=matched_edges('A','C',[r])
assert len(ear_page)==1 and ear_page==matched_edges('A','C',['H'+w])
for pole,sheet in [('A','U+'),('C','U-')]:
    working=matched_edges(pole,r,[sheet],(w,l))
    assert len(working)==1 and working==matched_edges(pole,r,['A','C'])
    assert matched_edges(pole,w,['H'+w])==matched_edges(pole,w,[sheet])
old_ar=matched_edges('A',r,['H'+r])
assert len(old_ar)==1 and old_ar!=matched_edges('A',r,['A','C'])
edge=physical_edge(tri,rs,front,r,w)
cyclic_word=[rs[em.simplex().index()][em.vertices()[2]] for em in edge.embeddings()]
expected=['A','U+','B2','U-','C','D14','A','event1.Q1']
assert any(cyclic_word==seq[k:]+seq[:k] for seq in (expected,expected[::-1]) for k in range(len(seq)))
def opposite_face(t,labels):
    f,=[j for j,z in enumerate(rs[t]) if z not in labels]
    return tri.tetrahedron(t).triangle(f).index()
assert opposite_face(front,{'A',r,w})!=opposite_face(exact(rs,('A','D14',r,w)),{'A',r,w})
assert any({'event1.Q1',r,w}<=set(row) for row in rs)
assert tri.isSphere()
print(dict(tetrahedra=tri.size(),sphere=True,shared_Q=True,Qr_Qw_distinct=True,
           new_ACr_both_working_flanks=True,old_Hw_both_spokes=True,rw_link=cyclic_word))
