"""Native verification of joint-star tables and their local rho switches."""
import sys,itertools
from verify_paired_block_separator import cycle,inverse,cycles,insert_after

def labels(p):
 lab=[0]*len(p)
 for k,c in enumerate(cycles(p)):
  for x in c:lab[x]=k
 return lab
def rows_for(T):
 m=len(T);n=3*m
 U=cycle(list(range(m)))+list(range(m,n));V=list(range(n))
 for i in range(m):
  x,y=m+2*i,m+2*i+1;q=U[i];U[i]=x;U[x]=y;U[y]=q
  r=T[i];q=V[r];V[r]=y;V[y]=x;V[x]=q
 u,v=inverse(U),inverse(V);ui=inverse(u)
 delta=[v[ui[x]] for x in range(n)];di=inverse(delta)
 A,B,D=[list(range(2*n)) for _ in range(3)]
 for x in range(n):
  A[x],A[n+x]=n+x,x;B[n+x],B[x]=delta[x],n+di[x];D[x],D[n+u[x]]=n+u[x],x
 rows=(A,B,D)
 def ins(rows,t):
  ai,bi=inverse(rows[0]),inverse(rows[1]);n=len(ai)
  U=[ai[rows[2][x]] for x in range(n)];V=[bi[rows[2][x]] for x in range(n)];Q=[bi[rows[0][x]] for x in range(n)]
  a,b,d=t
  assert labels(U)[a]==labels(U)[d] and labels(V)[b]==labels(V)[d] and labels(Q)[a]==labels(Q)[b],t
  return tuple(insert_after(p,a) for p,a in zip(rows,t))
 for i in range(m):rows=ins(rows,(m+2*i+1,m+2*i+1,m+2*i))
 phys=[n+u[x] for x in range(n)]
 for i in range(m):rows=ins(rows,(phys[m+2*i+1],phys[m+2*T[i]],phys[i]))
 return [list(range(len(rows[0])))]+list(rows),phys

def rhos(rows):
 n=len(rows[0]);res=[]
 for c in range(4):
  labs=[]
  for k in range(4):
   if k==c:continue
   ki=inverse(rows[k]);labs.append(labels([ki[rows[c][x]] for x in range(n)]))
  d={}
  for i in range(n):d.setdefault(tuple(lab[i] for lab in labs),[]).append(i)
  for val in d.values():
   for i,j in itertools.combinations(val,2):res.append((c,i,j))
 return res

def dipoles(rows):
 q=len(rows[0]);out=[]
 for c in range(4):
  par=list(range(2*q))
  def root(x):
   while par[x]!=x:x=par[x]
   return x
  for k,p in enumerate(rows):
   if k==c:continue
   for i,j in enumerate(p):par[root(i)]=root(q+j)
  for i,j in enumerate(rows[c]):
   if root(i)!=root(q+j):out.append((c,i,j))
 return out
def cancel(rows,c,i,j,marks=None):
 q=len(rows[0]);bs=[b for b in range(q) if b!=i];ws=[w for w in range(q) if w!=j];wi={w:k for k,w in enumerate(ws)}
 out=[]
 for k,p in enumerate(rows):
  pp=p.copy()
  if k!=c:pp[inverse(p)[j]]=p[i]
  out.append([wi[pp[b]] for b in bs])
 zi=inverse(out[0]);out=[[zi[w] for w in p] for p in out]
 if marks is None:return out
 mm=[set(v) for v in marks]
 if c!=0:mm[j]|=mm[i]
 return out,[mm[b] for b in bs]
def regina(rows):
 from regina import engine as regina
 q=len(rows[0]);t=regina.Triangulation3();ts=[t.newTetrahedron() for _ in range(2*q)]
 for c,p in enumerate(rows):
  for a,b in enumerate(p):ts[a].join(c,ts[q+b],regina.Perm4())
 return t
def typed_rows(T):
 m=len(T);rows=[list(range(8*m)) for _ in range(4)]
 def put(c,*word):
  for a,b in zip(word,word[1:]+word[:1]):rows[c][a]=b
 for i in range(m):
  S,X,Y=i,m+2*i,m+2*i+1
  bS,bX,bY=3*m+i,4*m+2*i,4*m+2*i+1
  Z,W=6*m+i,7*m+i
  put(1,S,bS);put(1,X,bX,W);put(1,Y,Z,bY)
  put(2,S,4*m+2*T[i]);put(2,X,4*m+2*((T[i]-1)%m)+1)
  put(2,Y,Z,bS,7*m+T[i])
  put(3,X,Z,bS);put(3,Y,bX);put(3,S,4*m+2*((i-1)%m)+1,W)
 return rows

def switch(rows,pair):
 c,i,j=pair;out=[p.copy() for p in rows]
 out[c][i],out[c][j]=out[c][j],out[c][i]
 return out

def graph_data(T,cut):
 m=len(T);par=list(range(m));edges=0
 def root(i):
  while par[i]!=i:i=par[i]
  return i
 for i in range(m):
  if i<T[i]:par[root(i)]=root(T[i]);edges+=1
  if i not in cut:par[root(i)]=root((i+1)%m);edges+=1
 comps=len({root(i) for i in range(m)})
 return comps,edges-m+comps

def pair_at(m,i):
 deleted=4*m+1
 return (1,4*m+2*i+1-(4*m+2*i+1>deleted),6*m+i-1)

if __name__=='__main__':
 fixtures=([1,0],[2,3,0,1],[5,3,4,1,2,0],[3,5,6,0,7,1,2,4])
 for T in fixtures:
  m=len(T);rows,_=rows_for(T)
  assert rows==typed_rows(T)
  tri=regina(rows)
  assert tri.isValid() and tri.isClosed() and tri.isOrientable()
  assert tri.homology().rank()==m//2 and not rhos(rows)
  deleted=4*m+1
  assert (0,deleted,deleted) in dipoles(rows)
  rows=cancel(rows,0,deleted,deleted);cut={0}
  for _ in range(m//2):
   available=set(rhos(rows))
   assert all(pair_at(m,i) in available for i in range(1,m) if i not in cut)
   i=next(i for i in range(1,m) if i not in cut and graph_data(T,cut|{i})[0]==1)
   rows=switch(rows,pair_at(m,i));cut.add(i)
   tri=regina(rows)
   assert tri.isValid() and tri.isConnected()
   assert tri.homology().rank()==graph_data(T,cut)[1]
  tri.simplify();assert tri.isSphere()
  print(f'PASS matching {T}: exact table, proper dipole, {m//2} connected rho switches, sphere {tri.size()} tet',flush=True)
 T=fixtures[2];m=len(T);rows,_=rows_for(T);rows=cancel(rows,0,4*m+1,4*m+1)
 for bits in itertools.product((0,1),repeat=m-1):
  out=rows;cut={0}
  for i,on in enumerate(bits,1):
   if on:out=switch(out,pair_at(m,i));cut.add(i)
  available=set(rhos(out))
  assert all(pair_at(m,i) in available for i in range(1,m) if i not in cut)
  comps,rank=graph_data(T,cut);tri=regina(out)
  assert tri.countComponents()==comps and tri.homology().rank()==rank
 print('PASS all 32 switch subsets: rho eligibility, component count and H1 rank match the exact graph')
