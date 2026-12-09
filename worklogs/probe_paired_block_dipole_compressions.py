from itertools import permutations

def cyc(xs):
 p=list(range(len(xs)))
 for x,y in zip(xs,xs[1:]+xs[:1]):p[x]=y
 return p

def inv(p):
 q=[0]*len(p)
 for i,j in enumerate(p):q[j]=i
 return q

def red(w):
 a=[]
 for x in w:
  if a and a[-1]==-x:a.pop()
  else:a.append(x)
 return tuple(a)

def intervals(p):
 out={}
 for a in range(len(p)):
  q=[a];out[a,a]=q[:];d=p[a]
  while d!=a:
   q.append(d);out[a,d]=q[:];d=p[d]
 return out

def split(p,a,d):
 z=len(p);q=p+[z];q[d]=z;q[z]=p[d]
 return [z if x==a else a if x==z else x for x in q]

def sub(w,replace):return red(y for x in w for y in (replace.get(abs(x),(abs(x),)) if x>0 else tuple(-t for t in reversed(replace.get(abs(x),(abs(x),))))))

def solve(g,sigma,allcorners=False,limit=30000):
 n=2*g+1; U=list(range(n));V=[0]+[x for i in sigma for x in (2*i,2*i-1)]
 u=inv(cyc(U));v=inv(cyc(V));words=[()]+[((-((i+1)//2),) if i%2 else (i//2,)) for i in range(1,n)]
 seen=set();nodes=0
 def rec(u,v,w,rank,path):
  nonlocal nodes
  nodes+=1
  if nodes>limit:raise RuntimeError('limit')
  if not rank:return path
  state=(tuple(u),tuple(v),tuple(w))
  if state in seen:return None
  seen.add(state);q=len(u);ui=inv(u);de=[v[ui[i]] for i in range(q)];di=intervals(de);Iall=intervals(u);Jall=intervals(v)
  candidates=[]
  for a in range(q):
   for b in (range(q) if allcorners else [a]):
    if (a,b) not in di:continue
    for d in range(q):
     I=Iall.get((a,d));J=Jall.get((b,d))
     if I is None or J is None:continue
     Uw=red(x for i in I for x in w[i]);Vw=red(x for i in J for x in w[i]);rel=red(Uw+tuple(-x for x in reversed(Vw)))
     if len(rel)==1:rep={abs(rel[0]):()}
     elif len(rel)==2 and abs(rel[0])!=abs(rel[1]):
      x,y=rel;rep={abs(x):(-y if x>0 else y,)}
     else:continue
     nw=list(w)+[Uw];nw[d]=red(w[d]+tuple(-x for x in reversed(Uw)));nw=[sub(x,rep) for x in nw]
     nu,nv=split(u,a,d),split(v,b,d)
     score=sum(len(x) for x in nw)
     candidates.append((score,a,b,d,rel,nu,nv,nw))
  candidates.sort(key=lambda z:z[0])
  for _,a,b,d,rel,nu,nv,nw in candidates:
   r=rec(nu,nv,nw,rank-1,path+[(a,b,d,rel)])
   if r is not None:return r
  return None
 try:return rec(u,v,words,g,[]),nodes
 except RuntimeError:return 'LIMIT',nodes
if __name__=='__main__':
 for g,sig in [(3,(2,3,1)),(4,(2,4,1,3)),(4,(3,1,4,2)),(5,(2,4,1,5,3))]:
  for full in [False,True]:
   print(g,sig,'full',full,solve(g,sig,full,10000),flush=True)
