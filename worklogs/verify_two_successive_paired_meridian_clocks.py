"""Run, close, and trace two successive paired meridian arrangements in one true sphere."""

from verify_paired_hole_closed_meridian_exchange import edge_ref,refill_closed,cap_exterior,exterior_rows
from verify_folded_rear_meridian_seam import triangulation
from verify_sparse_fan_towers import sparse_tower
from verify_short_middle_meridian_pillow import short_middle
from verify_local_meridian_fan_edits import R,join
from itertools import pairwise
N=64
PAIRS=[(1,20),(8,14),(24,43),(31,37)]
CUFFS=[(*range(2,8),*range(15,20)),tuple(range(9,14)),(*range(25,31),*range(38,43)),tuple(range(32,37))]
def initial(h,*,second_height=None,spare_pairs=(),spare_cuffs=()):
 if second_height is None:second_height=h-1
 assert 1<=second_height<h
 assert len(spare_pairs)==len(spare_cuffs)
 pairs=[*PAIRS,*spare_pairs]
 pole=[('pole',j) for j in range(h+1)];cells=sparse_tower([h]*N,pole)
 sweeps={x for pair in pairs for x in pair}
 for a in range(N):
  b=(a+1)%N
  cells.append(['mount',pole[-1],a,b])
  if a in sweeps:
   s='sweep',a
   cells.extend((['mount',s,a,b],['mount',s,a,'bottom'],['mount',s,b,'bottom']))
  else:cells.append(['mount',a,b,'bottom'])
 tri,ports=triangulation(cells)
 for n,c in enumerate(cells):
  a=next((v for v in c if isinstance(v,int) and (v+1)%N in c),None)
  te=tri.tetrahedron(n)
  sv=[v for v in c if isinstance(v,tuple) and v[0]=='sweep']
  if sv:
   u=next(k for k in (sv[0][1],sv[0][1]+1) if k in c)
   te.setDescription('lowerclock '+' '.join(map(str,(sv[0][1],c.index(sv[0]),c.index(u)))))
  if a is None:continue
  b=(a+1)%N
  if 'mount' in c and pole[-1] in c:
   roles=[c.index(k) for k in (pole[-1],a,b,'mount')]
   te.setDescription('material '+' '.join(map(str,(a,*roles))))
  if pole[0] in c:te.setDescription(f'front {a} {c.index(pole[0])}')
  elif isinstance(c[0],tuple) and c[0][0]=='pole':
   level=c[0][1]
   te.setDescription('deep '+' '.join(map(str,(level,a,c.index(pole[level]),c.index(pole[level+1]),c.index(a),c.index(b)))))
 banks=[]
 for a,b in pairs:
  l=ports[frozenset((a,a+1,('sweep',a)))];rr=ports[frozenset((b,b+1,('sweep',b)))]
  labs=[b+1 if k==a else b if k==a+1 else ('sweep',b) if k==('sweep',a) else k for k in l[1]]
  join((l[0],labs,l[2]),rr);banks.append((l[0],l[1].index(a),l[1].index(a+1)))
 assert tri.recogniseHandlebody()==len(pairs)
 roots=[]
 for i,height in ((0,h),(2,second_height)):
  top=short_middle(tri,edge_ref(banks[i]),height+1,genus=len(pairs))
  em=next(em for em in top.embeddings() if not em.tetrahedron().description())
  rr=em.vertices();em.tetrahedron().setDescription(f'new-root {i} {rr[0]} {rr[1]}')
  roots.append((em.tetrahedron(),rr[0],rr[1]))
 return cap_exterior(tri,edge_ref(roots[0]),[*CUFFS,*spare_cuffs])[0]
def roots(tri):
 result={}
 for te in tri.tetrahedra():
  ss=te.description().split()
  if 'new-root' not in ss or 'on' in ss:continue
  j=ss.index('new-root');idx,a,b=map(int,ss[j+1:])
  result[idx]=edge_ref((te,a,b))
 return result
def profile(tri,j,h):
 outer=exterior_rows(tri)[j];te,fc,xc=outer
 xf=te.vertex(xc)
 fr=te.adjacentTetrahedron(xc); f=int(fr.description().split()[-1]);z=1-f
 out=[xf.index(),fr.vertex(f).index()]
 for _ in range(h):
  out.append(fr.vertex(z).index())
  gl=fr.adjacentGluing(f);fr=fr.adjacentTetrahedron(f);f,z=gl[z],gl[f]
 return out
def tip(tri,j):
 # Recover the start of row j from its persistent lowest material chart.
 for te in tri.tetrahedra():
  ss=te.description().split()
  if 'material' in ss and 'on' not in ss:
   k=ss.index('material')
   a,t,u,v,off=map(int,ss[k+1:])
   if a==j:return te.vertex(u).index()
 raise AssertionError(j)
def slit(tri,i,j,h):
 po=profile(tri,i,h)
 assert profile(tri,j,h)==po,(i,j,po,profile(tri,j,h))
 aa,bb=tip(tri,i),tip(tri,j)
 distinct=set(po+[aa,bb]);assert len(distinct)==len(po)+2
 w=[]
 for s in (aa,bb):
  for u,v in pairwise(po):
   face,=[f for f in tri.triangles() if {f.vertex(k).index() for k in range(3)}=={s,u,v}]
   occ=[]
   for em in face.embeddings():
    te=em.tetrahedron();omit=em.vertices()[3];occ.append((te,omit))
   w.append(occ)
 for (te,f),_ in w:te.unjoin(f)
 # The native boundary face occurrences form two cones, one at each tip,
 # over the same cycle of duplicated pole vertices.
 slots={}
 for occ in w:
  for te,miss in occ:
   lab=[te.vertex(k).index() if k!=miss else ('other',k) for k in range(4)]
   key=frozenset(lab[:miss]+lab[miss+1:])
   assert key not in slots
   slots[key]=te,lab,miss
 av,bv=tip(tri,i),tip(tri,j)
 cycle=[tuple(k-{av}) for k in slots if av in k]
 assert len(cycle)==2*(h+1) and all(len(cc)==2 for cc in cycle)
 for u,v in cycle:
  cell=[av,bv,u,v];te=tri.newTetrahedron()
  for k in range(4):
   key=frozenset(cell[:k]+cell[k+1:]);port=te,cell,k
   if key in slots:join(port,slots.pop(key))
   else:slots[key]=port
 assert not slots and tri.isValid() and tri.isSphere()
def run(h,green1,green2,*,second_height=None,**layout):
 if second_height is None:second_height=h-1
 m=initial(h,second_height=second_height,**layout)
 size0=m.size()
 for off,gg,height,rt in ((0,green1,h,0),(23,green2,second_height,2)):
  slit(m,off+5,gg+3,height)
  slit(m,off+11,gg,height)

  outer=exterior_rows(m)[0];x=outer[0].vertex(outer[2]).index()
  m,_=refill_closed(m,roots(m)[rt],x,height,return_mesh=True)

 assert m.size()-size0==2*h+2*second_height+8
 return m

from verify_paired_hole_cap_union import support
from verify_released_disk_marked_bypass import mark_tuple_path
from itertools import combinations

def section(m,h,off,gg):
 exterior=exterior_rows(m);mat={};caps={}
 for te in m.tetrahedra():
  ss=te.description().split()
  if 'private-cap' in ss:
   j=ss.index('private-cap');sign,i=map(int,ss[j+1:])
   if sign==1 and any(i in word for word in CUFFS[(0 if off==0 else 2):(2 if off==0 else 4)]):caps[i]=te.triangle(3)
  if 'on' in ss:continue
  if not off:
   if 'material' not in ss:continue
   j=ss.index('material');i,ti,ui,vi,oi=map(int,ss[j+1:]);mat[i]=te,ti,ui,vi,oi
  else:
   if 'deep' not in ss:continue
   j=ss.index('deep');level,i,ti,oi,ui,vi=map(int,ss[j+1:])
   if level==h:mat[i]=te,ti,ui,vi,oi
 middle={}
 row=exterior[gg+1];x=row[0].vertex(row[2])
 for e in edge_ref(row).embeddings():
  te=e.tetrahedron();xi=next(i for i in range(4) if te.vertex(i)==x)
  f=te.triangle(xi);middle[f.index()]=f
 base,ti,ui,vi,oi=mat[off+2];owner=base.vertex(ti);priv=base.vertex(ui)
 contact,=[f for f in m.triangles() if sum(f.vertex(k)==owner for k in range(3))==2 and priv in [f.vertex(k) for k in range(3)]]
 cap={f.index():f for f in caps.values()}
 ds={**cap,contact.index():contact}
 for i in range(off+2,off+20):
  te,*_,oi=mat[i];f=te.triangle(oi);ds[f.index()]=f
 K={**cap,**middle};kv,ke,kf,_=support(K);dv,de,df,_=support(ds)
 assert len(df)==35 and len(kf)==27
 assert len(kv&dv)==18 and len(ke&de)==33 and len(kf&df)==16
 return support({**K,**ds})[:3]
def coords(tri,verts,edges,faces):
 coord=[];survive={}
 for te in tri.tetrahedra():
  ns={j for j in range(4) if te.vertex(j).index() in verts};xx=[0]*7
  while ns:
   a=ns.pop();aa={a}|{b for b in ns if edge_ref((te,a,b)).index() in edges};ns-=aa
   assert all(edge_ref((te,i,j)).index() in edges for i,j in combinations(aa,2))
   if len(aa)==1:xx[a]+=1
   elif len(aa)==2:
    a,b=aa;xx[4+R.quadSeparating[a][b]]+=1
   else:
    i,=set(range(4))-aa;assert te.triangle(i).index() in faces;xx[i]+=1
  coord.extend(xx)
  if not any(xx[4:]):survive[te.index()]=len(survive)
 return coord,survive
def facedata(tri,faces):
 ff={j:tri.triangle(j) for j in faces}
 return support(ff)[:3]
def crush(m,h,gs,*,second_height=None):
 if second_height is None:second_height=h-1
 s=[section(m,(h if i==0 else second_height),23*i,g) for i,g in enumerate(gs)]
 assert not s[0][0]&s[1][0]
 bad=set()
 for v,e,f in s:
  bad|={tr.index() for tr in m.triangles() if tr.index() not in f and all(tr.vertex(i).index() in v for i in range(3)) and sum(tr.edge(i).index() in e for i in range(3))>=2}
 ref,_,fi,_,old=mark_tuple_path(m,[],bad,set())
 ss=[facedata(ref,{fi[j] for j in f}) for _,_,f in s]
 assert not ss[0][0]&ss[1][0]
 allv,alle,allf=[ss[0][j]|ss[1][j] for j in range(3)]
 xx,kept=coords(ref,allv,alle,allf);normal=R.NormalSurface(ref,R.NormalCoords.Standard,xx)
 assert normal.embedded()
 assert all(x.eulerChar()==2 for x in normal.components()) and len(normal.components())==2
 out=normal.crush();assert all(t.isSphere() for t in out.triangulateComponents())
 image={i:out.tetrahedron(kept[j]) for i,j in old.items() if j in kept}
 return out,image
def tower_pair(m,im,gg,h):
 rows=exterior_rows(m);bank=[]
 for base,green in ((gg-1,gg),(gg+3,gg+3)):
  te,fi,xi=rows[base]
  fr=te.adjacentTetrahedron(xi);fo=int(fr.description().split()[-1]);z=1-fo;rec=[]
  gid=tip(m,green)
  for lev in range(h):
   it=im[fr.index()]
   g,=[k for k in range(4) if fr.vertex(k).index()==gid]
   d,=set(range(4))-{g,fo,z}
   rec.append((it,fo,z,d,g))
   gl=fr.adjacentGluing(fo);fr=fr.adjacentTetrahedron(fo);fo,z=gl[z],gl[fo]
  bank.append(rec)
 return list(zip(*bank))
def pocket(C,pair):
 (ta,fa,za,da,ga),(tb,fb,zb,db,gb)=pair
 Q=[]
 for te,off in ((ta,da),(tb,db)):
  mate=te.adjacentTetrahedron(off);hit=te.adjacentGluing(off)[off]
  Q.extend(((te.index(),off),(mate.index(),hit)))
 cut=set(Q);component=set();stack=[ta.adjacentTetrahedron(da)]
 while stack:
  s=stack.pop()
  if s.index() in component:continue
  component.add(s.index())
  for j in range(4):
   if (s.index(),j) not in cut:stack.append(s.adjacentTetrahedron(j))
 return component
def reconnect(C,origmap,T,gs,h,*,second_height=None):
 if second_height is None:second_height=h-1
 gates=[tower_pair(T,origmap,g,h) for g in gs]
 pockets=[];joins=[]
 for i,levels in enumerate(gates):
  for lev,(aa,bb) in enumerate(levels):
   a,p,t,d,g=aa;b,pp,tt,dd,gg=bb
   if lev!=(h-1 if i==0 else second_height-1):
    assert a.triangle(d)==b.triangle(dd)
    continue
   block=pocket(C,(aa,bb));assert len(block)==8 and not any(block & q for q in pockets)
   pockets.append(block);joins.append((aa,bb))
 for aa,bb in joins:
  aa[0].unjoin(aa[3]);bb[0].unjoin(bb[3])
 for block in pockets:
  em=C.tetrahedron(next(iter(block))).component()
  assert em.size()==8 and em.countBoundaryComponents()==1
 balls=[q for q in C.triangulateComponents() if q.size()==8]
 assert len(balls)==2 and all(q.isBall() for q in balls)
 for aa,bb in joins:
  a,p,t,d,g=aa;b,pp,tt,dd,gg=bb
  s=[0]*4;s[p]=pp;s[t]=tt;s[d]=dd;s[g]=gg;a.join(d,b,R.Perm4(*s))
 assert all(q.isBall() if q.size()==8 else q.isSphere() for q in C.triangulateComponents())
 terminals=[];greens=[];sources=[]
 for i,(aa,bb) in enumerate(joins):
  a,p,t,d,g=aa
  assert a.vertex(t)!=a.vertex(g)
  edge=edge_ref((a,t,g));assert edge.degree()==4
  terminals.append(a.vertex(t).index());greens.append(a.vertex(g).index())
  sources_here=set()
  for te in T.tetrahedra():
   ss=te.description().split()
   if 'lowerclock' not in ss or 'on' in ss or te.index() not in origmap:continue
   j=ss.index('lowerclock');lo,w,v=map(int,ss[j+1:])
   if lo not in (8+23*i,14+23*i):continue
   nr=origmap[te.index()]
   assert nr.vertex(v).index()==terminals[-1],(i,terminals[-1],nr.vertex(v).index())
   sources_here.add(nr.vertex(w).index())
  assert len(sources_here)==1;sources+=list(sources_here)
 assert len(set(terminals+greens+sources))==6
 return C,joins


if __name__=='__main__':
 for height in (3,4):
  for schedule in ((50,55),(55,50)):
   tri=run(height,*schedule)
   crushed,image=crush(tri,height,schedule)
   final,joins=reconnect(crushed,image,tri,schedule,height)
   triples=[]
   for (a,p,t,d,g),_ in joins:triples.append((a.vertex(t).index(),a.vertex(g).index()))
   print(height,schedule,'main',joins[0][0][0].component().size(),'terminal and green vertices',triples)
